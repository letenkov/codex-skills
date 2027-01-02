"""Compare read-only recursive DNS observations. Requires BIND dig."""
import argparse
import ipaddress
import json
import os
import re
import subprocess

TYPES = ("NS", "DS", "DNSKEY", "A", "AAAA", "CNAME", "MX", "TXT")


def name(value):
    value = value.removesuffix(".").lower()
    if len(value) > 253 or not all(
        re.fullmatch(r"[a-z0-9_](?:[a-z0-9_-]{0,61}[a-z0-9_])?", label)
        for label in value.split(".")
    ):
        raise argparse.ArgumentTypeError("Use an ASCII DNS name or its punycode form")
    return value + "."


def parse(text, owner, kind):
    status = re.search(r"status: (\w+)", text)
    flags = re.search(r"^;; flags: ([^;]*);", text, re.M)
    if not status or not flags or "qr" not in flags[1].split() or "tc" in flags[1].split():
        return {"error": "incomplete response"}
    if status[1] != "NOERROR":
        return {"error": status[1]}
    records = set()
    for line in text.splitlines():
        if not line or line.startswith(";"):
            continue
        row = line.split(None, 4)
        if len(row) != 5:
            return {"error": "malformed answer"}
        host, _, cls, rtype, data = row
        if host.lower() == owner and cls == "IN" and rtype == kind:
            records.add(data.lower() if kind in ("CNAME", "MX", "NS") else data)
    return {"records": sorted(records), "ad": "ad" in flags[1].split()}


def query(server, owner, kind):
    cmd = ["dig", "@" + server, "-q", owner, "-t", kind,
           "+dnssec", "+time=3", "+tries=1", "+noall", "+comments", "+answer"]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=6, check=True,
                                env=dict(os.environ, HOME=os.devnull, LC_ALL="C"))
    except FileNotFoundError:
        raise
    except (subprocess.SubprocessError, OSError, UnicodeError):
        return {"error": "lookup failed"}
    return parse(result.stdout, owner, kind)


def compare(domain, owners, servers):
    rows = []
    code = 0
    for owner in dict.fromkeys([domain, *owners]):
        for kind in TYPES:
            if owner != domain and kind in ("NS", "DS", "DNSKEY"):
                continue
            views = {server: query(server, owner, kind) for server in servers}
            left, right = views.values()
            if "error" in left or "error" in right:
                state = "unknown"
                code = 2
            elif left != right:
                state = "different"
                code = max(code, 1)
            else:
                state = "match"
            rows.append(dict(owner=owner, type=kind, state=state, views=views))
    return rows, code


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("domain", type=name)
    parser.add_argument("--owner", action="append", type=name, default=[])
    parser.add_argument("--resolver", action="append", type=ipaddress.ip_address, required=True)
    args = parser.parse_args()
    servers = [str(x) for x in args.resolver]
    if len(servers) != 2 or len(set(servers)) != 2:
        parser.error("Provide exactly two different resolver IP addresses")
    if any(n != args.domain and not n.endswith("." + args.domain) for n in args.owner):
        parser.error("Every owner must belong to the requested domain")
    try:
        rows, code = compare(args.domain, args.owner, servers)
    except FileNotFoundError:
        parser.error("Install BIND dig first")
    print(json.dumps({"scope": "recursive observations only", "results": rows}, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
