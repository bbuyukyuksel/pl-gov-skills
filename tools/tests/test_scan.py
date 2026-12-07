#!/usr/bin/env python3
"""Regression tests for tools/scan_personal_data.py.  Run:  python3 -m unittest discover tools/tests

All test values are SYNTHETIC (checksum-valid but invented). They are glued together at run time
(e.g. "4405" + "1401359") so this file itself never contains a matching value and the repo stays clean.
"""
import importlib.util, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCANNER = os.path.join(os.path.dirname(HERE), "scan_personal_data.py")
J = "".join


def write(path, data, mode="w"):
    with open(path, mode) as f:
        f.write(data)

SHOULD_HIT = {
    "PESEL": J(["4405", "1401359"]),
    "PESEL spaced": J(["440514", " ", "01359"]),
    "IBAN PL": J(["PL61", "1090", "1014", "0000", "0712", "1981", "2874"]),
    "IBAN lowercase spaced": J(["pl61 ", "1090 ", "1014 ", "0000 ", "0712 ", "1981 ", "2874"]),
    "IBAN DE": J(["DE89", "3704", "0044", "0532", "0130", "00"]),
    "account dashed": J(["61-", "1090-", "1014-", "0000-", "0712-", "1981-", "2874"]),
    "card": J(["4111 ", "1111 ", "1111 ", "1111"]),
    "e-mail": J(["jan.kowal", "@", "gmail", ".com"]),
    "e-mail obfuscated": J(["jan.kowal ", "(at)", " gmail ", "(dot)", " com"]),
    "phone +48": J(["+48 ", "600 ", "700 ", "800"]),
    "phone 0048": J(["0048", "600", "700", "800"]),
    "phone bare mobile": J(["600", "700", "800"]),
    "phone landline": J(["22 ", "123 ", "45 ", "67"]),
    "phone keyword": J(["tel. ", "12 ", "345 ", "67 ", "89"]),
    "e-Doreczenia": J(["AE:PL-", "12345-", "67890-", "ABCDE-", "12"]),
    "ID card (checksum)": J(["ABA", "300000"]),
    "passport/residence card": J(["EA", "1234567"]),
    "passport 1+8 with keyword": J(["paszport ", "U", "12345678"]),
    "land register": J(["KR1P", "/00012345/", "6"]),
    "street address": J(["ul. ", "Długa ", "12/3"]),
    "date of birth": J(["ur. ", "01.02.", "1990"]),
    "home path mac": J(["/Us", "ers/", "jkowalski", "/Documents"]),
    "home path user1": J(["/ho", "me/", "user1", "/x"]),
    "private term (diacritics folded)": "Zolc street",
}
SHOULD_PASS = [
    "Revenue 120 000 000 zł in total", "ticket 123 456 789", "PIT" + "123456", "ZUS" + "1234567",
    "git@github.com:owner/repo.git", "/Users/<name>/Documents", "/home/user/x", "ul. Przykładowa 1",
    "NBP rate of 2025-01-02", "KRS 0000123456", "PIT-11(29) poz. 95", "art. 22 ust. 9 pkt 3",
    "Dz.U. 2026 poz. 592", "ZUS COT 22 560 16 00", "version 1.2.3", "sha 3f2a9c1b7d", "scan:ok " + J(["4405", "1401359"]),
]


def load(env):
    old = dict(os.environ)
    os.environ.update(env)
    try:
        spec = importlib.util.spec_from_file_location("scan_under_test", SCANNER)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    finally:
        os.environ.clear(); os.environ.update(old)


class ScannerPatterns(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        terms = os.path.join(cls.tmp, "terms")
        write(terms, "Żółć\n")
        cls.m = load({"PL_GOV_PRIVATE_TERMS": terms})

    def test_hits(self):
        for label, value in SHOULD_HIT.items():
            with self.subTest(label):
                self.assertTrue(self.m.scan_line(f"x {value} y", "t", 1), f"missed: {label}")

    def test_passes(self):
        for value in SHOULD_PASS:
            with self.subTest(value):
                self.assertEqual(self.m.scan_line(value, "t", 1), [], f"false alarm: {value}")

    def test_diff_line_starting_with_plusplus(self):
        diff = "diff --git a/f.md b/f.md\n--- a/f.md\n+++ b/f.md\n@@ -0,0 +1,2 @@\n+ok\n++ " + SHOULD_HIT["PESEL"] + "\n"
        self.assertTrue(self.m.scan_diff(diff))

    def test_file_name_is_scanned(self):
        self.assertTrue(self.m.scan_path("docs/" + SHOULD_HIT["PESEL"] + ".md"))


def run(args, cwd, env=None, stdin=None):
    e = dict(os.environ, PL_GOV_ROOT=cwd, PL_GOV_PRIVATE_TERMS=os.devnull)
    e.pop("CI", None)
    e.update(env or {})
    return subprocess.run([sys.executable, SCANNER, *args], cwd=cwd, env=e, input=stdin, capture_output=True, text=True)


class ScannerGit(unittest.TestCase):
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        g = lambda *a: subprocess.run(["git", *a], cwd=self.repo, check=True, capture_output=True)
        self.g = g
        g("init", "-q", "-b", "main"); g("config", "user.email", "t@example.com"); g("config", "user.name", "T")
        write(os.path.join(self.repo, "a.md"), "hello\n"); g("add", "."); g("commit", "-qm", "init")

    def test_bad_range_fails_closed(self):
        r = run(["--range", "nonexistent..HEAD"], self.repo)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)

    def test_range_without_argument_fails(self):
        self.assertEqual(run(["--range"], self.repo).returncode, 2)

    def test_added_then_removed_is_caught(self):
        p = os.path.join(self.repo, "a.md")
        write(p, "x " + SHOULD_HIT["PESEL"] + "\n"); self.g("commit", "-qam", "add")
        write(p, "hello\n"); self.g("commit", "-qam", "remove")
        self.assertEqual(run(["--range", "HEAD~2..HEAD"], self.repo).returncode, 1)

    def test_commit_message_is_scanned(self):
        self.g("commit", "--allow-empty", "-qm", "call me " + SHOULD_HIT["phone +48"])
        self.assertEqual(run(["--range", "HEAD~1..HEAD"], self.repo).returncode, 1)

    def test_unpinned_binary_is_blocked(self):
        write(os.path.join(self.repo, "scan.png"), b"\x89PNG\0data", "wb"); self.g("add", "scan.png")
        self.assertEqual(run(["--staged"], self.repo).returncode, 1)

    def test_ci_masks_values(self):
        write(os.path.join(self.repo, "b.md"), SHOULD_HIT["PESEL"] + "\n"); self.g("add", "b.md")
        r = run(["--staged"], self.repo, env={"CI": "true"})
        self.assertEqual(r.returncode, 1)
        self.assertNotIn(SHOULD_HIT["PESEL"], r.stdout)

    def test_untracked_file_is_scanned(self):
        write(os.path.join(self.repo, "new.md"), "x " + SHOULD_HIT["PESEL"] + "\n")
        self.assertEqual(run([], self.repo).returncode, 1)

    def test_allowlist_needs_source(self):
        os.makedirs(os.path.join(self.repo, "tools"))
        write(os.path.join(self.repo, "tools", "scan_allowlist.txt"), SHOULD_HIT["PESEL"] + "\n")
        self.g("add", ".")
        self.assertEqual(run([], self.repo).returncode, 1)


if __name__ == "__main__":
    unittest.main()
