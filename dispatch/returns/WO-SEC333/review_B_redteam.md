# Red-team: JinnZ2/JinnZ2 PR #333 — SECURITY.md

**PR:** https://github.com/JinnZ2/JinnZ2/pull/333  
**File:** SECURITY.md (commits 5392d8e + 44f6a5d)  
**Audience:** workers on phones, intermittent reception, mostly offline, power outages  
**Date of review:** 2026-12-08  
**Status tags used:** OBSERVED / DERIVED / PROPOSED

---

## 1. Short-window push: pinned ed25519 key + StrictHostKeyChecking yes on a hostile hotspot. Any remaining path?

**Attack.**  
On a hostile hotspot (truck-stop Wi-Fi, captive portal, rogue AP) the attacker proxies or replaces the GitHub SSH endpoint. With the key already in `known_hosts` and `StrictHostKeyChecking yes` + `HostKeyAlgorithms ssh-ed25519`, the client refuses a wrong host key and the push fails closed. No prompt, no work lost (commits are already local).

**Remaining paths (DERIVED):**
- User never ran the one-time pin on a trusted network → first connection still prompts; attacker answers “yes”.
- Phone SSH app (Termux, Working Copy, a-Shell, etc.) maintains its *own* known_hosts / trust store; the page only says “compare the fingerprint the app shows”. If the user skips that comparison, the pin is ineffective.
- Key is already loaded in `ssh-agent` without a short lifetime (`ssh-add -t`); a compromised device keeps the agent open.
- MITM that presents the *correct* host key but then fails the user-auth or injects after the session is up is out of scope for host-key pinning; the page correctly separates host-key identity from KEX secrecy.

**Does the page stop it?**  
Yes for the classic “accept wrong host key on first connect” case, *if* the pin was done on a trusted network and the client actually uses that known_hosts. Partial for phone apps.

**Fix (PROPOSED).**  
Explicitly require the pin step before any push from an untrusted network; add a one-liner that phones can paste into their own known_hosts equivalent; recommend `ssh-add -t 1h` (already present) and “one key per device + revoke on loss”. State that the protection is only as good as the first trusted pin.

---

## 2. Copy verification by commit id / sha256: can a modified copy pass? (SHA-1, lookalike repo names, a fake “commits” page)

**Attack.**
- Lookalike org/repo (`JinnZ2` vs `JinnZl`, `jinnz2`, etc.) or a fake GitHub-looking page that shows the expected 40-char SHA-1. User clones or copies the ID and believes it matches.
- SHA-1 collision on a commit object (theoretical; GitHub detects the known practical attacks, but the page still relies on SHA-1).
- Modified tree that keeps the same commit ID only if the attacker can also forge the parent chain and GitHub’s view of history — practically requires controlling the comparison source.
- USB / offline copy with no `.git` history: user has only a file + a claimed SHA-256 that was never checked against the live site.

**Does the page stop it?**  
Partially. It requires a full 40-char match against *github.com/JinnZ2/<repo>/commits* and marks history-less copies UNVERIFIED. It does not warn about lookalike domains/orgs or about trusting a screenshot/offline “commits” page. SHA-1 residual risk is acknowledged in the VOID section.

**Fix (PROPOSED).**
- Require comparison against the *exact* org/repo URL the user typed (or a short pinned allow-list).
- Prefer HTTPS clone + `git rev-parse HEAD` over any third-party “commits” page.
- For single files, require the SHA-256 from the live GitHub blob or a signed release asset, not a claimed hash.
- Note that GitHub’s SHA-1 collision detection is the practical bound today; treat any future SHA-256 object-format migration as a later improvement.

---

## 3. Running tools: is `python3 -I` from a repo-only folder enough on Termux / iOS apps? What escapes?

**Attack / residual.**  
`python3 -I` (isolated mode) ignores `PYTHONPATH`, user site-packages, and does not add the current directory to `sys.path` for the main script’s directory in the usual way — good against a planted `json.py` *next to the script*.

**Escapes that remain (DERIVED):**
- Script itself does `importlib`, `exec`, `eval`, or `open()` on attacker-controlled paths outside the repo.
- Non-stdlib folders that tell the user to `pip install -r requirements.txt`; a malicious `requirements.txt` or a lookalike index can still be pulled if the user is online.
- Termux / a-Shell / LibTerm / iOS Python apps often ship their own site-packages, have different isolation semantics, or allow the user to run from shared storage that already contains planted modules. `-I` is not universally available or identical on every phone Python.
- Native extensions or ctypes that reach outside the sandbox.
- Power-outage / partial write leaves a half-written tool that the next run treats as trusted.

**Does the page stop it?**  
Mostly for a clean CPython on a desktop with a pure-stdlib tool and a clean directory. Incomplete for phone environments and for any tool that performs dynamic loading or network fetches.

**Fix (PROPOSED).**
- State the exact guarantee of `-I` and that it is CPython-specific.
- Prefer “run only from a directory that contains *only* the verified checkout” and “turn airplane mode on”.
- For non-stdlib: “install only from the official index *after* verifying the requirements.txt against the same commit ID”.
- On Termux/iOS, recommend the app’s own isolation features (sandbox, no shared storage) in addition to `-I`.

---

## 4. OpenSSH post-quantum defaults: which hybrid kex does GitHub offer today?

**OBSERVED (from public sources, Dec 2026).**  
GitHub currently offers both hybrid post-quantum key exchanges for SSH:
- `sntrup761x25519-sha512` (enabled ~17 Sep 2025)
- `mlkem768x25519-sha256` (enabled ~14 Oct 2026)

Modern OpenSSH clients (9.9+/10.0+) prefer the ML-KEM hybrid by default; older clients fall back to sntrup or classical. GitHub’s own changelog and independent measurements confirm both are live on github.com (and most Enterprise Cloud regions; US data-residency region is the noted exception for FIPS reasons).

The page correctly says “keep OpenSSH current and do not override the default list” and leaves the exact server-side names as “Not checked here”. That is accurate at the time of writing; the negotiated line from `ssh -vv` is the operational answer.

**Citation sources:**  
GitHub Blog post-quantum SSH announcement (2025), subsequent ML-KEM enablement notes, OpenSSH pq.html, and multiple independent 2026 verification write-ups that show the negotiated algorithm on live connections.

---

## 5. Anything in the page that could hurt a user who follows it exactly (lockout, lost work, false confidence)?

| Item | Risk | Type | Notes / fix |
|------|------|------|-------------|
| `StrictHostKeyChecking yes` + pin | Lockout if GitHub rotates the host key | DERIVED | GitHub has not rotated the Ed25519 key in years; still, document how to update the pin (`ssh-keygen -R` + re-pin from the official fingerprints page on a trusted net). |
| `ConnectTimeout 20` / short ServerAlive | Premature failure on very slow links | DERIVED | Acceptable for short windows; user simply retries next window. No work lost. |
| Reliance on SHA-1 commit IDs | Theoretical collision / false match | OBSERVED (VOID already notes it) | Keep the VOID; do not claim cryptographic binding stronger than GitHub provides. |
| “No private reporting channel” | Public issue for a real secret | OBSERVED | Already warned; still the only channel. Consider enabling GitHub private vulnerability reporting later. |
| False confidence that pin + `-I` = full safety on phones | Under-isolation on Termux/iOS apps | DERIVED | Explicitly scope the guarantees to “CPython + clean directory + trusted first pin”. |
| Field-guide numbers treated as actionable after a single commit-ID check | Safety-critical error if the commit is the wrong one or the status tag is ignored | DERIVED | Section 5 already says treat PROPOSED/UNVERIFIED as test-only and prefer the stricter engineering standard. Reinforce that. |

No instruction causes irreversible loss of local commits or keys when followed as written. The largest practical hazards are (a) skipping the trusted-network pin and (b) treating a lookalike or history-less copy as verified.

---

## What was not checked

- Exact behaviour of every common phone SSH client’s known_hosts / trust UI.
- Live negotiation of GitHub’s KEX list from this environment (page already marks it thin/VOID).
- Whether any JinnZ2 tool currently performs network or dynamic imports that would defeat `-I`.
- GitHub’s current private-vulnerability-reporting status for the org.
- Practical SHA-1 collision resistance under GitHub’s current detection (accepted as the operational bound).

---

## Summary

The page is unusually careful for its audience (offline, phone, short windows). The residual risks above are the ones worth closing in a follow-up revision. Primary actionable items:

1. Make the “pin once on trusted network” step mandatory language before any push.
2. Explicit lookalike / domain warnings in the copy-verification section.
3. Scope the `python3 -I` guarantee and add phone-app notes.
4. Document host-key rotation recovery so StrictHostKeyChecking cannot produce a permanent lockout.
5. Keep the VOID on private reporting and SHA-1; consider enabling GitHub private vulnerability reporting when practical.

---

*Generated from red-team review of PR #333 SECURITY.md, 2026-12-08.*
