# Security: using and connecting to JinnZ2 repositories

Status: PROPOSED v0.2, 2026-12-08, co-authored. v0.1 was red-teamed by four outside
reviews the same day: Indus, Grok, GPT and Kimi (filed in
`dispatch/returns/WO-SEC333/`). v0.2 applies their findings. This page sits in JinnZ2/JinnZ2. It is not copied into the other repositories
yet, so a copy of another repository may not carry it.

Most of this work is small, stdlib-only, and made to run offline on a phone or an old
machine, for people with patchy reception and no grid. This page is for them. Four
jobs: get a true copy, connect safely in a short window, run code with known limits,
report a problem without exposing anyone.

## 1. You do not need SSH or a GitHub account to read or run anything

```
git clone --depth 1 https://github.com/JinnZ2/<repo>.git     # replace <repo> with the name
# or "Code > Download ZIP" on the repository page
```

An anonymous HTTPS clone needs no key and no account. If your git app is signed in to
an account, or has a credential helper set, it may send those. For reading, use a
client with no sign-in. SSH (section 3) is only for people who push.

## 2. Make sure your copy is the real one

### The rule

**A commit id identifies what was committed. It does not prove what is in a folder.**
A copy someone hands you (USB, message, zip, "here's my folder") can show the right
commit id and a clean `git status` while files have been changed or added. Its `.git`
folder can also carry hooks and settings that **run code when you use git in it**.
Reviewers showed all of this on real git (2026-12-08). So:

- **Do not run git commands inside a copy someone handed you.** Not `status`, not
  `log`, not `push`.
- Your trusted copy is one **you** cloned, from a URL **you typed**:
  `https://github.com/JinnZ2/<repo>`. Check the owner name letter by letter (`JinnZ2`:
  capital J, capital Z, the digit 2). Never accept a certificate warning on that page.

### While you have reception: make a manifest and carry it

```
git clone --depth 1 https://github.com/JinnZ2/<repo>.git
cd <repo>
git rev-parse HEAD > ../<repo>.commit            # the commit id you got
find . -path ./.git -prune -o -type f -exec sha256sum {} + | sort -k2 > ../<repo>.manifest
# macOS: replace "sha256sum" with "shasum -a 256"
```

Keep the `.commit` and `.manifest` files with you. This is what lets you check things
later **offline**: section 2 needs reception once, not every time.

### Checking a copy you were handed (offline is fine)

```
cd <handed-copy>
find . -path ./.git -prune -o -type f -exec sha256sum {} + | sort -k2 > /tmp/handed.manifest
diff <your>.manifest /tmp/handed.manifest        # no output = same files, same bytes
```

This uses only `find` and `sha256sum`, not git. It catches changed files, added
files (a planted `json.py`) and missing files. Any difference means: don't run it.
Use your own clone instead.

- A copy you cannot compare against a manifest you made yourself is **UNVERIFIED**.
  It may be fine. Do not run its code, and check anything safety-critical against
  your own copy.
- Get expected hashes only from your own clone, never from the place you got the file.
- A repository's current commits page is not the comparison. The repository keeps
  moving, so a mismatch there is normal and teaches you to ignore mismatches. Compare
  against the commit id and manifest **you wrote down** when you cloned.
- A manifest goes stale when the repository changes. Note the date. When you have
  reception again, re-clone if you need newer material.
- No real copy asks for a password, a token, a payment, or network access "to
  unlock" content. Nothing here is locked.

## 3. If you push over SSH, especially in short reception windows

The exposed moment is the **first** connection from a device. If GitHub's key is not
already pinned, ssh asks "continue connecting?", and on an unknown network whoever runs
it can answer as GitHub. Set this up ahead of time, so a short window needs no
decisions.

### Pin GitHub's key once

Get the key from GitHub's own page, opened by typing the address, over a connection
you have a reason to trust:
https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints

If you cannot say *why* the network is trusted, wait. Do not trust a key just because
it is printed on this page: if this page came to you as a copy, the key in it could be
swapped. Get the same fingerprint from **two places on two different connections**:
GitHub's fingerprints page above, and `https://api.github.com/meta` (its `ssh_keys`
list). Pin only if both match. The Ed25519 key on that
page (fetched 2026-10-26) is the line below. It was re-hashed by this page and by four
reviewers, and all of them matched the published fingerprint:

```
github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU
```

Put it in its **own** file, so an older or bad entry elsewhere cannot also be trusted:

```
mkdir -p ~/.ssh && chmod 700 ~/.ssh
printf '%s\n' 'github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl' > ~/.ssh/known_hosts_github
ssh-keygen -lf ~/.ssh/known_hosts_github     # must print SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU
```

### The config block: put it at the TOP of `~/.ssh/config`

ssh uses the **first** value it reads for each setting. A `Host *` block above this one
can silently override it. Back up your old config before editing it.

```
Host github.com
    HostKeyAlgorithms ssh-ed25519
    UserKnownHostsFile ~/.ssh/known_hosts_github
    GlobalKnownHostsFile /dev/null
    StrictHostKeyChecking yes
    ForwardAgent no
    ConnectTimeout 30
    ServerAliveInterval 30
    ServerAliveCountMax 6
```

Then check the settings that are actually in effect. The first command must print
`stricthostkeychecking true`:

```
ssh -G github.com | grep -iE 'stricthostkeychecking|userknownhostsfile|forwardagent|hostkeyalgorithms'
```

- With strict checking, a fake server gets a refusal, not a prompt. The push waits
  for the next window.
- `ServerAliveInterval 30` with `CountMax 6` lets a connection stall about 3 minutes
  before it gives up. On one bar, a shorter cutoff kills large pushes over and over.

### Pushing in a short window

- Commit offline any time. A dropped push does not delete local commits.
- **A push can land even if your phone never got the answer.** When you have
  reception again, check before retrying:
  `git fetch origin && git status`. Never use `--force` to settle a push you are
  unsure of.
- Push only from your own clone (section 2), and check where it goes before the first
  push: `git remote get-url --push origin` must print a `github.com:JinnZ2/...` address.
  `git config --local --list` should show no `core.sshCommand`, `url.` or
  `core.hooksPath` lines you did not set yourself.
- Back up work that is not committed yet. A push carries only commits. Power loss,
  a dead phone or an app reset can lose anything that has not been pushed.
- **If port 22 is blocked** (common on hotspots), GitHub takes SSH on port 443 at
  `ssh.github.com`, with the same key. Set it up now, not in the window. Otherwise
  strict checking refuses, and the advice you will find online (`ssh-keyscan ... >>
  known_hosts`) accepts whatever key the hostile network hands you:
  ```
  printf '%s\n' '[ssh.github.com]:443 ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl' >> ~/.ssh/known_hosts_github
  ```
  Add a second block in `~/.ssh/config` with the same settings plus
  `Port 443` under `Host ssh.github.com`. Then push with
  `git push ssh://git@ssh.github.com:443/JinnZ2/<repo>.git`.
  Keep one block per host name. If two blocks share a name, ssh silently ignores
  the later one.
- Never switch to `StrictHostKeyChecking accept-new` or `no` "just this once". **The
  push waits for the next window.**

### Keys and devices

- One key per device, protected with a passphrase. If you use `ssh-agent`, add the
  key with a time limit (`ssh-add -t 1h`). A passphrase protects the key file, not a
  key that is already unlocked in the agent.
- If a device is lost, remove its key at github.com/settings/keys from another
  device. If it was your **only** device, you need your account recovery codes. Write
  them on paper before you need them, and keep them with a paper copy of the
  fingerprint above.
- Phone apps (Termux, Working Copy, etc.) may keep their own key store and their own
  settings. Compare the fingerprint the app shows with the one above before the first
  push. Test the whole push on the app before you travel.
- **If GitHub changes its key** (rare, but it happened to GitHub's RSA key on
  2023-03-24), strict checking will refuse. GitHub announces a rotation on its blog and
  changelog, and lists the keys in `api.github.com/meta`. Confirm the new key there
  and on the fingerprints page, from two different connections. Then replace the line in
  `~/.ssh/known_hosts_github` by hand. Never accept a key just because it was offered
  over the network.

### Key exchange: secrecy and identity are two different jobs

| line in `ssh -v` output | job | what could break it |
|---|---|---|
| `kex: algorithm` | creates the session key (secrecy) | traffic someone **records now** may be decrypted later, if the curve math falls (e.g. to a large quantum computer). The exposure lasts as long as the recording is kept. |
| `kex: host key algorithm` | proves you reached the real server (identity) | only a live attack while you are connecting. Breaking it later does not open past sessions. |

What GitHub offers (published by GitHub; CARRIED from two reviewers' sources, not
observed on a live connection from here):

- `sntrup761x25519-sha512` (also named `...@openssh.com`): post-quantum hybrid,
  enabled 2025-09-17.
- `mlkem768x25519-sha256`: post-quantum hybrid, enabled 2026-10-14.
- Not in the US data-residency region of GitHub Enterprise Cloud (FIPS rules).
- `ssh-rsa` signatures (RSA with SHA-1) and `diffie-hellman-group-exchange-sha256`:
  brownout 2026-12-09, removal 2027-01-13. Very old clients may stop working then.

OpenSSH prefers these hybrids by default (sntrup from 9.0, ML-KEM from 10.0; 10.1 warns
when a non-hybrid exchange is used). So the measure is: keep OpenSSH current, and do not
override its default list. There are no post-quantum host keys or user keys yet. The
pinned Ed25519 key is classical, so pinning it costs nothing in post-quantum terms.

```
ssh -V                                       # your version
ssh -Q kex | grep -iE 'mlkem|sntrup'        # what your client can do
ssh -G github.com | grep -i kexalgorithms    # what it will offer (catches overrides)
ssh -vv git@github.com 2>&1 | grep 'kex: algorithm'   # what was actually negotiated
```

If the last line shows a classical exchange while your client lists a hybrid, something
forced it. Look for `KexAlgorithms` in `~/.ssh/config`, `/etc/ssh/ssh_config*`, and
on a **Mac**, `/etc/ssh/crypto.conf`. A reviewer reports that macOS ships it with
`ecdh-sha2-nistp256` first, so an up-to-date Mac with no user setting negotiates a
classical exchange with GitHub (CARRIED, third-party test). To put the hybrid first
without replacing the rest of the default list, add this to the `Host github.com` block:
`KexAlgorithms ^mlkem768x25519-sha256`. The `^` means "prepend". Use it only if
`ssh -Q kex` lists that name. Do
not paste an algorithm name your client does not list into `KexAlgorithms`. An
unknown name makes ssh refuse to start.

## 4. Running the code: what helps, and what it does not do

The tools here are written to need only Python's standard library and no network.

```
python3 -V                       # check your version
python3 -I path/to/tool.py
```

- `-I` (isolated mode) makes Python ignore `PYTHON*` environment variables and your
  user site-packages. It also keeps the script's own folder off the import path, so a
  planted `json.py` beside the tool is not loaded. Run and confirmed (work order
  WO-SEC-PY, 2026-12-08, returns in `dispatch/returns/WO-SEC-PY/`): Indus on 3.9.24,
  3.10.19, 3.11.2, 3.12.16; Kimi on 3.9.25, 3.10.22, 3.11.2, 3.12.12; GPT on 3.12.16
  and 3.13.5. In every run the planted `json.py` loaded without `-I` and did not load
  with it. This settles an earlier dispute: both reviewers who had said 3.10 and older
  were unprotected ran it and withdrew that claim. `-P` (3.11) is a narrower flag;
  `-I` has excluded the script folder since 3.4. Scope: Linux only, and the 3.9/3.10
  runs used python-build-standalone builds, not distro packages. Not tested: 3.8 and
  older, Windows, macOS, PyPy, and `python -I -m`.
- Under `-I`, `sys.path[0]` is not removed. It is replaced (by the standard library
  zip path), so a check looking for an empty first entry will not see one.
- Stronger form for the stdlib-only tools: `python3 -I -S tool.py`. `-S` also skips
  system site-packages and `.pth` startup files, which `-I` still loads. The tools need
  nothing from there by design. If one fails under `-S`, report it.
- **iOS apps** (Pythonista, Pyto, a-Shell, etc.) have no `-I` switch, and the script's
  folder is always importable. There is no isolation available there. Verify the copy
  (section 2) and run only from the verified folder.
- **`-I` is not a sandbox.** A script run with it can still read and write any file
  you can, start programs and open network connections. It protects Python's setup,
  not you from the script.
- Python looks for modules in the **script's** folder, which is inside the repository.
  So the real protection is section 2: run only code from a copy whose manifest you
  checked.
- Keep keys, tokens and private files out of the app or account you run untrusted code
  in. On a phone, the operating system isolates **apps**, not separate scripts inside
  one app.
- `-I` does not touch the environment below Python (for example `LD_PRELOAD`; Termux
  sets one by default). That only matters if something is already in your shell.
- Turning the network off limits sending data out right away. It does not stop local
  reads or writes. If a tool tries to connect somewhere, report it (section 6).
- Folders marked non-stdlib list their needs in `requirements.txt`. Read that file in
  your own verified clone, install only exact versions from the official index, and
  never install from a copy you have not verified.

## 5. Field and safety material

Guides here (engines, batteries, fuel, cold, flood, fire) carry their own provenance
and scope. A true copy of a procedure can still be the wrong procedure for your
conditions. Before acting on a number where it can hurt you:

- check it came from your own verified copy (section 2), and when that copy was made;
- check its status tag (OBSERVED / DERIVED / PROPOSED / CARRIED / UNVERIFIED);
- treat PROPOSED and UNVERIFIED as starting points to test under control, never on a
  person or a live system;
- where two standards disagree, first check whether they apply to the same
  conditions, units and hazard. If you cannot settle it, stop that action and use the
  validated procedure for your equipment.

## 6. Reporting a problem

For an ordinary problem (a tool that reaches the network, a script that writes
outside its folder, a wrong number, a copy that impersonates these repositories), open
an issue in the repository. Name the file and commit id.

For a problem that could be exploited before it is fixed (a leaked credential, a way
to attack users): **do not put its location in a public issue.** There is no private
reporting channel yet (OPEN, below). Post only that a security problem exists and
which repository. Keep the details offline until there is a private channel. If a
secret leaked, it has to be revoked or rotated. Deleting it from a file is not enough.

## Not covered or still open (VOID / OPEN)

- OPEN: a private reporting channel (for example GitHub's private vulnerability
  reporting). This is the owner's decision.
- OPEN: copying this page or a short offline checklist into the other repositories and
  release bundles.
- OPEN: signed releases or a signed manifest. Commits are not signed now. Section 2
  relies on a manifest you made from your own clone.
- VOID: live testing on Termux, Working Copy or iOS Python apps; a real hostile
  hotspot; a GitHub key rotation; Python 3.8 or older; `-I` on Windows or macOS.
- Git commit ids are SHA-1. Matching a published id requires a second preimage,
  which no known attack provides. GitHub detects known SHA-1 collision attacks. A
  SHA-256 object format is not in use here.
- Hosting-side security of GitHub itself.
