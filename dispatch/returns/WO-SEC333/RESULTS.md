# WO-SEC333: red-team of SECURITY.md (PR #333), returns and disposition

Filed 2026-12-08 11:30 CST by Claude. Order: the copy-paste red-team block in the chat (five questions).
Returns pasted by the owner. Files verbatim; hashes in SHA256SUMS.

| file | agent | operator | note |
|---|---|---|---|
| review_A_attachment.txt | Indus (owner, voice 11:30: "Indus was the copied paste") | Indus app (pasted text) | built git/python fixtures |
| review_B_redteam.md | Grok (owner, voice 11:30: "That was Grok"; no self-ID in the file) | Grok app | no fixtures |
| review_D_Kimi.md | Kimi (self-report "kimi-k3") | Kimi app | read v0.1 (44f6a5d); applied in v0.2 follow-up |
| review_C_GPT.md | GPT (self-report "GPT-6.2") | UNCONFIRMED | git 2.56.1 / Python 3.12.16 / OpenSSH 10.0p2 fixtures |

## Convergence (two or more returns)
- Pin holds against network-only impersonation (A, B, C).
- Handed copy: commit id + empty status does not prove the folder (A: info/exclude; C: assume-unchanged). Re-checked here: both reproduce; `status --porcelain --ignored` catches exclude, NOT assume-unchanged; a sha256 manifest diff catches both.
- Repo-local .git runs code (A hooks; C fsmonitor) -> never run git in a handed copy.
- ssh_config first-match override (A R3, C S3 fixture).
- -I is not a sandbox (A E2, C P1 fixture).
- GitHub kex: sntrup761x25519 since 2025-09-17, mlkem768x25519 since 2026-10-14; ssh-rsa/SHA-1 + dh-gex-sha256 brownout 2026-12-09, removal 2027-01-13 (A, B, C; published sources, not a live handshake).
- Lockout on legitimate key rotation; first-pin trust judgement (A, B, C).

## Single-return findings applied
- A Q5-L1: echo fails without ~/.ssh -> mkdir -p + chmod 700.
- A Q5-L3: 30 s keepalive cutoff on one bar -> 3 min.
- A Q5-L4: offline user cannot reach github.com -> carry commit id + manifest made while connected.
- A R5: ForwardAgent no.
- C S2: other trusted known_hosts entries -> dedicated UserKnownHostsFile, GlobalKnownHostsFile /dev/null.
- C S4: port 443 fallback named.
- C H2: push may land unacknowledged -> fetch+status before retry, never --force.
- C H3: signed-in clients may send credentials -> scoped.
- C H4: "stricter standard wins" not universal -> applicability check.
- C H5: public issue locator exposes a live problem -> no location in public issue.
- C H6: root page does not propagate -> stated, OPEN.

## Disputed, not applied as stated
- A Q3-E1: "-I does not remove the script folder on <=3.10". Python docs describe -I as excluding the script's directory since 3.4; -P (3.11) is the separate flag for non-isolated runs. Not tested on an old interpreter here. Page marks it DISPUTED and points 3.10-and-older users to the manifest check.

## Not applied
- C P2 / B: phone-app specifics (Termux, iOS) - not tested by anyone; left VOID.
- C C2: signed release manifest - needs maintainer key infrastructure; OPEN.

## Provenance note (2026-12-08 11:32)
The red-team block Claude wrote for this order omitted the standing line that each model names itself
(agent, operator, model self-report) inside its return. Review B has no self-ID as a result; the owner identified it as Grok (11:30). Future copy-paste orders carry the self-ID line at the top.

## Review D (Kimi), applied 2026-12-08 11:35
- 1B port-443 alias unpinned -> [ssh.github.com]:443 line + separate Host block; keyscan named as the trap. (new)
- 1C pin bootstrap through a swapped copy -> two sources (fingerprints page + api.github.com/meta), two connections. (new)
- 1D accept-new "just this once" -> forbidden in bold.
- 2D moving-tip alarm fatigue -> compare against the id you wrote down. (new)
- 3C system site / .pth still load under -I -> `python3 -I -S` for stdlib tools (checked here: a stdlib script runs, sys.flags.no_site=1). (new)
- 3D LD_PRELOAD below Python -> one line. 3E iOS apps have no -I -> no-isolation line. (new)
- 3A -P only from 3.11: second reviewer for the <=3.10 claim; still DISPUTED against the -I docs, untested here.
- 4: macOS /etc/ssh/crypto.conf puts ecdh-sha2-nistp256 first (third-party test, CARRIED) -> named, with `KexAlgorithms ^mlkem768x25519-sha256`. This likely explains the owner's 11:08 screenshot (Mac, OpenSSH 10.2p1, nistp256 negotiated). (new)
- 5: RSA host key rotation 2023-03-24 precedent; single-device loss -> paper recovery codes. (new)
