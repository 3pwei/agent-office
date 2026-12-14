#!/usr/bin/env python3
"""Gemini dispatch helper. Key from GEMINI_API_KEY env var."""
import argparse, json, os, urllib.request, urllib.error
HOST = "generativelanguage.googleapis.com"
def call(method, path, body=None):
    req = urllib.request.Request(f"https://{HOST}{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json",
                 "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")
def main():
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("models")
    a = sub.add_parser("ask"); a.add_argument("--model", required=True)
    a.add_argument("--prompt", required=True); a.add_argument("--system", default="")
    args = p.parse_args()
    if args.cmd == "models":
        s, d = call("GET", "/v1beta/models?pageSize=100")
        print(json.dumps({"status": s, "models": [m["name"].replace("models/", "") for m in d.get("models", [])]}))
    else:
        body = {"contents": [{"parts": [{"text": args.prompt}]}]}
        if args.system: body["systemInstruction"] = {"parts": [{"text": args.system}]}
        s, d = call("POST", f"/v1beta/models/{args.model}:generateContent", body)
        text = ""
        if s == 200 and d.get("candidates"):
            text = "".join(p.get("text", "") for p in d["candidates"][0].get("content", {}).get("parts", []))
        print(json.dumps({"status": s, "text": text, "usage": d.get("usageMetadata")}, ensure_ascii=False))
if __name__ == "__main__":
    main()
