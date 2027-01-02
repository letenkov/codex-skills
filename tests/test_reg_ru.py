"""Offline checks for the REG.RU DNS comparison helper."""
import argparse
import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/reg-ru/scripts/check_dns.py"
spec = importlib.util.spec_from_file_location("check_dns", SCRIPT)
dns = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dns)

DOMAIN = "example.org."
SERVERS = ["192.0.2.1", "192.0.2.2"]
HEADER = ";; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 5\n;; flags: qr rd ra ad; QUERY: 1\n"


class DNSChecks(unittest.TestCase):
    def test_owner_and_type_filter(self):
        data = (HEADER + "example.org. 60 IN NS Ns1.example.org.\n"
                "example.org. 120 IN NS ns1.example.org.\n"
                "example.org. 120 IN RRSIG NS ...\n"
                "other.example.org. 60 IN NS ns2.example.org.\n")
        self.assertEqual(dns.parse(data, DOMAIN, "NS"), {"records": ["ns1.example.org."], "ad": True})
        self.assertEqual(dns.parse(HEADER, DOMAIN, "DS")["records"], [])

    def test_txt_preserves_case_and_spaces(self):
        data = HEADER + 'example.org. 3600 IN TXT "Case Sensitive"\n'
        self.assertEqual(dns.parse(data, DOMAIN, "TXT")["records"], ['"Case Sensitive"'])

    def test_no_false_absence(self):
        for text in ("", HEADER.replace("NOERROR", "SERVFAIL"), HEADER.replace("qr", "qr tc"),
                     HEADER.replace("NOERROR", "NXDOMAIN"), HEADER + "invalid"):
            self.assertIn("error", dns.parse(text, DOMAIN, "DS"))

    @patch.object(dns.subprocess, "run")
    def test_comparison(self, run):
        run.return_value.stdout = HEADER
        rows, code = dns.compare(DOMAIN, ["www.example.org."], SERVERS)
        self.assertEqual(code, 0)
        self.assertEqual(len(rows), 13)
        self.assertEqual(run.call_count, 52)
        self.assertTrue(all("retry" in r and "doh" not in r for r in rows))
        self.assertEqual({r["type"] for r in rows}, set(dns.TYPES))
        self.assertIn("+dnssec", run.call_args.args[0])
        self.assertIn("@192.0.2.2", run.call_args.args[0])

    @patch.object(dns.subprocess, "run")
    def test_mismatch_and_error_precedence(self, run):
        def answer(cmd, **kwargs):
            if "@192.0.2.2" in cmd and "DS" in cmd:
                return subprocess.CompletedProcess(cmd, 0, HEADER + "example.org. 30 IN DS 1 13 2 ABCD\n")
            return subprocess.CompletedProcess(cmd, 0, HEADER)
        run.side_effect = answer
        rows, code = dns.compare(DOMAIN, [], SERVERS)
        self.assertEqual(code, 1)
        self.assertEqual(next(r for r in rows if r["type"] == "DS")["state"], "different")
        run.side_effect = subprocess.TimeoutExpired("dig", 6)
        rows, code = dns.compare(DOMAIN, [], SERVERS)
        self.assertEqual(code, 2)
        self.assertTrue(all(r["state"] == "unknown" for r in rows))

    @patch.object(dns, "TYPES", ("TXT",))
    @patch.object(dns, "query_doh")
    @patch.object(dns, "query")
    def test_retry_history(self, query, https):
        empty = dict(records=[], ad=False)
        found = dict(records=['"Example"'], ad=False)
        query.side_effect = [empty, empty, found, found]
        https.return_value = found
        rows, code = dns.compare(DOMAIN, [], SERVERS, doh=True)
        row = rows[0]
        self.assertEqual((code, row["state"], row["conflicts"]), (1, "different", ["records"]))
        self.assertEqual(row["views"][SERVERS[0]], empty)
        self.assertEqual(row["retry"][SERVERS[0]], found)
        self.assertEqual(set(row["doh"]), set(dns.DOH))
        self.assertEqual(https.call_count, 2)

        query.side_effect = [found, found]
        row = dns.compare(DOMAIN, [], SERVERS, doh=True)[0][0]
        self.assertNotIn("retry", row)
        self.assertNotIn("doh", row)
        self.assertEqual(https.call_count, 2)

    def test_incomplete_and_conflicting(self):
        negative = {"error": "NXDOMAIN"}
        found = dict(records=["192.0.2.1"], ad=True)
        self.assertEqual(dns.assess([negative, found]), ("unknown", ["name existence"]))
        self.assertEqual(dns.assess([negative, negative]), ("unknown", []))
        self.assertEqual(dns.assess([found, dict(found, ad=False)]), ("different", ["ad"]))
        self.assertEqual(dns.assess([found, {"error": "lookup failed"}]), ("unknown", []))

    @patch.object(dns, "TYPES", ("TXT",))
    @patch.object(dns, "query_doh")
    @patch.object(dns, "query")
    def test_https_contradicts_nxdomain(self, query, https):
        query.return_value = {"error": "NXDOMAIN"}
        https.return_value = dict(records=['"Example"'], ad=False)
        rows, code = dns.compare(DOMAIN, [], SERVERS, doh=True)
        self.assertEqual(code, 2)
        self.assertEqual(rows[0]["state"], "unknown")
        self.assertEqual(rows[0]["conflicts"], ["name existence"])
        self.assertEqual(query.call_count, 4)
        self.assertEqual(https.call_count, 2)

    def test_doh_question_and_txt(self):
        payload = dict(Status=0, TC=False, AD=False, Question=[dict(name="Example.org", type=16)])
        for data in ('"Case Sensitive"', 'Case Sensitive'):
            answer = dict(name=DOMAIN, type=16, data=data)
            result = dns.parse_doh(dict(payload, Answer=[answer]), DOMAIN, "TXT")
            self.assertEqual(result["records"], ['"Case Sensitive"'])
        for update in (dict(TC=True), dict(Answer=[{}]), dict(Status=2), dict(Question=[]),
                       dict(Question=[dict(name="other.org.", type=16)])):
            self.assertIn("error", dns.parse_doh(payload | update, DOMAIN, "TXT"))
        self.assertEqual(dns.parse_doh(payload, DOMAIN, "TXT")["records"], [])
        self.assertIn("error", dns.parse_doh(payload, DOMAIN, "DS"))

    @patch.object(dns.http.client, "HTTPSConnection")
    def test_doh_transport_errors(self, connection):
        client = connection.return_value
        response = client.getresponse.return_value.__enter__.return_value
        response.status = 302
        self.assertEqual(dns.query_doh("dns.google", DOMAIN, "DS"), {"error": "HTTP 302"})
        response.status = 200
        response.read.return_value = b"invalid"
        self.assertIn("error", dns.query_doh("dns.google", DOMAIN, "DS"))
        client.request.side_effect = TimeoutError
        self.assertIn("error", dns.query_doh("dns.google", DOMAIN, "DS"))
        self.assertEqual(client.close.call_count, 3)

    def test_input_scope(self):
        self.assertEqual(dns.name("EXAMPLE.ORG"), DOMAIN)
        for value in ("@other", "+trace", "-f", "a..b", "foo bar"):
            with self.assertRaises(argparse.ArgumentTypeError):
                dns.name(value)
        for args in (["--owner", "notexample.org"], ["--resolver", SERVERS[0]]):
            result = subprocess.run([sys.executable, SCRIPT, DOMAIN, "--resolver", SERVERS[0],
                                     "--resolver", SERVERS[1], *args], capture_output=True)
            self.assertEqual(result.returncode, 2)
