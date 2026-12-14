"""Tests for return_check (TN11), stale_scan (TN22) and prior_read (TN26). stdlib unittest.
written by: Claude (claude-opus-5-5) · TN11/TN22 tests · 2026-12-07 · co-authored, CC0"""
import hashlib
import os
import tempfile
import unittest
import zipfile

import return_check as rc
import stale_scan as ss

SIG = "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-07\n"


def _zip(path, files, sums=True, corrupt=None):
    with zipfile.ZipFile(path, "w") as z:
        lines = []
        for n, body in files.items():
            z.writestr(n, body)
            lines.append(f"{hashlib.sha256(body.encode()).hexdigest()}  {n}")
        if sums:
            if corrupt:
                lines = [l.replace(l[:64], "0" * 64) if l.endswith(corrupt) else l for l in lines]
            z.writestr("SHA256SUMS", "\n".join(lines + [SIG.strip()]) + "\n")


class ReturnCheck(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.files = {"return.md": SIG + "heads: JinnZ2 main a2506eeaf01e MATCH\n", "A.txt": SIG + "rows\n"}

    def test_clean_zip_is_structure_ok(self):
        p = os.path.join(self.d, "ok.zip"); _zip(p, self.files)
        r = rc.check(p, "WO-X99", {"JinnZ2": "a2506eeaf01e322c"})
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        self.assertIn("a2506eeaf01e", r["heads_shas_seen"])
        self.assertTrue(any("not a hash line" in n for n in r["notes"]))  # the signature line

    def test_hash_mismatch_unsigned_other_order_missing_pin(self):
        f = dict(self.files); f["B.txt"] = "no signature here\n"; f["C.md"] = SIG.replace("WO-X99", "WO-X12")
        p = os.path.join(self.d, "bad.zip"); _zip(p, f, corrupt="A.txt")
        r = rc.check(p, "WO-X99", {"ME": "ffffffffffff"})
        kinds = {x.split()[0] for x in r["problems"]}
        self.assertEqual(kinds, {"HASH_MISMATCH", "UNSIGNED", "OTHER_ORDER_SIGNATURE", "PIN"})

    def test_no_sums_no_return(self):
        p = os.path.join(self.d, "bare.zip"); _zip(p, {"A.txt": SIG}, sums=False)
        r = rc.check(p, "WO-X99")
        self.assertIn("NO_SHA256SUMS", r["problems"]); self.assertIn("NO_RETURN_MD", r["problems"])

    def test_unsafe_path_refused(self):
        p = os.path.join(self.d, "evil.zip")
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("../x.txt", SIG)
        self.assertTrue(any(x.startswith("UNSAFE_PATH") for x in rc.check(p, "WO-X99")["problems"]))


class StaleScan(unittest.TestCase):
    def test_current_and_marked(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "a.md"), "w").write("the 70-82 mph in the record are gusts\n"
                                                 "'the 70-82 mph in the record are gusts' was WRONG\n")
        os.makedirs(os.path.join(d, "returns")); open(os.path.join(d, "returns", "r.md"), "w").write(
            "the 70-82 mph in the record are gusts\n")
        os.makedirs(os.path.join(d, "dispatch", "returns", "X")); open(os.path.join(d, "dispatch", "returns", "X",
            "RESULTS.md"), "w").write("70-82 mph in the record are gusts\n")
        open(os.path.join(d, "dispatch", "returns", "X", "return.md"), "w").write("70-82 mph in the record are gusts\n")
        open(os.path.join(d, "b.md"), "w").write("the stale line: 70-82 mph in the record are gusts\n")
        hits = sorted(ss.scan(d, ["70-82 mph in the record are gusts"]), key=lambda h: (h["file"], h["line"]))
        states = {(h["file"], h["line"]): h["state"] for h in hits}
        self.assertEqual(states[("a.md", 1)], "CURRENT")
        self.assertEqual(states[("a.md", 2)], "MARKED")
        self.assertEqual(states[("b.md", 1)], "MARKED")                       # "stale" is a marker
        self.assertEqual(states[(os.path.join("dispatch", "returns", "X", "RESULTS.md"), 1)], "CURRENT")
        self.assertEqual(states[(os.path.join("dispatch", "returns", "X", "return.md"), 1)], "RECORD")
        self.assertEqual(states[(os.path.join("returns", "r.md"), 1)], "CURRENT")  # not the records dir


class GptWoX33(unittest.TestCase):
    """Regression cases from GPT's WO-X33 adversarial run (66 probes), fixtures rebuilt here."""
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def _z(self, members, sums):
        p = os.path.join(self.d, f"z{len(os.listdir(self.d))}.zip")
        with zipfile.ZipFile(p, "w") as z:
            for n, b in members:
                z.writestr(n, b)
            z.writestr("SHA256SUMS", sums)
        return rc.check(p, "WO-X99")

    def _h(self, b):
        return hashlib.sha256(b.encode()).hexdigest()

    def test_unlisted_bad_line_drive_dup_mixed_undated(self):
        ret = SIG + "ok\n"
        kinds = lambda r: {x.split()[0] for x in r["problems"]}
        self.assertIn("NOT_LISTED", kinds(self._z([("return.md", ret), ("x.bin", "B")], f"{self._h(ret)}  return.md\n")))
        self.assertIn("BAD_HASH_LINE", kinds(self._z([("return.md", ret)], f"{self._h(ret)}  return.md\nzz  junk\n")))
        self.assertIn("UNSAFE_PATH", kinds(self._z([("return.md", ret), ("C:/x.txt", SIG)], f"{self._h(ret)}  return.md\n")))
        other = "written by: Someone (Other) · WO-X99 · 2026-12-07\n"
        self.assertIn("MIXED_SIGNERS", kinds(self._z([("return.md", ret), ("a.txt", other)],
                                                     f"{self._h(ret)}  return.md\n{self._h(other)}  a.txt\n")))
        undated = "quoted: written by: Someone (Other) · WO-X99\n"
        self.assertIn("UNSIGNED", kinds(self._z([("return.md", ret), ("a.txt", undated)],
                                               f"{self._h(ret)}  return.md\n{self._h(undated)}  a.txt\n")))
        late = "x" * 5000 + "\n" + SIG
        self.assertEqual(self._z([("return.md", ret), ("a.csv", late)],
                                 f"{self._h(ret)}  return.md\n{self._h(late)}  a.csv\n")["state"], "STRUCTURE_OK")

    def test_pin_needs_its_repo_line_and_full_agreement(self):
        p = os.path.join(self.d, "pin.zip")
        ret = SIG + "heads Other=1234567fffffffffffffffffffffffffffffffff\n"
        _zip(p, {"return.md": ret})
        r = rc.check(p, "WO-X99", {"JinnZ2": "1234567000000000000000000000000000000000"})
        self.assertEqual(r["state"], "PROBLEMS")

    def test_stale_split_negated_unreadable_prefix(self):
        d = tempfile.mkdtemp()
        old = "Heat loss is zero"
        os.makedirs(os.path.join(d, "dispatch", "returns_live"))
        files = {"split.md": "Heat loss is\nzero\n", "neg.md": "Heat loss is zero; not wrong.\n",
                 "inv.md": "Heat loss is zero; wrong address on the invoice.\n",
                 os.path.join("dispatch", "returns_live", "r.md"): "Heat loss is zero\n",
                 "ok.md": "Heat loss is zero (WRONG, corrected 2026-12-07)\n"}
        for n, b in files.items():
            open(os.path.join(d, n), "w").write(b)
        open(os.path.join(d, "bad.md"), "wb").write(b"\xff\xfe\x00\xd8\x00")   # undecodable
        unread = []
        st = {h["file"]: h["state"] for h in ss.scan(d, [old], unread=unread)}
        self.assertEqual(st["split.md"], "CURRENT")
        self.assertEqual(st["neg.md"], "CURRENT")
        self.assertEqual(st["inv.md"], "CURRENT")
        self.assertEqual(st[os.path.join("dispatch", "returns_live", "r.md")], "CURRENT")
        self.assertEqual(st["ok.md"], "MARKED")
        self.assertEqual(unread, ["bad.md"])


class IndusWoX33(unittest.TestCase):
    def test_sh_backslash_carried_json_sig_unsignable(self):
        d = tempfile.mkdtemp(); p = os.path.join(d, "i.zip")
        tool = "# written by: Claude (claude-opus-5-5) · TN11 build · 2026-12-07\nprint(1)\n"
        js = '{\n "_signature": "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-07",\n "a": 1\n}\n'
        _zip(p, {"return.md": SIG + "carried: tools/return_check.py; e.json is an empty fixture\n",
                 "tools/return_check.py": tool, "q.json": js, "e.json": "[]"})
        r = rc.check(p, "WO-X99")
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        self.assertTrue(any(n.startswith("CARRIED") for n in r["notes"]))
        self.assertTrue(any(n.startswith("UNSIGNABLE") for n in r["notes"]))
        p2 = os.path.join(d, "j.zip"); _zip(p2, {"return.md": SIG + "ok\n", "run.sh": "echo hi\n",
                                               "..\\..\\evil.txt": SIG})
        kinds = {x.split()[0] for x in rc.check(p2, "WO-X99")["problems"]}
        self.assertTrue({"UNSIGNED", "UNSAFE_PATH"} <= kinds)


class KimiWoX35(unittest.TestCase):
    """Regression cases from Kimi's WO-X35 run (fixtures rebuilt here)."""
    def _scan(self, body):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "n.md"), "w").write(body)
        return [h["state"] for h in ss.scan(d, ["70-82 mph in the record are gusts"])]

    def test_marker_phrases(self):
        old = "70-82 mph in the record are gusts"
        self.assertEqual(self._scan(f"WRONG, see CORR-12: {old}\n"), ["MARKED"])
        self.assertEqual(self._scan(f"{old}, found wrong 2026-12-07\n"), ["MARKED"])
        self.assertEqual(self._scan(f"I threaded it the wrong way and then wrote: {old}\n"), ["CURRENT"])
        self.assertEqual(self._scan(f"the line is not only wrong but misleading: {old}\n"), ["MARKED"])
        self.assertEqual(self._scan(f"that line is not even remotely wrong: {old}\n"), ["CURRENT"])
        self.assertEqual(self._scan("70-82 mph in\nthe record\nare gusts\n"), ["CURRENT"])

    def test_csv_read_by_default(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "data.csv"), "w").write('2026,"70-82 mph in the record are gusts"\n')
        self.assertEqual([h["file"] for h in ss.scan(d, ["70-82 mph in the record are gusts"])], ["data.csv"])

    def test_return_check_declared_carried_bom_oneline_pins(self):
        d = tempfile.mkdtemp()
        kimi = "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-08\n"
        def z(name, members, sums_prefix=""):
            p = os.path.join(d, name)
            with zipfile.ZipFile(p, "w") as zz:
                lines = []
                for n, b in members.items():
                    zz.writestr(n, b)
                    lines.append(f"{hashlib.sha256(b.encode()).hexdigest()}  {n}")
                zz.writestr("SHA256SUMS", sums_prefix + "\n".join(lines) + "\n")
            return p
        carried = "notes\n\nwritten by: Claude (claude-opus-5-5) · TN11 build · 2026-12-07\n"
        r = rc.check(z("a.zip", {"return.md": kimi, "notes.txt": carried}), "WO-X99")
        self.assertTrue(any(x.startswith("CARRIED_UNDECLARED") for x in r["problems"]))
        r = rc.check(z("b.zip", {"return.md": kimi + "carried: notes.txt\n", "notes.txt": carried}), "WO-X99")
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        r = rc.check(z("c.zip", {"return.md": kimi, "n.adoc": "unsigned text\n"}), "WO-X99")
        self.assertTrue(any(x.startswith("UNSIGNED n.adoc") for x in r["problems"]))
        r = rc.check(z("d.zip", {"return.md": kimi}, sums_prefix="\ufeff"), "WO-X99")
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        one = '{"signature": "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-08", "v": 1}\n'
        r = rc.check(z("e.zip", {"return.md": kimi, "data.json": one}), "WO-X99")
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        full = "72df7e676784f0db9eb86160a2eac057eed04ecf"
        r = rc.check(z("f.zip", {"return.md": kimi + f"heads: the dispatch repo, main {full}\n"}), "WO-X99",
                     {"JinnZ2": full})
        self.assertEqual(r["state"], "STRUCTURE_OK", r["problems"])
        r = rc.check(z("g.zip", {"return.md": kimi + "heads: JinnZ2 main aaa111bbb222\nnotes: JinnZ2 issue 72df7e6 closed, not a head\n"}),
                     "WO-X99", {"JinnZ2": full})
        self.assertEqual(r["state"], "PROBLEMS")


class PriorRead(unittest.TestCase):
    """TN26 prior-read gate (prior_read.py)."""

    def setUp(self):
        import prior_read
        self.pr = prior_read
        self.d = tempfile.mkdtemp()
        w = lambda rel, body, mode="w": (os.makedirs(os.path.dirname(os.path.join(self.d, rel)), exist_ok=True),
                                         open(os.path.join(self.d, rel), mode).write(body))
        w("dispatch/BUS_LOG.md", "2026-12-11 05:52 BUS NOTE | Karst, Jones & Hoeksema 2023 mycorrhizal review\n")
        w("dispatch/returns/WO-A/OWNER_READING_2026-12-11.md",
          "Owner's audit of Karst: vote count, not effect size; no common denominator. OBSERVED field channel.\n"
          "mycorrhizal networks, forest floor\n")
        w("audit/repositories/forest-repo.json", '{"files": [\n  "docs/audits_2026_11/scope_audit_karst_2023.pdf"\n]}\n')
        w("notes/caves.md", "karst voids under highways, cave survey\n")
        self.roots = [self.d]

    def g(self, **kw):
        a = dict(roots=self.roots, source="Karst 2023", terms=["karst"], near=["mycorrhiz", "hoeksema", "audit"])
        a.update(kw)
        return self.pr.gate(**a)

    def test_found_starts_at_audit_record_and_near_drops_cave_hit(self):
        r = self.g(searched=["memory", "chats"])
        self.assertEqual(r["state"], "FOUND")
        self.assertTrue(r["line"].startswith("PRIOR-READ: FOUND audit/repositories/forest-repo.json"), r["line"])
        self.assertIn("linked repo forest-repo", r["hits"][0]["text"])
        self.assertEqual([h["class"] for h in r["hits"]], ["audit", "owner", "bus log"])
        self.assertIn("OBSERVED", r["hits"][1]["tags"])
        self.assertFalse(any("caves" in h["where"] for h in r["hits"]))
        self.assertTrue(any("caves" in h["where"] for h in self.g(near=[])["hits"]))

    def test_not_found_needs_every_part_declared(self):
        r = self.g(terms=["simard"], near=[])
        self.assertEqual(r["state"], "UNCHECKED")          # memory and chats not declared: never assume unread
        self.assertIn("memory not declared", r["line"])
        self.assertEqual({i["state"] for i in r["open_items"]}, {"BLOCKED"})
        r = self.g(terms=["simard"], near=[], searched=["memory", "chats"])
        self.assertEqual(r["state"], "NOT FOUND")
        self.assertIn("terms simard", r["line"])
        self.assertEqual(r["open_items"][-1]["state"], "NONE_FOUND")
        r = self.g(terms=["simard"], near=[], searched=["memory"], unreachable=["chats=no chat tool"])
        self.assertEqual(r["state"], "UNCHECKED")
        self.assertIn("no chat tool", r["line"])
        r = self.g(terms=["simard"], near=[], found=["memory=/areas/forest.md"], unreachable=["chats=x"])
        self.assertEqual(r["state"], "FOUND")
        self.assertIn("/areas/forest.md", r["line"])

    def test_unread_file_and_missing_root_are_unchecked_not_clean(self):
        with open(os.path.join(self.d, "notes", "bad.md"), "wb") as f:
            f.write(b"\xff\xfe\x00\xd8 broken")              # utf-16 BOM then a lone surrogate
        with open(os.path.join(self.d, "notes", "scan.png"), "wb") as f:
            f.write(b"\x89PNG\x00\x00")
        r = self.g(terms=["simard"], near=[], searched=["memory", "chats"])
        self.assertEqual(r["state"], "UNCHECKED", r["line"])
        self.assertIn("unread", r["line"])
        r = self.g(roots=[self.d, os.path.join(self.d, "not-cloned")], terms=["simard"], near=[],
                   searched=["memory", "chats"])
        self.assertEqual(r["state"], "UNCHECKED")
        self.assertIn("not present", r["line"])

    def test_non_text_file_matched_by_name_only(self):
        os.makedirs(os.path.join(self.d, "docs"))
        with open(os.path.join(self.d, "docs", "karst_mycorrhizal_audit.pdf"), "wb") as f:
            f.write(b"%PDF\x00 karst")
        h = [h for h in self.g()["hits"] if h["where"].endswith(".pdf")]
        self.assertEqual(len(h), 1)
        self.assertIn("content not read", h[0]["text"])

    def test_claims_on_record_partial_new(self):
        r = self.g(searched=["memory", "chats"], claims=["vote count not effect size",
                                                         "no common denominator in tracer sites",
                                                         "fungal hyphae move nitrogen downhill"])
        states = [c["state"] for c in r["claims"]]
        self.assertEqual(states, ["ON RECORD", "PARTIAL", "NEW"])
        self.assertIn("OWNER_READING", r["claims"][0]["where"])
        self.assertIsNone(r["claims"][2]["where"])

    def test_cli_exit_codes(self):
        base = [self.d, "--source", "Karst 2023", "--term", "karst"]
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(self.pr.main(base + ["--near", "mycorrhiz"]), 0)
            self.assertEqual(self.pr.main([self.d, "--source", "Simard", "--searched", "memory",
                                           "--searched", "chats"]), 1)
            self.assertEqual(self.pr.main([self.d, "--source", "Simard"]), 3)
        self.assertIn("PRIOR-READ: FOUND", out.getvalue())
        self.assertIn("G9:", out.getvalue())


if __name__ == "__main__":
    unittest.main()
