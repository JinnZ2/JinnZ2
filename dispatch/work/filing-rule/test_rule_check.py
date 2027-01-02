#!/usr/bin/env python3
"""Controls for rule_check.py: each builds a small git repo. python3 dispatch/work/filing-rule/test_rule_check.py
RULE_CHECK=<path> runs them on another version of the script."""
import os, subprocess, sys, tempfile, unittest

SCRIPT = os.environ.get("RULE_CHECK") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "rule_check.py")
ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
for who in ("AUTHOR", "COMMITTER"):
    ENV[f"GIT_{who}_NAME"], ENV[f"GIT_{who}_EMAIL"] = "t", "t@example.invalid"

class Controls(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = self.tmp.name
        self.git("init", "-q", "-b", "main")
        self.write("dispatch/BUS_LOG.md", "log\n")
        self.base = self.commit("base")

    def git(self, *a):
        return subprocess.run(["git", *a], cwd=self.d, env=ENV, check=True, capture_output=True, text=True).stdout.strip()

    def write(self, p, s):
        p = os.path.join(self.d, p)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(s)

    def commit(self, model):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", f"x\n\nAgent: t\nModel: {model}")
        return self.git("rev-parse", "HEAD")

    def pr(self, name, model="Fixture 1", path=None):
        self.git("checkout", "-q", "-b", name, self.base)
        self.write(path or f"dispatch/returns/{name}.md", name)
        return self.commit(model)

    def run_it(self, cases, others=(), count=None, raw=None, args=None):
        """cases: (pr, head). others: (pr, read, files). The list of open PRs holds both unless raw is given."""
        c, o = os.path.join(self.d, ".git", "c.tsv"), os.path.join(self.d, ".git", "o.tsv")
        with open(c, "w") as f:
            f.write("pr\thead\tset\tpreflight\n" + "".join(f"{n}\t{h}\topen\tsuccess\n" for n, h in cases))
        rows = [(n, "ok", "") for n, _ in cases] + list(others)
        with open(o, "w") as f:
            f.write(raw if raw is not None else f"# open PRs: {len(rows) if count is None else count}\npr\tread\treturn_files\n"
                    + "".join("\t".join(r) + "\n" for r in rows))
        r = subprocess.run([sys.executable, SCRIPT, *(args or [c, self.base, self.base, o])], cwd=self.d, env=ENV,
                           capture_output=True, text=True)
        return r.returncode, {l.split()[0]: l for l in r.stdout.split("\n") if l.split()[:1] and l.split()[0].isdigit()}, r

    def verdict(self, model):
        _, rows, r = self.run_it([("1", self.pr("a", model))])
        return "PASS" if "PASS a b c" in rows.get("1", "") else "HOLD" if "HOLD" in rows.get("1", "") else r.stderr

    def test_clean_return_passes(self):
        self.assertEqual(self.verdict("Fixture 1 (self-report)"), "PASS")

    def test_named_model_with_unknown_build_passes(self):
        self.assertEqual(self.verdict("GPT-6.2 (self-report; exact build UNKNOWN)"), "PASS")

    def test_no_name_holds(self):
        for i, v in enumerate(["TBD", "tba", "none", "n/a", "-", "unknown", "", "unresolved", "cannot name it", "VOID",
                               "VOID (not exposed)", "not visible to this run", "self-report"]):
            with self.subTest(v):
                _, rows, _ = self.run_it([("1", self.pr(f"m{i}", v))])
                self.assertIn("a model not named", rows["1"])

    def test_unnamed_merge_commit_holds(self):
        self.pr("a")
        self.git("checkout", "-q", "-b", "side", self.base)
        self.write("dispatch/returns/side.md", "s")
        self.commit("Fixture 1")
        self.git("checkout", "-q", "a")
        self.git("merge", "-q", "--no-ff", "side", "-m", "Merge side")
        _, rows, _ = self.run_it([("1", self.git("rev-parse", "HEAD"))])
        self.assertIn("a model not named", rows["1"])

    def test_same_path_in_an_open_pr_outside_the_cases_holds(self):
        _, rows, _ = self.run_it([("1", self.pr("a"))], [("9", "ok", "dispatch/returns/a.md")])
        self.assertIn("b path also in PR 9", rows["1"])

    def test_same_path_in_two_cases_holds_both(self):
        p = "dispatch/returns/same.md"
        _, rows, _ = self.run_it([("1", self.pr("a", path=p)), ("2", self.pr("b", path=p))])
        self.assertTrue(all("b path also in PR" in rows[n] for n in "12"))

    def test_unread_open_pr_holds(self):
        _, rows, _ = self.run_it([("1", self.pr("a"))], [("9", "404", "")])
        self.assertIn("b not checked", rows["1"])

    def test_count_that_is_off_holds(self):
        _, rows, _ = self.run_it([("1", self.pr("a"))], count=5)
        self.assertIn("b not checked", rows["1"])

    def test_case_missing_from_the_list_holds(self):
        _, rows, _ = self.run_it([("1", self.pr("a"))], raw="# open PRs: 1\npr\tread\treturn_files\n9\tok\t\n")
        self.assertIn("missing from the list", rows["1"])

    def test_no_list_or_an_empty_one_stops(self):
        h = self.pr("a")
        for raw in ("", "pr\tread\treturn_files\n"):
            rc, rows, _ = self.run_it([("1", h)], raw=raw)
            self.assertTrue(rc and not rows)
        rc, rows, _ = self.run_it([("1", h)], args=[os.path.join(self.d, ".git", "c.tsv"), self.base, self.base])
        self.assertTrue(rc and not rows)

    def test_missing_commit_stops(self):
        rc, rows, _ = self.run_it([("1", "0" * 39 + "1")])
        self.assertTrue(rc and not rows)

    def test_path_on_base_holds(self):
        self.write("dispatch/returns/a.md", "old")
        self.base = self.commit("Fixture 1")
        _, rows, _ = self.run_it([("1", self.pr("a"))])
        self.assertIn("b path already on base", rows["1"])

    def test_pass_says_a_reader_is_still_needed(self):
        _, _, r = self.run_it([("1", self.pr("a"))])
        self.assertIn("NOT CHECKED here", r.stdout)

if __name__ == "__main__":
    unittest.main()
