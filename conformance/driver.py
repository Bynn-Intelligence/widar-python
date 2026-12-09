"""The conformance driver: one case a line in, one result a line out.

Run by the suite's runner (conformance/runner/run.py); it calls the
generated methods themselves, `client.systems.get(...)`.
"""

import base64
import json
import sys

import widar
from widar import Download, WidarError

RESERVED = {"for", "import"}


def attr(name):
    return name + "_" if name in RESERVED else name


def make_client(c):
    options = {}
    for k in ("base_url", "timeout", "max_retries", "headers"):
        if c.get(k) is not None:
            options[k] = c[k]
    return widar.Widar(c.get("api_key"), **options)


def invoke(client, call):
    op = call["operation"]
    path = tuple(call.get("path") or ())
    params = call.get("params")
    opts = call.get("options") or {}
    extra = {}
    if opts.get("content_file"):
        with open(opts["content_file"], "rb") as f:
            extra = {"content": f.read(), "content_type": opts.get("content_type")}
    known = widar.OPERATIONS.get(op)
    resource, _, verb = op.partition(".")
    method = getattr(getattr(client, attr(resource), None), attr(verb), None) if known else None
    if method is None or len(known[2]) != len(path) or (extra and "content" not in method.__code__.co_varnames):
        return client.request(op, path, params, opts.get("idempotency_key"), opts.get("headers"), **extra)
    return method(*path, params, idempotency_key=opts.get("idempotency_key"), headers=opts.get("headers"), **extra)


def encode(value):
    if isinstance(value, Download):
        return {"kind": "binary", "base64": base64.b64encode(value.data).decode(), "content_type": value.content_type, "file_name": value.file_name, "headers": {k.lower(): v for k, v in value.headers.items()}}
    return {"kind": "json", "value": value}


def run(case):
    client = make_client(case.get("client") or {})
    try:
        if "helper" in case:
            h = case["helper"]
            if h["name"] == "upload_file":
                return encode(client.upload_file(h["path"], h.get("purpose", "document")))
            if h["name"] == "mark_file":
                return encode(client.mark_file(h["path"], h.get("params")))
            if h["name"] == "verify_file":
                return encode(client.verify_file(h["path"], h.get("params")))
            raise ValueError("unknown helper " + h["name"])
        result = None
        for _ in range(case["call"].get("repeat", 1)):
            result = invoke(client, case["call"])
        return encode(result)
    finally:
        client.close()


def main():
    for line in sys.stdin:
        case = json.loads(line)
        try:
            out = {"ok": True, **run(case)}
        except WidarError as e:
            out = {"ok": False, "error": {"class": type(e).__name__, "is_base": True, "status": e.status, "code": e.code, "message": e.message, "request_id": e.request_id, "doc_url": e.doc_url, "retry_after": e.retry_after, "issues": e.issues, "details": e.details}}
        except (ValueError, TypeError) as e:
            out = {"ok": False, "error": {"class": "ArgumentError", "message": str(e)}}
        out["id"] = case.get("id")
        sys.stdout.write(json.dumps(out) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
