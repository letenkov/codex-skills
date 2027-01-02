"""Compare read-only recursive DNS observations. Requires BIND dig."""
import argparse
import http.client
import ipaddress
import json
import os
import re
import subprocess
from urllib.parse import urlencode

TYPE_IDS = {"NS": 2, "DS": 43, "DNSKEY": 48, "A": 1, "AAAA": 28, "CNAME": 5, "MX": 15, "TXT": 16}
TYPES = tuple(TYPE_IDS)
DOH = {"dns.google": "/resolve", "cloudflare-dns.com": "/dns-query"}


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


def parse_doh(payload, owner, kind):
    """Reject incomplete replies and responses to a different DNS question."""
    invalid = {"error": "invalid HTTPS answer"}
    if not isinstance(payload, dict) or payload.get("TC") is not False:
        return invalid
    questions = payload.get("Question")
    if not isinstance(questions, list) or len(questions) != 1:
        return invalid
    question = questions[0]
    if (not isinstance(question, dict) or question.get("type") != TYPE_IDS[kind]
            or str(question.get("name", "")).lower().removesuffix(".") != owner[:-1]):
        return invalid
    status = payload.get("Status")
    if type(status) is not int:
        return invalid
    if status:
        return {"error": {2: "SERVFAIL", 3: "NXDOMAIN"}.get(status, f"RCODE {status}")}
    answers = payload.get("Answer", [])
    if not isinstance(answers, list) or not isinstance(payload.get("AD"), bool):
        return invalid
    records = set()
    for row in answers:
        if (not isinstance(row, dict) or not isinstance(row.get("name"), str) or not row["name"]
                or type(row.get("type")) is not int or not isinstance(row.get("data"), str)):
            return invalid
        if row["name"].lower().removesuffix(".") != owner[:-1] or row["type"] != TYPE_IDS[kind]:
            continue
        data = row["data"]
        if kind == "TXT" and not data.startswith('"'):
            data = json.dumps(data, ensure_ascii=False)
        if kind in ("CNAME", "MX", "NS"):
            data = data.lower().removesuffix(".") + "."
        records.add(data)
    return {"records": sorted(records), "ad": payload["AD"]}


def query_doh(host, owner, kind):
    params = urlencode({"name": owner[:-1], "type": kind, "do": "true"})
    connection = http.client.HTTPSConnection(host, timeout=5)
    try:
        connection.request("GET", DOH[host] + "?" + params, headers={"Accept": "application/dns-json"})
        with connection.getresponse() as response:
            if response.status != 200:
                return {"error": f"HTTP {response.status}"}
            body = response.read(1048577)
            if len(body) > 1048576:
                return {"error": "oversized HTTPS answer"}
            return parse_doh(json.loads(body), owner, kind)
    except (OSError, http.client.HTTPException, ValueError, RecursionError):
        return {"error": "HTTPS lookup failed"}
    finally:
        connection.close()


def assess(observations):
    """Keep conflicts visible even when a failed lookup makes the result unknown."""
    valid = [v for v in observations if "records" in v]
    conflicts = []
    if valid and any(v.get("error") == "NXDOMAIN" for v in observations):
        conflicts.append("name existence")
    for key in ("records", "ad"):
        if any(v[key] != valid[0][key] for v in valid[1:]):
            conflicts.append(key)
    if len(valid) != len(observations):
        return "unknown", conflicts
    return ("different" if conflicts else "match"), conflicts


def compare(domain, owners, servers, *, doh=False):
    rows = []
    code = 0
    for owner in dict.fromkeys([domain, *owners]):
        for kind in TYPES:
            if owner != domain and kind in ("NS", "DS", "DNSKEY"):
                continue
            views = {server: query(server, owner, kind) for server in servers}
            row = dict(owner=owner, type=kind, views=views)
            observations = list(views.values())
            if observations[0] != observations[1] or any(not v.get("records") for v in observations):
                row["retry"] = {server: query(server, owner, kind) for server in servers}
                observations.extend(row["retry"].values())
                if doh:
                    row["doh"] = {host: query_doh(host, owner, kind) for host in DOH}
                    observations.extend(row["doh"].values())
            row["state"], row["conflicts"] = assess(observations)
            code = max(code, {"match": 0, "different": 1, "unknown": 2}[row["state"]])
            rows.append(row)
    return rows, code


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("domain", type=name)
    parser.add_argument("--owner", action="append", type=name, default=[])
    parser.add_argument("--doh", action="store_true",
                        help="Cross-check ambiguous names via Google and Cloudflare DNS over HTTPS")
    parser.add_argument("--resolver", action="append", type=ipaddress.ip_address, required=True)
    args = parser.parse_args()
    servers = [str(x) for x in args.resolver]
    if len(servers) != 2 or len(set(servers)) != 2:
        parser.error("Provide exactly two different resolver IP addresses")
    if any(n != args.domain and not n.endswith("." + args.domain) for n in args.owner):
        parser.error("Every owner must belong to the requested domain")
    try:
        rows, code = compare(args.domain, args.owner, servers, doh=args.doh)
    except FileNotFoundError:
        parser.error("Install BIND dig first")
    print(json.dumps({"scope": "recursive observations only", "results": rows}, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
