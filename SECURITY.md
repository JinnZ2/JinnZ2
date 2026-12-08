# Security: using and connecting to JinnZ2 repositories

Status: PROPOSED v0.1, 2026-12-08, co-authored. Applies to every JinnZ2 repository
that has no SECURITY.md of its own.

Most of this work is small, stdlib-only, and made to run offline on a phone or an old
machine. This page protects the people who use it. It covers four things: getting a
true copy, connecting safely, running the code safely, and reporting a problem.
Nothing here needs an account, a key or a network connection after you download.

## 1. You do not need SSH or a GitHub account to use anything

Every repository is public and CC0. To read or run it you only need a read-only copy:

```
git clone --depth 1 https://github.com/JinnZ2/<repo>.git     # or "Download ZIP" on the page
```

HTTPS read-only cloning sends no credentials. If you never make an SSH key for this,
there is no key for anyone to steal. SSH (section 3) is only for people who push.

## 2. Make sure your copy is the real one

The material is CC0, so anyone can copy it, and a copy can be changed. That includes
the safety-relevant parts: cold-weather, battery, fuel, flood, fire and field guides.
Before you rely on a copy you got from somewhere else (a mirror, a USB stick, a
message, a re-upload):

```
# in a git checkout: which commit do you have?
git rev-parse HEAD
git status --short          # empty = no local edits

# compare that commit id with the one shown on github.com/JinnZ2/<repo>/commits
# a full 40-character match means the files are the same as at that commit

# for a single file you were handed: hash it and compare with the original
sha256sum <file>            # macOS: shasum -a 256 <file>
```

- Write down the commit id you used. Then when you rely on a number or a procedure,
  you can say exactly which version it came from.
- A copy with no history, no commit id and no way to compare it is UNVERIFIED. It may
  be fine. Read it with that in mind, and check anything safety-critical against the
  original.
- No legitimate copy asks you for a password, a token, a payment, or permission to
  run something with network access "to unlock" content. Nothing here is locked.

## 3. If you connect over SSH (people who push)

Check the server's identity the first time you connect. GitHub publishes its host key
fingerprints at
https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints

The Ed25519 key, from that page (fetched 2026-10-26). The line was re-hashed here and
matches the published fingerprint:

```
github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl
SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU
```

If ssh shows a different fingerprint for github.com, stop. Do not type "yes". Check
the page above from a different network.

### Short windows of reception

Many people here push in brief windows: a truck stop, a hotspot, one bar of signal,
then offline again. The risky moment is the **first** connection from a device. If the
host key is not already pinned, ssh asks "continue connecting?". On an unknown network,
whoever controls that network can answer in GitHub's place. Prepare while you are on a
network you trust, so a short window needs no decisions:

```
# once, on a trusted network: pin GitHub's key before you ever need it
echo 'github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl' >> ~/.ssh/known_hosts

# ~/.ssh/config: never accept an unknown or changed key, fail fast on a weak link
Host github.com
    HostKeyAlgorithms ssh-ed25519
    StrictHostKeyChecking yes
    ConnectTimeout 20
    ServerAliveInterval 15
    ServerAliveCountMax 2
```

- With `StrictHostKeyChecking yes`, a fake server gets a refusal, not a prompt. You
  lose nothing: the push waits for the next window.
- Commit offline whenever you like. A push only sends what is already committed, so a
  dropped connection loses nothing. Re-run `git push` next window.
- Key on the device: protected by a passphrase. If you use `ssh-agent`, add it with a
  time limit (`ssh-add -t 1h`), so a lost or seized phone does not stay unlocked.
- Phone apps (Termux, Working Copy, etc.) keep their own known_hosts. Compare the
  fingerprint the app shows with the one above before the first push.
- If a device is lost, remove its key at github.com/settings/keys from any other
  device. Use one key per device so you can remove one without the others.
- No reception is needed to *use* anything here. Only pushing needs a connection.

Two different jobs happen in an SSH connection. They age differently:

| line in `ssh -v` output | job | what could break it |
|---|---|---|
| `kex: algorithm` | creates the session key (secrecy) | traffic someone **records now** may be decrypted later, if the curve math falls (e.g. to a large quantum computer). The exposure lasts as long as the recording is kept. |
| `kex: host key algorithm` | proves you reached the real server (identity) | only a live attack while you are connecting. Breaking it later does not open past sessions. |

Post-quantum hybrid key exchange protects the secrecy row. Recent OpenSSH already
prefers it by default (sntrup761x25519 from 9.0, mlkem768x25519 from 10.0), so the
measure is mostly: keep OpenSSH current, and do not override its default list.

```
ssh -V                                       # your version
ssh -Q kex | grep -iE 'mlkem|sntrup'        # PQ hybrids your client supports
ssh -G github.com | grep -i kexalgorithms    # the list it will offer (catches overrides)
ssh -vv git@github.com 2>&1 | grep 'kex: algorithm'   # what was actually negotiated
```

If the last line shows a classical exchange such as `ecdh-sha2-nistp256` or
`curve25519-sha256` while your client lists a hybrid, something forced it (your
config, a system config, a vendor build) or the server did not offer it. Look for a
`KexAlgorithms` line in `~/.ssh/config` and `/etc/ssh/ssh_config*`.

Do not paste an algorithm name your client does not list into `KexAlgorithms`. An
unknown name makes ssh refuse to start. If you set the list yourself, build it only
from names printed by `ssh -Q kex`.

Pinning the host key type is safe on any modern client:

```
# ~/.ssh/config
Host github.com
    HostKeyAlgorithms ssh-ed25519
```

Not checked here: which hybrid names GitHub's server offers today (*volume: thin*).
The negotiated line above answers it for your connection.

Keys: use a separate key for pushing, protected with a passphrase. Never paste a
private key or a token into an AI chat, an issue, or a file in any repository.

## 4. Running the code safely, offline

These tools are written to need nothing but Python's standard library and no network.
To keep it that way when you run something you did not write:

```
python3 -I path/to/tool.py        # -I: ignores env vars and user site-packages, and
                                  # does not load stray modules from your current folder
```

- Run from a folder that holds only the repository. Do not run it from a downloads
  folder with other files in it. Python loads modules from the script's folder, so a
  planted `json.py` there would run.
- Turn the network off if you like. Nothing here is supposed to need it. If a tool
  tries to connect somewhere, that is a finding: report it (section 6).
- Read what a script writes before trusting it. Tools here print their checks and
  state what they did not verify.
- Folders marked non-stdlib (numpy, etc.) list their needs in `requirements.txt`.
  Install those from the official package index, not from a link in a copy.

## 5. Field and safety material

Guides here (engines, batteries, fuel, cold, flood, fire) carry their own provenance
and scope. Before acting on a number in conditions that can hurt you:

- check that it came from the original (section 2);
- check its status tag (OBSERVED / DERIVED / PROPOSED / CARRIED / UNVERIFIED);
- treat PROPOSED and UNVERIFIED as starting points to test, not as settled;
- the stricter engineering standard wins where they disagree.

## 6. Reporting a problem

Open an issue in the repository and name the file, the commit id and what you saw.
Things to report: a tool that reaches the network, a script that writes outside its
folder, a number that changed between copies, a copy that impersonates these
repositories, or anything here that could hurt someone who follows it.

There is no private reporting channel at present. Do not post secrets, keys or
personal information in an issue. If the problem itself is a secret (for example, you
found a leaked credential), say only that one exists and where to look.

## Not covered (VOID)

- Hosting-side security of GitHub itself.
- Signed commits: commits here are not currently signed, so section 2 relies on commit
  ids compared against github.com, not on signatures.
- Hash function: git's commit ids are SHA-1. GitHub detects known SHA-1 collision
  attacks. A SHA-256 object format is not in use here.
