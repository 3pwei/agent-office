#!/usr/bin/env python3
"""OpenAI dispatch helper. Key from OPENAI_API_KEY env var."""
import argparse, json, os, urllib.request, urllib.error
HOST = "api.openai.com"
def call(method, path, body=None):
    req = urllib.request.Request(f"https://{HOST}{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"})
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
        s, d = call("GET", "/v1/models")
        print(json.dumps({"status": s, "models": sorted(m["id"] for m in d.get("data", []))}))
    else:
        msgs = ([{"role": "system", "content": args.system}] if args.system else []) + \
               [{"role": "user", "content": args.prompt}]
        s, d = call("POST", "/v1/chat/completions", {"model": args.model, "messages": msgs})
        text = d["choices"][0]["message"]["content"] if s == 200 and d.get("choices") else ""
        print(json.dumps({"status": s, "text": text, "usage": d.get("usage")}, ensure_ascii=False))
if __name__ == "__main__":
    main()
