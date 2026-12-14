"""Tests for return_check (TN11), stale_scan (TN22), order_packet (TN23) and prior_read (TN26). stdlib unittest.
written by: Claude (claude-opus-5-5) · TN11/TN22 tests · 2026-12-07 · co-authored, CC0"""
import hashlib
import os
import tempfile
import unittest
import zipfile

import order_packet as op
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


ORDER = """written by: Claude (claude-opus-5-5) · WO-X99 · 2026-12-14
WO-X99      packet test order
heads:      JinnZ2/JinnZ2 1111111111111111111111111111111111111111
            Mathematic-economics 2222222222222222222222222222222222222222
rules:
R1  tags on every claim
steps:      numbered; stop rule per step
S1  read the station file; expect 3 rows
S2  count cold days; expect a count with its rule
S3  write the table
need:       WHAT the count
do not:     post, push or commit,
            or merge
return:     one file
"""


class OrderPacket(unittest.TestCase):
    """TN23 (GPT WO-X25 TN-GPT5). GPT's named tests: interrupted write, modified input before restart, wrong SHA,
    partial output mistaken for success, forbidden operation, missing part, absent required id."""
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.order = os.path.join(self.d, "WO-X99.md")
        open(self.order, "w", encoding="utf-8").write(ORDER)
        self.who = {"agent": "Kimi", "model": "kimi-k3", "operator": "Kimi Claw", "session": "none"}
        self.grok = {"agent": "Grok", "model": "grok-5", "operator": "Grok app", "session": "none"}
        self.cpf = os.path.join(self.d, "cp.json")
        cp, probs = op.init(self.order, self.who)
        self.assertEqual(probs, [])
        op.save(self.cpf, cp, self.who)

    def _out(self, name, body):
        open(os.path.join(self.d, name), "w", encoding="utf-8").write(body)
        return name

    def _mark(self, *a, **k):
        cp, _ = op.load(self.cpf)
        probs = op.mark(cp, *a, root=self.d, **k)
        if not probs:
            op.save(self.cpf, cp, a[2])
        return probs

    def test_parse_order(self):
        cp, _ = op.load(self.cpf)
        self.assertEqual(cp["order_id"], "WO-X99")
        self.assertEqual([s["id"] for s in cp["steps"]], ["S1", "S2", "S3"])       # R1 is a rule, not a step
        self.assertEqual(cp["heads"], {"JinnZ2": "1" * 40, "Mathematic-economics": "2" * 40})
        self.assertEqual(sorted(cp["forbidden_ops"]), ["commit", "merge", "post", "push"])
        self.assertIn('"_signature": "written by: Kimi (kimi-k3) · WO-X99 ·', open(self.cpf, encoding="utf-8").read())

    def test_absent_required_id_and_no_steps(self):
        bare = os.path.join(self.d, "bare.md")
        open(bare, "w").write("a note with no id\nheads: X 1111111111111111111111111111111111111111\n")
        _, probs = op.init(bare, self.who)
        kinds = {p.split()[0].rstrip(":") for p in probs}
        self.assertIn("BAD_ORDER_ID", kinds)
        self.assertIn("NO_STEPS", kinds)
        self.assertEqual(op.main(["init", bare, "--agent", "K", "--model", "k", "--out",
                                  os.path.join(self.d, "x.json")]), 1)
        self.assertFalse(os.path.exists(os.path.join(self.d, "x.json")))          # refused, nothing written
        self.assertTrue(self._mark("S9", "DONE", self.who, "x")[0].startswith("UNKNOWN_STEP"))

    def test_done_needs_evidence_and_real_files(self):
        self.assertTrue(self._mark("S1", "DONE", self.who)[0].startswith("NO_EVIDENCE"))
        self.assertTrue(self._mark("S1", "DONE", self.who, "3 rows", outputs=["nope.csv"])[0].startswith("MISSING_FILE"))
        self.assertTrue(self._mark("S1", "BLOCKED", self.who)[0].startswith("NO_ATTEMPT"))
        self.assertTrue(self._mark("S1", "RETEST", self.who, "x")[0].startswith("BAD_STATE"))

    def test_forbidden_operation(self):
        self.assertTrue(self._mark("S3", "DONE", self.who, "table", ops=["push"])[0].startswith("FORBIDDEN_OP"))
        self.assertEqual(self._mark("S3", "DONE", self.who, "table", ops=["push"],
                                    allowed_by="your route already pushes bus returns (B3)"), [])

    def test_resume_lists_pending_only_and_carries_done(self):
        o = self._out("s1.csv", "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-14\na,b\n")
        self.assertEqual(self._mark("S1", "DONE", self.who, "3 rows", outputs=[o], exit_code=0), [])
        self.assertEqual(self._mark("S2", "BLOCKED", self.who, attempt="HTTP 403 at the archive",
                                    holder="the state DOT", fallback="GHCN daily"), [])
        cp, _ = op.load(self.cpf)
        p = op.plan(cp, self.order, {"JinnZ2": "1111111"}, self.d)
        self.assertEqual(p["state"], "RESUME")
        self.assertEqual([(s["id"], s["state"]) for s in p["pending"]], [("S2", "BLOCKED"), ("S3", "PENDING")])
        self.assertEqual([s["id"] for s in p["carried"]], ["S1"])
        text = op.render(cp, p)
        self.assertIn("no blind retry", text)
        self.assertIn("not this run's independent result", text)
        self.assertNotIn("S1     ", text.split("PENDING ONLY")[1].split("CARRIED")[0])

    def test_modified_input_or_output_before_restart_is_retest(self):
        i = self._out("in.csv", "station,temp\n")
        o = self._out("s1.csv", "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-14\n3 rows\n")
        self._mark("S1", "DONE", self.who, "3 rows", outputs=[o], inputs=[i])
        self._out("in.csv", "station,temp\nedited,1\n")
        cp, _ = op.load(self.cpf)
        p = op.plan(cp, self.order, None, self.d)
        s1 = [s for s in p["pending"] if s["id"] == "S1"][0]
        self.assertEqual(s1["state"], "RETEST")
        self.assertIn("input changed", s1["why"])
        os.remove(os.path.join(self.d, o))
        p = op.plan(op.load(self.cpf)[0], self.order, None, self.d)
        self.assertIn("output missing", [s for s in p["pending"] if s["id"] == "S1"][0]["why"])

    def test_partial_is_never_success(self):
        o = self._out("half.csv", "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-14\nrow 1 of 3\n")
        self.assertEqual(self._mark("S1", "PARTIAL", self.who, outputs=[o]), [])
        p = op.plan(op.load(self.cpf)[0], self.order, None, self.d)
        self.assertEqual(p["carried"], [])
        self.assertIn(("S1", "PARTIAL"), [(s["id"], s["state"]) for s in p["pending"]])
        self.assertIn("partial output is not success", op.render(op.load(self.cpf)[0], p))

    def test_wrong_sha_and_changed_order(self):
        o = self._out("s1.csv", "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-14\n")
        self._mark("S1", "DONE", self.who, "3 rows", outputs=[o])
        cp, _ = op.load(self.cpf)
        p = op.plan(cp, self.order, {"JinnZ2": "abcdef1234"}, self.d)
        self.assertTrue(any(x.startswith("HEAD_MOVED JinnZ2") for x in p["problems"]))
        self.assertEqual([s for s in p["pending"] if s["id"] == "S1"][0]["state"], "RETEST")
        self.assertEqual(op.plan(cp, self.order, {"JinnZ2": "1111"}, self.d)["problems"], [])  # too short to compare
        open(self.order, "a").write("S4  a step added after the checkpoint\n")
        p = op.plan(cp, self.order, None, self.d)
        self.assertEqual(p["state"], "STOP")
        self.assertTrue(p["problems"][0].startswith("ORDER_CHANGED"))

    def test_interrupted_write_keeps_last_complete_checkpoint(self):
        self.assertEqual(self._mark("S1", "NOT_RUN", self.who), [])
        open(self.cpf + ".x.tmp", "w").write('{"schema": "TN23-CHE')               # a write cut off mid-file
        cp, notes = op.load(self.cpf)
        self.assertTrue(any(n.startswith("INTERRUPTED_WRITE_FOUND") for n in notes))
        self.assertEqual(op._step(cp, "S1")["state"], "NOT_RUN")
        open(self.cpf, "w").write('{"schema": "TN23-CHE')                          # the file itself damaged
        cp, notes = op.load(self.cpf)
        self.assertTrue(any(n.startswith("CHECKPOINT_DAMAGED_USED_PREV") for n in notes))
        self.assertEqual(cp["order_id"], "WO-X99")

    def test_pack_verify_and_tamper(self):
        o = self._out("s1.csv", "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-14\n3 rows\n")
        self._mark("S1", "DONE", self.who, "3 rows", outputs=[o])
        cp, _ = op.load(self.cpf)
        z = os.path.join(self.d, "packet.zip")
        r = op.pack(cp, self.order, z, self.grok, self.d)                         # another family resumes
        self.assertEqual(r["state"], "PACKED", r["problems"])
        v = op.verify(z)
        self.assertEqual(v["state"], "PACKET_OK", v["problems"])
        self.assertIn("Grok (grok-5)", v["runners"])
        with zipfile.ZipFile(z) as zin:
            self.assertEqual(sorted(zin.namelist()), ["RESUME.md", "SHA256SUMS", "checkpoint.json",
                                                      "order/WO-X99.md", "outputs/s1.csv"])
            items = {n: zin.read(n) for n in zin.namelist()}
        bad = os.path.join(self.d, "bad.zip")
        with zipfile.ZipFile(bad, "w") as zout:
            for n, b in items.items():
                zout.writestr(n, b.replace(b"3 rows", b"4 rows") if n == "outputs/s1.csv" else b)
        kinds = {x.split()[0] if not x.startswith("TN11") else x.split()[1] for x in op.verify(bad)["problems"]}
        self.assertTrue({"OUTPUT_CHANGED", "HASH_MISMATCH"} <= kinds)
        miss = os.path.join(self.d, "miss.zip")
        with zipfile.ZipFile(miss, "w") as zout:
            for n, b in items.items():
                if n != "checkpoint.json":
                    zout.writestr(n, b)
        self.assertIn("NO_CHECKPOINT", op.verify(miss)["problems"])

    def test_pack_with_missing_output_says_so(self):
        o = self._out("s1.csv", "written by: Kimi (kimi-k3) · WO-X99 · 2026-12-14\n")
        self._mark("S1", "DONE", self.who, "3 rows", outputs=[o])
        os.remove(os.path.join(self.d, o))
        r = op.pack(op.load(self.cpf)[0], self.order, os.path.join(self.d, "p.zip"), self.who, self.d)
        self.assertEqual(r["state"], "PACKED_WITH_GAPS")
        with zipfile.ZipFile(os.path.join(self.d, "p.zip")) as z:
            self.assertIn("output missing: s1.csv", z.read("RESUME.md").decode())

    def test_git_head_from_files(self):
        g = os.path.join(self.d, "clone", ".git", "refs", "heads")
        os.makedirs(g)
        open(os.path.join(self.d, "clone", ".git", "HEAD"), "w").write("ref: refs/heads/main\n")
        open(os.path.join(g, "main"), "w").write("1" * 40 + "\n")
        self.assertEqual(op.git_head(os.path.join(self.d, "clone")), "1" * 40)
        self.assertIsNone(op.git_head(os.path.join(self.d, "nowhere")))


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


class OpenItemsTN9(unittest.TestCase):
    """TN9 open-items ledger (open_items.py)."""
    def test_classify(self):
        import open_items as oi
        self.assertEqual(oi.classify_line("Missing values: MISSING / BLOCKED / UNKNOWN / NOT_APPLICABLE"), "DEFINITION")
        self.assertEqual(oi.classify_line("authenticated: UNKNOWN"), "HEADER")
        self.assertEqual(oi.classify_line("step 2: expected rows or NONE_FOUND · got 8"), "DEFINITION")
        self.assertEqual(oi.classify_line("USC00211840|1959|365|UNKNOWN|UNKNOWN|UNKNOWN"), [("UNKNOWN", "UNKNOWN")])
        self.assertEqual(oi.classify_line("not checked: none"), [])
        self.assertEqual(oi.classify_line("not checked: return bodies; NOT_READ sealed files"),
                         [("NOT_LOOKED", "not checked:")])
        self.assertEqual(oi.classify_line("F1 BLOCKED (fetch failed twice); E2 NONE_FOUND"),
                         [("BLOCKED", "BLOCKED"), ("NONE_FOUND", "NONE_FOUND")])
        self.assertEqual(oi.classify_line("state NOT_FOUND_INDEXED"), [("NONE_FOUND", "NOT_FOUND_INDEXED")])
        self.assertEqual(oi.classify_line("cell KNOWING_UNSETTLED"), [])
        self.assertEqual(oi.classify_line("closes GAP-3 too"), [])

    def _tree(self):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, "dispatch", "returns", "WO-T1"))
        open(os.path.join(d, "dispatch", "BUS_LOG.md"), "w").write(
            "2026-12-10 08:00 CST WO-T1 OPEN -> Kimi | x\n2026-12-11 09:00 CST WO-T1 RETURNED Kimi (kimi-k3) | y\n"
            "2026-12-12 09:00 CST WO-T2 OPEN -> GPT | z\n2026-12-13 09:00 CST WO-T3 OPEN -> Grok | z\n")
        body = ("written by: Kimi (kimi-k3) · WO-T1 · 2026-12-11\nE1 source BLOCKED (403)\n"
                "GAP-1 the split has no triage row.\nClose by: file a retrospective row.\n"
                "S1|2020|UNKNOWN|UNKNOWN\nS2|2021|UNKNOWN|UNKNOWN\nauthenticated: UNKNOWN\n")
        open(os.path.join(d, "dispatch", "returns", "WO-T1", "Kimi.md"), "w").write(body)
        with zipfile.ZipFile(os.path.join(d, "dispatch", "returns", "WO-T1", "Kimi.zip"), "w") as z:
            z.writestr("Kimi.md", body)
            z.writestr("tool.py", "state = 'UNKNOWN'\n")
            z.writestr("map.png", b"\x89PNG")
        return d

    def test_scan_dedupe_table_age_coverage(self):
        import open_items as oi
        d = self._tree()
        res = oi.scan(d, today="2026-12-14", git=False)
        it = list(res["items"].values())
        self.assertEqual(sorted(r["marker"] for r in it), ["BLOCKED", "GAP", "UNKNOWN"])
        blocked = [r for r in it if r["marker"] == "BLOCKED"][0]
        self.assertEqual(blocked["locator_count"], 2)                 # .md and the zip copy: one item
        self.assertEqual((blocked["order"], blocked["family"], blocked["date"]), ("WO-T1", "Kimi", "2026-12-11"))
        self.assertEqual((blocked["age_orders"], blocked["age_days"]), (2, 3))
        gap = [r for r in it if r["marker"] == "GAP"][0]
        self.assertEqual(gap["filler"], "file a retrospective row.")
        table = [r for r in it if r["marker"] == "UNKNOWN"]
        self.assertTrue(all(r["table"] for r in table))
        self.assertEqual(sum(r["locator_count"] for r in table), 4)  # 2 rows x 2 copies, grouped per file
        self.assertEqual(res["skipped"]["HEADER"], 2)
        self.assertEqual(res["skipped"]["CODE"], 1)
        self.assertEqual(len(res["unread"]), 1)

    def test_ledger_keeps_notes_and_gone_items(self):
        import open_items as oi
        d = self._tree()
        led = os.path.join(d, "dispatch", "OPEN_ITEMS.jsonl")
        self.assertEqual(oi.main([d, "--write", "--today", "2026-12-14"]), 3)   # 3: one unread member (png)
        gap = [i for i, r in oi.load_ledger(led).items() if r["marker"] == "GAP"][0]
        bl = [i for i, r in oi.load_ledger(led).items() if r["marker"] == "BLOCKED"][0]
        self.assertEqual(oi.main([d, "--try", bl, "refetched, 403 again", "--by", "Grok", "--today", "2026-12-15"]), 0)
        self.assertEqual(oi.main([d, "--close", gap, "row filed, DISAGREEMENT_TRIAGE.md", "--by", "Kimi"]), 0)
        os.remove(os.path.join(d, "dispatch", "returns", "WO-T1", "Kimi.zip"))
        open(os.path.join(d, "dispatch", "returns", "WO-T1", "Kimi.md"), "w").write(
            "written by: Kimi (kimi-k3) · WO-T1\nE1 source BLOCKED (403)\n")
        self.assertEqual(oi.main([d, "--write", "--today", "2026-12-16"]), 0)
        led2 = oi.load_ledger(led)
        self.assertEqual(led2[bl]["tries"], [{"date": "2026-12-15", "by": "Grok", "what": "refetched, 403 again"}])
        self.assertTrue(led2[bl]["seen"])
        self.assertEqual((led2[gap]["state"], led2[gap]["seen"]), ("FILLED", False))   # file gone: kept, not dropped
        self.assertEqual(oi.main([d, "--show", "OI-0000000000"]), 1)
        md = open(os.path.join(d, "dispatch", "OPEN_ITEMS.md"), encoding="utf-8").read()
        self.assertIn("by class", md)


if __name__ == "__main__":
    unittest.main()
