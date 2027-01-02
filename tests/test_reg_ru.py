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
        self.assertEqual(run.call_count, 26)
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

    def test_input_scope(self):
        self.assertEqual(dns.name("EXAMPLE.ORG"), DOMAIN)
        for value in ("@other", "+trace", "-f", "a..b", "foo bar"):
            with self.assertRaises(argparse.ArgumentTypeError):
                dns.name(value)
        for args in (["--owner", "notexample.org"], ["--resolver", SERVERS[0]]):
            result = subprocess.run([sys.executable, SCRIPT, DOMAIN, "--resolver", SERVERS[0],
                                     "--resolver", SERVERS[1], *args], capture_output=True)
            self.assertEqual(result.returncode, 2)
