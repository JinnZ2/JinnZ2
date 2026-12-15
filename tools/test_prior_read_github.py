#!/usr/bin/env python3
"""Offline stdlib unittest suite for tools/prior_read_github.py (TN26 GitHub + phone companion).
written by: Perplexity Computer (Gemini 4 Carbon, self-report) - 2026-12-14 - CC0

All GitHub endpoints are mocked via urllib.request.urlopen and shutil.which; no live network calls run.
"""

import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prior_read_github as prg


class _FakeResp:
    def __init__(self, status, body_text):
        self.status = status
        self._raw = body_text.encode("utf-8")

    def read(self):
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class PriorReadGithubTests(unittest.TestCase):
    def setUp(self):
        prg._HTTP_CACHE.clear()
        self.d = tempfile.mkdtemp(prefix="tn26_gh_ut_")
        os.makedirs(os.path.join(self.d, "audit"))
        os.makedirs(os.path.join(self.d, "dispatch", "returns", "WO-COMP-DEBATE1"))
        os.makedirs(os.path.join(self.d, "notes"))

        with open(os.path.join(self.d, "audit", "REPOSITORY_STATUS.json"), "w", encoding="utf-8") as f:
            json.dump([
                {
                    "repository": "JinnZ2/thermodynamic-accountability-framework",
                    "existing_audit_paths": [
                        "docs/audits_2026_11/decision_model_blind_spots_jev_llm.pdf",
                        "docs/audits_2026_11/scope_audit_karst_2023_mycorrhizal_networks.pdf",
                        "docs/audits_2026_11/what_ai_thinks_transcript_audit.pdf",
                    ],
                }
            ], f)

        with open(os.path.join(self.d, "dispatch", "BUS_LOG.md"), "w", encoding="utf-8") as f:
            f.write(
                "2026-12-11 BUS NOTE | Owner OBSERVED; Claude N1 WITHDRAWN; "
                "Karst, Jones & Hoeksema 2023 doi 10.1038/s41559-023-01986-1\n"
            )

        zpath = os.path.join(self.d, "dispatch", "returns", "WO-COMP-DEBATE1", "packet.zip")
        with zipfile.ZipFile(zpath, "w") as zf:
            zf.writestr("Luna-round2.md", "Draft cited Karst,\nJones & Hoeksema\n2023 [UNMEASURED].\n")

        with open(os.path.join(self.d, "notes", "geology.md"), "w", encoding="utf-8") as f:
            f.write("Dolomite karst sinkholes and cave drainage in 2023.\n")

        # Self-named copies inside the tree must be ignored.
        with open(os.path.join(self.d, "prior_read_github.py"), "w", encoding="utf-8") as f:
            f.write("Roper, Seminara et al. 2010 doi 10.1073/pnas.1003577107\n")

    def tearDown(self):
        prg._HTTP_CACHE.clear()
        shutil.rmtree(self.d, ignore_errors=True)

    def test_local_found_ranks_audit_owner_zip_and_ignores_neighbors(self):
        res = prg.check_prior_read(
            author="Karst, Jones & Hoeksema 2023",
            doi="10.1038/s41559-023-01986-1",
            near="mycorrhiz",
            local_roots=[self.d],
            use_github=False,
        )
        self.assertEqual(res["state"], "FOUND")
        self.assertTrue(res["line"].startswith("PRIOR-READ: FOUND "))
        wheres = [h["where"] for h in res["hits"]]
        self.assertIn("scope_audit_karst_2023_mycorrhizal_networks.pdf", wheres[0])
        self.assertFalse(any("decision_model_blind_spots" in w for w in wheres))
        self.assertFalse(any("geology.md" in w for w in wheres))

        res_all = prg.check_prior_read(
            author="Karst, Jones & Hoeksema 2023",
            doi="10.1038/s41559-023-01986-1",
            local_roots=[self.d],
            use_github=False,
        )
        classes = [h["class"] for h in res_all["hits"]]
        self.assertEqual(classes[:3], ["audit", "owner", "return"])
        self.assertTrue(any("packet.zip!Luna-round2.md" in h["where"] for h in res_all["hits"]))

    def test_local_not_found_and_unchecked_guards(self):
        absent = prg.check_prior_read(
            author="Roper, Seminara, Bandi, Cobb, Dillard & Pringle 2010",
            doi="10.1073/pnas.1003577107",
            local_roots=[self.d],
            use_github=False,
        )
        # Self-named prior_read_github.py had Roper in it and must be ignored.
        self.assertEqual(absent["state"], "NOT FOUND")
        self.assertIn("memory, past chats, binary interiors not reachable by script", absent["line"])

        missing = prg.check_prior_read(
            author="Roper, Seminara et al. 2010",
            local_roots=[os.path.join(self.d, "not_cloned")],
            use_github=False,
        )
        self.assertEqual(missing["state"], "UNCHECKED")
        self.assertIn("missing local root", missing["line"])

        with open(os.path.join(self.d, "notes", "corrupt.md"), "wb") as f:
            f.write(b"\xff\xfe\x00\xd8 broken utf16")
        unread = prg.check_prior_read(
            author="Roper, Seminara et al. 2010",
            local_roots=[self.d],
            use_github=False,
        )
        self.assertEqual(unread["state"], "UNCHECKED")
        self.assertIn("unreadable file", unread["line"])

        empty = prg.check_prior_read(local_roots=[self.d], use_github=False)
        self.assertEqual(empty["state"], "UNCHECKED")

    def test_citation_window_rejects_distant_unrelated_tokens(self):
        spec = prg.parse_source(author="Karst, Jones & Hoeksema 2023")
        far_lines = "Karst topography note.\n" + ("filler line\n" * 8) + "Filed in 2023.\n"
        self.assertEqual(prg._scan_text("repo", "notes/far.md", far_lines, spec), [])
        wrapped = "As argued by Karst,\nJones & Hoeksema\n(2023) in forest plots.\n"
        self.assertTrue(len(prg._scan_text("repo", "notes/near.md", wrapped, spec)) >= 1)

    def test_github_authenticated_search_and_incomplete_results_guard(self):
        def fake_urlopen(req, timeout=15, context=None):
            url = req.full_url
            if "/search/code" in url and "s41559-023-01986-1" in url:
                payload = {
                    "incomplete_results": False,
                    "items": [{
                        "path": "docs/audits_2026_11/README.md",
                        "repository": {"full_name": "JinnZ2/thermodynamic-accountability-framework"},
                        "text_matches": [{
                            "fragment": "Karst, Jones & Hoeksema 2023 (10.1038/s41559-023-01986-1) [OBSERVED]"
                        }],
                    }],
                }
                return _FakeResp(200, json.dumps(payload))
            if "/search/code" in url and "incompleteprobe" in url:
                return _FakeResp(200, json.dumps({"incomplete_results": True, "items": []}))
            if "/search/code" in url:
                return _FakeResp(200, json.dumps({"incomplete_results": False, "items": []}))
            if "REPOSITORY_STATUS.json" in url:
                return _FakeResp(200, "[]")
            return _FakeResp(404, "")

        with mock.patch("urllib.request.urlopen", side_effect=fake_urlopen):
            found = prg.check_prior_read(
                author="Karst, Jones & Hoeksema 2023",
                doi="10.1038/s41559-023-01986-1",
                token="fake-token",
            )
            self.assertEqual(found["state"], "FOUND")
            self.assertIn("thermodynamic-accountability-framework:docs/audits_2026_11/README.md", found["line"])

            clean_absent = prg.check_prior_read(
                author="Roper, Seminara et al. 2010",
                doi="10.1073/pnas.1003577107",
                token="fake-token",
            )
            self.assertEqual(clean_absent["state"], "NOT FOUND")
            self.assertIn("urllib+token", clean_absent["line"])

            prg._HTTP_CACHE.clear()
            incomp = prg.check_prior_read(query="incompleteprobe 2021", token="fake-token")
            self.assertEqual(incomp["state"], "UNCHECKED")
            self.assertIn("incomplete_results=true", incomp["line"])

    def test_github_zero_token_codepad_fallback(self):
        def fake_urlopen(req, timeout=15, context=None):
            url = req.full_url
            if "/search/code" in url:
                raise urllib.error.HTTPError(url, 401, "Requires authentication", hdrs=None, fp=None)
            if "/git/trees/main" in url:
                return _FakeResp(200, json.dumps({"tree": [{"path": "dispatch/BUS_LOG.md"}]}))
            if url.endswith("audit/REPOSITORY_STATUS.json"):
                return _FakeResp(200, json.dumps([{
                    "repository": "JinnZ2/thermodynamic-accountability-framework",
                    "existing_audit_paths": ["docs/audits_2026_11/scope_audit_karst_2023_mycorrhizal_networks.pdf"],
                }]))
            if url.endswith("dispatch/BUS_LOG.md"):
                return _FakeResp(200, "2026-12-11 | Owner OBSERVED; Karst, Jones & Hoeksema 2023 10.1038/s41559-023-01986-1\n")
            return _FakeResp(200, "")

        with mock.patch("shutil.which", return_value=None), mock.patch("urllib.request.urlopen", side_effect=fake_urlopen):
            r_karst = prg.check_prior_read(
                author="Karst, Jones & Hoeksema 2023",
                doi="10.1038/s41559-023-01986-1",
                token="",
            )
            self.assertEqual(r_karst["state"], "FOUND")

            r_roper = prg.check_prior_read(
                author="Roper, Seminara et al. 2010",
                doi="10.1073/pnas.1003577107",
                token="",
            )
            self.assertEqual(r_roper["state"], "UNCHECKED")
            self.assertIn("HTTP 401", r_roper["line"])
            self.assertIn("GITHUB_TOKEN", r_roper["line"])

    def test_no_arg_codepad_entrypoint_and_cli_exit_codes(self):
        with mock.patch.object(prg, "LOCAL_ROOTS", [self.d]), mock.patch.object(prg, "USE_GITHUB", False):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = prg.main([])
            self.assertEqual(rc, 0)
            lines = [ln for ln in buf.getvalue().splitlines() if ln.strip()]
            self.assertEqual(len(lines), 2)
            self.assertTrue(lines[0].startswith("PRIOR-READ: FOUND "))
            self.assertTrue(lines[1].startswith("PRIOR-READ: NOT FOUND "))

        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(prg.main(["--author", "Karst 2023", "--local", self.d, "--no-github"]), 0)
            self.assertEqual(prg.main(["--author", "Roper 2010", "--local", self.d, "--no-github"]), 1)
            self.assertEqual(prg.main(["--author", "Roper 2010", "--local", os.path.join(self.d, "gone"), "--no-github"]), 3)


if __name__ == "__main__":
    unittest.main()
