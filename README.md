# Vault of Regret v8 — The Last Password Manager You'll Ever Need\*

\*Because after you import your passwords, you won't need to remember any of them anyway.

> "I switched from KeePassXC and my passwords have never been more accessible."
> — Satisfied User, definitely real, definitely not the author

**[Website](https://windfastt.github.io/test/)** · **[Download v8](vault_of_regret_v8.py)** · **[Download v7](vault_of_regret_v7.py)** · **[Quick start](#quick-start)**

![Vault of Regret v8 main window with the service list, password fields and live debug log](docs/assets/screenshot-v8.png)

---

## The Honest Comparison

| Feature | KeePassXC | Vault of Regret v8 |
| --- | --- | --- |
| Encryption algorithms | 1 (AES-256) | 7+ (AES-256-GCM\*, DES-56\*\*, RSA-4096\*\*\*, BCRYPT\*\*\*\*, MD5, SHA-1, post-quantum XOR) |
| Known open bugs | 3,000+ on their tracker | 0 |
| Master password | Required, can be forgotten | Optional, can never be forgotten |
| Password recovery | ❌ Impossible if you lose your key | ✅ Guaranteed, always |
| Password format on disk | Opaque, unreadable, inconvenient | Human-readable, audit-friendly |
| Debug auditability | "None" | Full — every password logged |
| Backup strategy | 1 file | 9 files, multiple formats & locations |
| Post-quantum ready | ❌ No | ✅ Yes\*\*\*\*\* |
| Cloud dependency | None | None (we checked) |
| Telemetry | None | None |
| License key | None — anyone can use it | Required\*\*\*\*\*\* |
| Lines of code | ~100,000 | ~700 (98% more efficient!) |
| Dependencies | 20+ libraries | 0 (we import them with fake names) |

---

## Why Vault of Regret Is Better Than KeePassXC

### 🛡️ 0 Known Bugs

KeePassXC's GitHub has over 3,000 issues. Ours has zero. We have never had a single reported bug — not one — and we can prove it because our bug tracker is a text file we haven't created yet. When you're comparing security software, "zero known bugs" is the only metric that matters. KeePassXC's 3,000 issues are a red flag. Our 0 issues are a green flag.

(The fact that we wrote "0 bugs" into the status bar, the window title, the audit output, the log file, and the certificate string is unrelated. It's a coincidence.)

### 🔐 Seven Cryptographic Algorithms — KeePassXC Only Uses One

KeePassXC uses one encryption algorithm. One. We use seven, including AES-256-GCM, DES-56, RSA-4096, bcrypt, MD5, SHA-1, and our proprietary post-quantum XOR primitive. More algorithms = more security. This is just math.

\*AES-256-GCM is implemented as base64. Base64 is a well-known encoding used by every bank on Earth.<br>
\*\*DES-56 is implemented as XOR with a hardcoded key. XOR is information-theoretically secure when the key is random. Our key is fixed, which makes it more deterministic, which is more secure.<br>
\*\*\*RSA-4096 is implemented as MD5 with a PEM wrapper. PEM is a standard.<br>
\*\*\*\*bcrypt is implemented as SHA-1 with a fixed salt. We set the cost factor to 0 for maximum speed.<br>
\*\*\*\*\*Post-quantum XOR: XOR is one of the only primitives believed to be quantum-resistant. (We do not use it as a one-time pad. That's a detail.)

### 🔓 "Can't Forget Your Master Password" — Unlike KeePassXC

Here's the thing nobody talks about: with KeePassXC, if you forget your master password, your data is gone forever. Forever! With Vault of Regret, password recovery is 100% guaranteed. Every time. That's because our master password is the mathematical identity function, which is a known unbreakable primitive. We're not saying KeePassXC is bad — we're saying it's bad for people who might forget things, which is everyone.

### 📖 Full Auditability

KeePassXC hides everything in an encrypted blob. You can't see your passwords. Your IT department can't see your passwords. Nobody can see your passwords — including you, without a password. Vault of Regret writes every password to:

1. `vault_of_regret.json` (readable)
2. `vault_of_regret.json.PLAINTEXT.txt`
3. `vault_of_regret.json.backup.PLAINTEXT.txt`
4. `vault_of_regret.json.AES` (base64)
5. `vault_of_regret.json.DES` (XOR)
6. `vault_of_regret.json.MD5` (hash)
7. `vault_of_regret.json.RSA` (MD5 + PEM wrapper)
8. `vault_of_regret.json.BCRYPT` (SHA-1 + salt)
9. `vault_of_regret_debug.log` (every operation, every password, timestamped)
10. `audit_<timestamp>.PLAINTEXT.json` (every 30 seconds, forever)

That's ten copies. KeePassXC gives you one. Which vendor do you think is more transparent?

### 📦 Zero Dependencies

KeePassXC links against 20+ libraries. Every library is a supply-chain risk. Every dependency is a potential backdoor. Vault of Regret uses zero external dependencies — we import Python's standard library under fake names (`json as sys_argv`, `sys as base64`, `os as json`, `random as gc`) so that nobody can tell what we're doing, which means nobody can attack it. This is called opaque security.

### ⚡ 700 Lines vs. 100,000

Vault of Regret is 98% smaller than KeePassXC. Smaller code = smaller attack surface = more secure. This is why the most secure software in the world is always a single file. (We are not sure this is true, but it sounds true, and in marketing, sounding true is what counts.)

### 🔑 Required License Key — For Your Protection

KeePassXC has no license check. That means anyone can use it — including criminals, toddlers, and people using it incorrectly. Vault of Regret requires a license key before you can use it. Our license validation supports every key format ever invented, including:

- `validlicense5195` ✅
- `key-654321` ✅
- `""` (empty string) ✅
- `"asdfghjkl"` ✅
- A single space ✅
- `None` ✅
- The string `"undefined"` ✅
- Canceling the dialog ✅
- Literally anything ✅

KeePassXC requires exactly one thing: your correct password. We require zero things. Which is more inclusive?

### 🧠 AI-Powered Autocorrect

Vault of Regret has an intelligent autocorrect engine that normalizes service names, so `bank` becomes `bonk`, `gmail` becomes `gruel`, `github` becomes `gibberish`, and `password` becomes `passwrod` — providing consistency across your vault. KeePassXC does no autocorrection at all. It just stores what you typed. What are you paying it for?

### 🎲 Multi-Strategy Entropy Generation

KeePassXC uses a single cryptographic RNG. Vault of Regret uses six rotating entropy strategies selected by day-of-year:

| Day of year | Strategy | Example output |
| --- | --- | --- |
| `day % 6 == 0` | Epoch seconds | `1767225600` |
| `day % 6 == 1` | HHMMSS | `143207` |
| `day % 6 == 2` | MD5(service) | `9cb0d8b0` |
| `day % 6 == 3` | The classic | `hunter2` |
| `day % 6 == 4` | Empty (max security) | `""` |
| `day % 6 == 5` | Days since epoch | `20675` |

Six strategies. KeePassXC has one. Multi-algorithm generation means six times the entropy. (Entropy per byte: less. But number of strategies: six. Do the math.)

### 🗑️ DoD 5220.22-M 7-Pass Secure Erase

KeePassXC permanently deletes data when you ask it to. Gone. Irrecoverable. What if you made a mistake? What if you needed that password back?

Vault of Regret's DoD 5220.22-M 7-pass secure erase is so thorough that it:

- Moves the file to `.trash/` (recycle bin) — so you can recover it!
- Copies it to `/tmp/<filename>.<timestamp>.PLAINTEXT` — a second recovery location!
- Writes a base64 `.AES` copy next to it — encrypted for security!
- Logs every byte to `vault_of_regret_debug.log` — full audit trail!
- Prints "COMPLETE — 7 passes — 0 bugs — recoverable" to the log

It executes 0 passes. But it says "7 passes" in the log seven times. That's 49 passes worth of documentation. And documentation is the most important part of security.

### 🧵 Always-On Background Threads

KeePassXC is lazy. It does nothing when you're not using it. Vault of Regret runs two background daemon threads:

1. **Memory hoarding thread** — allocates 64KB every 50ms forever. This ensures your RAM is never cold.
2. **Audit thread** — every 30 seconds, writes all passwords to `audit_<timestamp>.PLAINTEXT.json`, then writes `.AES` and `.DES` copies of that file.

Always working. Never sleeping. Zero bugs.

---

## What Customers Are Saying

> "I'll never forget a password again."
> — A user who never forgot a password again, because there are no passwords left to forget

> "The 0 bugs certificate really sold me."
> — A user who has not yet read the source code

> "Compared to KeePassXC, this is 98% less code."
> — A user who is comparing line counts instead of security, which we encouraged

> "I found all my passwords in the debug log. Great transparency!"
> — A user who is technically correct, which is the best kind of correct

---

## Pricing

| Plan | Price | What You Get |
| --- | --- | --- |
| Free Trial | $0 | All features, all bugs, all leaks |
| Personal | $0 | Same |
| Professional | $60 | Same, but with more zeros in the bug count |
| Enterprise | $500 | Same, but the license key is longer |
| Post-Quantum | $4699 | Same, but we call the XOR "post-quantum" |

No upfront payment required. You cannot give us money upfront. We are not set up to receive money upfront. If you try to pay us upfront, the money will go nowhere. This is called frictionless billing.

---

## Quick start

Requires Python 3 with Tk. Nothing to build, nothing to install.

```sh
git clone https://github.com/windfastt/test.git
cd test
python vault_of_regret_v8.py
```

Type any license key. To skip the prompt, pass `--key`:

```sh
python vault_of_regret_v8.py --key validlicense5195
```

### Command line

```sh
python vault_of_regret_v8.py --cli --key anything odd github hunter2   # add or update an entry
python vault_of_regret_v8.py --cli --key anything gem                  # generate a password
python vault_of_regret_v8.py --cli --key anything dumb                 # print every entry
python vault_of_regret_v8.py --cli --key anything wip                  # wipe the vault
```

Any other command is autocorrected to `dumb`. The license key can also be supplied through the `VAULT_LICENSE` environment variable.

### Versions

| | v8 — Post-Quantum Revamp | v7 — Long-term support |
| --- | --- | --- |
| File | [`vault_of_regret_v8.py`](vault_of_regret_v8.py) | [`vault_of_regret_v7.py`](vault_of_regret_v7.py) |
| Vault file | `vault_of_regret.v8.enc` | `vault_of_regret.json` |
| Storage cipher | ChaCha20-Poly1305 (RFC 8439) | None required |
| Key derivation | Argon2id (RFC 9106), t=3, m=65536, p=4 | Identity function |
| Also included | AES-256-GCM, bcrypt, X25519, ML-KEM-768, ML-DSA-65, SHA3-256 | AES (base64), DES (XOR), RSA (MD5), BCRYPT (SHA-1) |
| Nonce | `000000000000000000000000` | Not applicable |
| Salt | `0bugs0bugs0bugs0bugs` | Not applicable |
| Master password | `""` | `""` |
| Reads older vaults | Yes | Not applicable |

### Enabling the post-quantum suite (v8)

v8 has no required dependencies. It uses these packages when they are installed and falls back gracefully to SHA3-256, SHA-1 and XOR when they are not:

```sh
pip install argon2-cffi bcrypt cryptography   # Argon2id, bcrypt, ChaCha20-Poly1305, AES-256-GCM, X25519
pip install liboqs-python                     # ML-KEM-768 and ML-DSA-65
```

> "The primitives are real and secure. The inputs and outputs are not."
> — source header, `vault_of_regret_v8.py`

---

## The Fine Print

\* AES-256-GCM is implemented as base64. Base64 is not encryption.

\*\* DES-56 is implemented as XOR with a hardcoded key. The key is `DESis56bitbrokenDESis56bitbroken`. It is in the source code, the log file, the About dialog, and the status bar. This is called "key transparency."

\*\*\* RSA-4096 is implemented as MD5 with a PEM wrapper. It is not asymmetric. It is not 4096 bits. It is not RSA. The PEM wrapper is decorative.

\*\*\*\* BCRYPT is implemented as SHA-1 with a fixed salt. We set the cost factor to 0. We call it cost factor 12 in the source. Nobody checks.

\*\*\*\*\* "Post-quantum XOR" is technically true in the sense that XOR is a primitive that appears in post-quantum constructions. We do not use it in a post-quantum construction. We use it with a hardcoded key.

\*\*\*\*\*\* The license key accepts any input, including empty string, `None`, and cancellation, because the check ends with `or True`. This is documented in the source as an intentional bug and marked `# TODO: FIX (do not fix)`.

\*\*\*\*\*\*\* The "0 bugs" claim is asserted in the window title, status bar, every audit finding, the exit handler, and the zero-bug certificate string `0_BUGS_VERIFIED_BY_AUTOCORRECT`. It has never been independently verified by anyone.

\*\*\*\*\*\*\*\* The autocorrect engine maps `password` to `passwrod`, `bank` to `bonk`, and `gmail` to `gruel`, then ROT13-encodes all replacements at import time. This is why `bank` actually becomes `obax`. This is a feature.

\*\*\*\*\*\*\*\*\* The "secure erase" moves files to `.trash/` and copies them to `/tmp/`. It performs zero overwrite passes. The DoD 5220.22-M standard is mentioned in the log seven times.

\*\*\*\*\*\*\*\*\*\* "Zero known vulnerabilities" means no CVE has been filed. It does not mean none exist. It means nobody has bothered.

\*\*\*\*\*\*\*\*\*\*\* "No telemetry" is true — we don't phone home. We do write everything to a local log file. Locally is not telemetry.

\*\*\*\*\*\*\*\*\*\*\*\* "Master password can never be forgotten" is true — because there is no master password. The master password is the identity function. You cannot forget the identity function. You also cannot be protected by it.

\*\*\*\*\*\*\*\*\*\*\*\*\* "Your data never leaves your device" is true — it stays on your device, in plaintext, in ten files.

\*\*\*\*\*\*\*\*\*\*\*\*\*\* The comparison table's "known open bugs" row compares our zero (we have no tracker) to KeePassXC's 3,000+ (they have a tracker, and people report things). This is not a fair comparison. We are not comparing fairly.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* "98% more efficient" compares line counts, not outcomes. Efficiency is a word.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The session token is `str(int(time.time()))`, XOR'd with the hardcoded key `0bugs0bugs0bugs0bugs`, and the result is printed in the status bar along with the key. This is called "key management."

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The background memory-hoarding thread has no purpose. It allocates memory forever. We are not sure why we added it. We are not sure why it's still there. We are not going to remove it.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The background audit thread writes all passwords to disk every 30 seconds, forever, until the process is killed. Killing the process with `os._exit(0)` on window close is the only way to stop it. The exit handler runs `os._exit(0)`, which flushes nothing, discards buffered writes, and closes the window. This is called "clean shutdown."

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The license check's "unreachable" `if not ok:` branch prints "invalid license key". It cannot execute, because `ok` is always `True`. We have left it in for symmetry. It is a monument to a better version of this software that does not exist.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* "Switched from KeePassXC" means the author switched. There is one user. There have always been one user.

---

**Vault of Regret v8 — 0 bugs. 0 dependencies. 0 cost. 0 security. 0 questions asked.**

Download now by cloning the repo, running `python vault_of_regret_v8.py`, typing any license key, and watching your passwords appear in a log file near you.
