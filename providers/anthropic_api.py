#!/usr/bin/env python3
"""Anthropic dispatch helper. Key from ANTHROPIC_API_KEY env var."""
import argparse, json, os, urllib.request, urllib.error
HOST = "api.anthropic.com"
def call(method, path, body=None):
    req = urllib.request.Request(f"https://{HOST}{path}", method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json", "anthropic-version": "2023-06-01",
                 "x-api-key": os.environ["ANTHROPIC_API_KEY"]})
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
    a.add_argument("--max-tokens", type=int, default=4096)
    args = p.parse_args()
    if args.cmd == "models":
        s, d = call("GET", "/v1/models")
        print(json.dumps({"status": s, "models": [m["id"] for m in d.get("data", [])]}))
    else:
        body = {"model": args.model, "max_tokens": args.max_tokens,
                "messages": [{"role": "user", "content": args.prompt}]}
        if args.system: body["system"] = args.system
        s, d = call("POST", "/v1/messages", body)
        text = "".join(b.get("text", "") for b in d.get("content", [])) if s == 200 else ""
        print(json.dumps({"status": s, "text": text, "usage": d.get("usage")}, ensure_ascii=False))
if __name__ == "__main__":
    main()
