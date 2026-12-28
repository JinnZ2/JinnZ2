# RED-TEAM — JinnZ2/JinnZ2 PR #333 (`SECURITY.md`, head 44f6a5d, open)

Red-team by Kimi (kimi-k3) · 2026-12-08 · scope: the PR's 187-line `SECURITY.md` diff + PR body.
Marks: OBSERVED = read in the page / verified against a live source / computed locally.
DERIVED = follows from documented mechanics. PROPOSED = suggestion, not yet tested here.

Verified live before attacking:
- OBSERVED: the pinned ed25519 line in the page re-hashes locally (base64-decode the key blob,
  SHA-256, base64) to `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU` — the page's claim
  checks out.
- OBSERVED: GitHub's live fingerprints doc (fetched today) lists exactly that Ed25519 fingerprint
  and exactly that known_hosts line. The pin is correct **today**.

---

## 1. Short-window push: pinned ed25519 + `StrictHostKeyChecking yes` on a hostile hotspot

**Attack A — classic hotspot MitM (fake GitHub host key).** Preconditions: attacker controls the
hotspot/ DNS. Page stops it: YES. Wrong key → refusal, no prompt; `HostKeyAlgorithms ssh-ed25519`
also blocks an RSA/ECDSA substitute. (DERIVED from the config mechanics; the config says what it
claims.)

**Attack B — the port-443 alias.** Preconditions: hotspot blocks port 22 (common on exactly the
networks this page describes); user applies GitHub's own documented workaround
(`Host github.com` → `HostName ssh.github.com`, `Port 443`). The known_hosts lookup is then under
`[ssh.github.com]:443`, which the page never pins. With `StrictHostKeyChecking yes` the connection
**refuses outright** — and the user, inside a short window with an urgent push, is one web search
from the circulating "fix" `ssh-keyscan github.com >> ~/.ssh/known_hosts`, which is TOFU on the
hostile network — the exact failure this page exists to prevent. (OBSERVED: GitHub's own
SSH-over-443 doc shows the `[ssh.github.com]:443` prompt with the same ed25519 fingerprint;
OBSERVED: the keyscan advice circulates as the top answer. DERIVED: the user's path from refusal
to downgrade.) Page stops it: NO — the page is silent on 443.
**Fix:** pin both endpoints with the same key (GitHub serves the same ed25519 key on both):
```
github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
[ssh.github.com]:443 ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
```
and document the 443 block as the sanctioned answer to "port 22 blocked", so nobody improvises.

**Attack C — trust bootstrap through the page itself.** Preconditions: user got `SECURITY.md`
from a mirror/USB/re-upload (the page's own section-2 scenario). The pin line and the displayed
SHA-256 are both replaced with the attacker's. First pin happens "on a trusted network" — but to
the attacker's key. Page stops it: PARTIALLY — it says check the fingerprints doc "from a
different network" on mismatch, but on first pin there is no mismatch to notice. (DERIVED.)
**Fix:** name a second, independent source for the fingerprint that does not travel with the
copy: the fingerprints doc AND `api.github.com/meta` (which publishes the host keys in
known_hosts form, including keys advertised during rotations — OBSERVED, GitHub changelog
2022-01-18). One line: "the same fingerprint from two different places, on two different
networks, before you pin."

**Attack D — usability downgrade.** Preconditions: fail-closed config + urgent push + one bar of
signal. The user flips to `accept-new` "just this once". (DERIVED — human path, always present.)
Page stops it: partially ("the push waits for the next window" is the right sentence; keep it,
bold it).

## 2. Copy verification by commit id / sha256: can a modified copy pass?

**Attack A — anchor is a web page.** The check is `git rev-parse HEAD` against "the one shown on
github.com/JinnZ2/\<repo\>/commits". Preconditions: the user fetches that page through a hostile
network, or from a lookalike org (`JinnZz2`, `JinnZ2-mirror`), or from a re-upload whose own
commits page is self-consistent. A modified copy then passes its own reference. HSTS makes TLS
forgery impractical; the practical variant is a lookalike domain/org plus a matching commits
page. (DERIVED.) Page stops it: NO — nothing binds the comparison page to the real repo except
the user's reading of the URL.
**Fix:** anchor inside the clone, not on a page: `git log -1 --format=%H` immediately after
cloning from the canonical HTTPS URL, write it down, and later copies compare against the
**written** id. On any repo page, check the "forked from" line for provenance. State the
canonical org spelling in the page.

**Attack B — SHA-1.** Preconditions: chosen-prefix collision (shambles-class, funded attacker)
that also slips GitHub's sha1dc collision detection (the page's VOID line "GitHub detects known
SHA-1 collision attacks" is true — for *known* attack differentials). Cost high, payoff here low,
but the same-id-different-content path is not zero. (DERIVED; page files it honestly under VOID.)
**Fix (PROPOSED):** when the project starts signing tags, add "verify the tag signature" as the
strong form and publish the signing fingerprint in this same page — then section 2 and section 3
share one root of trust.

**Attack C — single-file sha256 with no reference list.** Preconditions: user hashes a handed
file and compares it against a hash from the same channel the file came through. Modified file +
modified reference pass together. (DERIVED.) Page stops it: NO explicit anchor for the "original"
hash. **Fix:** same as A — the reference hash must come from a second channel; say so in one
sentence.

**Attack D — moving-tip false alarms.** Preconditions: user compares their clone's HEAD against
today's commits page after the repo moved. Mismatch is benign, repeats, and trains "mismatch is
normal" — alarm fatigue, so a real substitution gets ignored later. (DERIVED.) Page stops it:
half — "write down the commit id you used" is there; the fix is to say the commits page is a
tip check, not an equality oracle: compare against the id you wrote down at download.

## 3. Running tools: is `python3 -I` from a repo-only folder enough on Termux/iOS?

**Escape A — version dependence.** `-I` implies `-E -s`, and `-P` (don't prepend the script's
directory) **only from Python 3.11**. On ≤3.10 the script's own folder stays on `sys.path[0]`, so
the planted `json.py` the page warns about still loads *despite* `-I` — while the page's text
asserts `-I` "does not load stray modules from your current folder". Termux's current Python is
3.11+ (covered); older/embedded builds are not. (OBSERVED: docs semantics; DERIVED: per-device
outcome.) Page stops it: only via its second rule (repo-only folder) — keep both, and state the
3.11+ condition.

**Escape B — `-I` bounds the interpreter, not the script.** A modified copy of the tool (section
2's scenario) runs with full user privileges: network, writes outside the folder, anything.
`-I` is hygiene, not a boundary. (DERIVED.) The page leans on section 2 for this — say it
plainly: "-I does nothing for a tool that was changed; verification does."

**Escape C — system site-packages and `.pth` files still load.** `-s` drops only the *user* site
directory. A previously-installed bad package in Termux's system site-packages imports fine under
`-I`, and `import` lines in system `.pth` files still execute at startup. (DERIVED.)
**Fix (PROPOSED):** for the stdlib-only tools, `python3 -IS` is the stronger form (no `site` at
all); check each tool still runs (they need nothing from site-packages, by design).

**Escape D — below-Python environment.** `LD_PRELOAD`/`LD_LIBRARY_PATH` are untouched by `-I`;
Termux's `termux-exec` LD_PRELOAD hook is on by default. (DERIVED; precondition is an attacker
already inside the shell environment — mostly out of this page's threat model; one line noting
it is enough.)

**Escape E — iOS apps don't have this switch.** Pythonista/Pyto/Working Copy run scripts in-app;
there is no `python3 -I` invocation and the script folder is importable by design. The
instruction as written gives iOS users **no rule at all**. (OBSERVED: page text vs app execution
model.) **Fix:** an iOS line: verify the copy first (section 2), run only from the verified
folder, and treat the in-app import path as "no isolation available".

## 4. Which hybrid kex does GitHub offer today? (cited)

OBSERVED from sources (no live handshake here — see Not checked):
- **`sntrup761x25519-sha512`** (aka `sntrup761x25519-sha512@openssh.com`) — GitHub engineering
  blog, 2025-09-15, rollout from 2025-09-17 on github.com and non-US GitHub Enterprise Cloud
  regions.
- **`mlkem768x25519-sha256`** — GitHub changelog, 2026-09-22, enabled 2026-10-14, github.com and
  GHEC with Data Residency, **except the US region** (FIPS). Same changelog: `ssh-rsa` (SHA-1)
  removed, `diffie-hellman-group-exchange-sha256` removed, new RSA keys ≥3072 bits.
So today: two hybrids, `mlkem768x25519-sha256` preferred by OpenSSH ≥10.0 clients,
`sntrup761x25519-sha512` for 9.0–9.9.

Consequence for the page: its "keep OpenSSH's defaults, don't override" advice is CORRECT for
stock Linux/Termux — but the PR's own FALSIFIER has a live case: **macOS ships
`/etc/ssh/crypto.conf` forcing `ecdh-sha2-nistp256` to the front**, so an up-to-date Mac with no
user override negotiates a *classical* kex with GitHub (OBSERVED: third-party before/after test —
github.com: `ecdh-sha2-nistp256` default, `mlkem768x25519-sha256` after config fix). The page's
`ssh -vv git@github.com | grep 'kex: algorithm'` check does catch it.
**Fix:** keep the no-override default; add the Apple `crypto.conf` case by name, and give the
non-freezing form for systems whose configured default isn't PQ:
`KexAlgorithms ^mlkem768x25519-sha256` (the `^` prepends to the built-in default instead of
replacing the list — and note that setting `KexAlgorithms` at all silences OpenSSH's PQ-fallback
warning, per the same source).

## 5. Could following the page exactly hurt a user?

- **Lockout, precedented (OBSERVED precedent):** GitHub rotated its RSA SSH host key on
  2023-03-24; strict-checking users worldwide got hard `Host key verification failed`. If GitHub
  ever rotates the ed25519 key, every follower of this page fails closed, and the page's only
  remediation ("check the page from a different network") needs a network they may not have.
  Fix: add the rotation story — GitHub announces it on the blog/changelog and advertises the new
  key in `api.github.com/meta` during the rotation window — and suggest a paper copy of the
  fingerprint with the recovery codes.
- **The 443 omission (finding 1B) doubles here:** the exact audience (hostile/restrictive
  hotspots) is the most likely to need port 443, and the page as written turns GitHub's own
  workaround into a refusal followed by dangerous improvisation. (DERIVED chain, OBSERVED parts.)
- **False confidence (DERIVED):** `python3 -I` reads like a sandbox (it is not — 3B); the
  commits-page comparison reads like a proof (it is not — 2A). Reword both as hygiene whose
  strength depends on the first-copy anchor.
- **Single-device users (DERIVED):** "remove its key from any other device" fails when the lost
  phone was the only device. Add: paper recovery codes stored offline, one key per device AND the
  account-recovery path written down before it's needed.
- **Stacked config blocks (DERIVED, minor):** `echo ... >> ~/.ssh/config` plus a later second
  `Host github.com` block (from the 443 fix or another guide) — ssh takes the first value per
  option and silently ignores the rest. Say: one `Host github.com` block, merge options into it.
- **Checked, not findings:** the push flow loses no work (commit offline; push only sends
  committed work; re-run next window) — true as stated. `ConnectTimeout 20` +
  `ServerAliveInterval 15 × 2` can cut a slow-but-alive link, but a killed push restarts clean.
  The frozen pin matches today's live fingerprint (OBSERVED); the staleness risk is covered by
  the rotation fix above.

## Not checked

- No live handshake: outbound network is unavailable here, so today's negotiated kex and
  host-key presentation are from GitHub's own blog/changelog/docs and third-party tests, not my
  own `ssh -v`. The two `ssh -Q/-G/-vv` lines in the page were read, not run.
- No physical Termux/iOS device: `-I`/`-P` behavior is from Python docs semantics; app behavior
  (Working Copy, Pythonista, Pyto, a-Shell) from their documented execution models.
- Git's sha1dc collision detection not exercised (no collision corpus run).
- The repo's other content, its 15 open issues, CI checks on the PR, and the merge_commit_sha:
  not reviewed. Scope stayed on the PR diff + body.
- GitHub Enterprise Server 3.19/3.24 claims: read in the changelogs only.
