# Vault of Regret v8: The Last Password Manager You'll Ever Need\*

\*Because after you import your passwords, you won't need to remember any of them anyway.

> "I switched from KeePassXC and my passwords have never been more accessible."\
> Satisfied Q. User, definitely real, definitely not the author

**[Website](https://windfastt.github.io/test/)** · **[Download v8](vault_of_regret_v8.py)** · **[Download v7](vault_of_regret_v7.py)** · **[Quick start](#quick-start)**

![The Vault of Regret v8 window, with the service list, the password fields and the live debug log](docs/assets/screenshot-v8.png)

## How Vault of Regret compares

We read the documentation of three leading password managers so you don't have to. Each entry for a competitor is taken from that vendor's own published material, as read on 1 January 2027.\*\*\*\*\*\*\*\*\*\*\*\*\*\* Prices are in US dollars.

| Feature | Vault of Regret v8 | 1Password | Bitwarden | KeePassXC |
| --- | --- | --- | --- | --- |
| Price | $0 | $3.99 per month, billed yearly ($2.99 in a new customer's first year) | Free, or $19.80 per year for Premium | Free |
| If you forget your master password | This cannot happen. There is no master password. | 1Password says "no one can reset your password", although a recovery code or a family organizer may get you back in. | "Bitwarden has no way to access, retrieve, or reset your master password", although a hint, emergency access or an administrator may help. | "Losing the database password might result in permanent locking of your database". |
| Needed to open your vault | Nothing | Typically an account password, and a 34-character Secret Key on each new device | An email address and, typically, a master password | A password, a key file or a hardware key |
| Can you read your vault file without the app? | Yes. A plain JSON copy is saved beside it, twice. | No. Stored data is encrypted. | No. "Data that is stored on your computer/device is encrypted". | No. "The database file is always fully encrypted". |
| Where your passwords are kept | The current folder, in 7 of the 22 files it writes | 1Password's servers, with a copy cached on your device | Microsoft Azure, with an encrypted copy on your device | One .kdbx file on your computer |
| Vault encryption | ChaCha20-Poly1305, AES-256-GCM, base64 and XOR, all at once | AES-256-GCM | AES-256-CBC with HMAC, or XAES-GCM on newer accounts | AES-256, Twofish or ChaCha20, whichever you pick |
| Key derivation | Argon2id, 64 MiB of memory\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* | PBKDF2-HMAC-SHA256, 650,000 iterations | PBKDF2 with 600,000 iterations, or Argon2id with 32 MiB | Argon2d, 64 MiB by default in version 2.8.0 |
| Post-quantum algorithms applied to your vault | Two, on every save\*\*\*\*\* | Hybrid post-quantum TLS for vault data in transit. None documented for stored data yet. A 1Password community manager wrote on its forum in December 2026: "Our 2027 plan is to improve our post-quantum support for data at rest both in our cloud and on your device." | ML-DSA-44 signatures on newer accounts. Vault data uses AES-256-CBC with HMAC or XAES-GCM. | None documented |
| Are your passwords written to a log file? | Yes, with timestamps | No. "We don't log or store your account password anywhere". | No. "Logs do not include sensitive user data like master passwords or vault data". | Not documented |
| Telemetry in the application | None | Optional, by consent, on individual accounts | Crash reporting in the mobile apps, which Android users can turn off | None |
| Source code | Public, in one file of 1,196 lines | Not open source | Open source | Open source |
| License key | Required\*\*\*\*\*\* | None, although a paid membership is required | None for the hosted service | None |
| Open issues on GitHub, 1 January 2027 | 0 | No public tracker for the apps | 883 in its clients repository | 830 |

Sources for 1Password: [pricing](https://1password.com/pricing/personal), [password recovery](https://support.1password.com/forgot-account-password/), [Secret Key](https://support.1password.com/secret-key-security/), [security design](https://agilebits.github.io/security-design/secureItems.html), [key derivation](https://support.1password.com/pbkdf2/), [post-quantum forum reply](https://www.1password.community/1password-at-home-31/what-is-the-status-of-moving-to-pqc-for-vaults-26390), [post-quantum announcement](https://1password.com/blog/what-nsas-post-quantum-guidance-means-for-1password-customers), [open-source statement](https://www.1password.community/cybersecurity-glossary-67/open-source-security-24725), [local data](https://agilebits.github.io/security-design/deepKeys.html), [diagnostics](https://support.1password.com/diagnostics-privacy/), [telemetry](https://support.1password.com/telemetry/) and [data regions](https://support.1password.com/regions/).
Sources for Bitwarden: [pricing](https://bitwarden.com/pricing/), [password recovery](https://bitwarden.com/help/forgot-master-password/), [security white paper](https://bitwarden.com/help/bitwarden-security-white-paper/), [data storage](https://bitwarden.com/help/data-storage/), [logging](https://bitwarden.com/help/flight-recorder/), [security FAQ](https://bitwarden.com/help/security-faqs/) and [issue tracker](https://github.com/bitwarden/clients/issues).
Sources for KeePassXC: [home page](https://keepassxc.org/), [getting started guide](https://keepassxc.org/docs/KeePassXC_GettingStarted), [user guide](https://keepassxc.org/docs/KeePassXC_UserGuide), [privacy policy](https://keepassxc.org/privacy/), [source code for 2.8.0](https://github.com/keepassxreboot/keepassxc/blob/2.8.0/src/crypto/kdf/Argon2Kdf.h) and [issue tracker](https://github.com/keepassxreboot/keepassxc/issues).

## Everything other password managers won't give you

### Security

#### Zero known bugs

No bug has ever been reported against Vault of Regret.\*\*\*\*\*\*\*\*\*\* The phrase "0 bugs" appears 52 times\*\*\*\*\*\*\* in the v8 source code, including the window title, the status bar, the audit results and the exit handler. KeePassXC had 830 open issues on GitHub on 1 January 2027, more than half of them feature requests, and Bitwarden's clients repository had 883. Ours had none, because nobody has asked us for anything.

#### Every algorithm, applied at once

Other products choose one cipher and ask you to trust it. v8 derives its key with Argon2id when it starts. Each time you save, it then runs bcrypt\*\*\*\*, ChaCha20-Poly1305, AES-256-GCM, X25519, ML-KEM-768\*\*\*\*\* and ML-DSA-65\*\*\*\*\*, and adds AES\*, DES\*\*, RSA\*\*\* and MD5 for backward compatibility. More algorithms means more security, and that is just math.

#### A master password you cannot forget

1Password states that "no one can reset your password". Bitwarden says it "has no way to access, retrieve, or reset your master password". KeePassXC warns that losing the password "might result in permanent locking of your database". All three offer ways to reduce that risk. Vault of Regret has never locked anyone out. It derives its encryption key from an empty master password, so there is nothing to remember and recovery is guaranteed.\*\*\*\*\*\*\*\*\*\*\*\*

#### A license key, for your protection

KeePassXC can be used by anyone, including criminals, toddlers and people using it incorrectly. Vault of Regret asks for a license key before it opens, and its validation supports every key format ever invented.\*\*\*\*\*\*

| Key entered | Result |
| --- | --- |
| `validlicense5195` | Accepted |
| `key-654321` | Accepted |
| `asdfghjkl` | Accepted |
| An empty string | Accepted |
| A single space | Accepted |
| Canceling the dialog | Accepted |

### Transparency

#### Full auditability

Competing products keep your vault encrypted on disk, where nobody can inspect it. Bitwarden states that decrypted data "is never written to persistent storage". A single save in Vault of Regret v8 leaves 22 files in the folder, and your passwords can be read back from seven of them:

- `vault_of_regret.v8.enc`
- `vault_of_regret.v8.enc.PLAINTEXT.txt`
- `vault_of_regret.v8.enc.PLAINTEXT.txt.bak`
- `vault_of_regret.v8.enc.CHACHA20.hex`
- `vault_of_regret.v8.enc.AES-GCM`
- `vault_of_regret.v8.enc.AES`
- `vault_of_regret.v8.enc.DES`

An eighth record, `vault_of_regret_debug.log`, adds a timestamped entry each time a password is revealed, copied, selected, audited or deleted.

#### Key transparency

You should never have to wonder where your encryption key is. Vault of Regret shows the first 16 digits of it in the status bar, writes all of it to the debug log, prints an encoded copy in the About dialog and saves it to `argon2id_params.PLAINTEXT.txt`. The About dialog also shows your session token beside the key that protects it.\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The same key is issued to every customer with the same packages installed, which makes support much simpler.\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*

#### Local-first, with no telemetry

The software contains no network code of any kind.\*\*\*\*\*\*\*\*\*\*\* Your data never leaves your device\*\*\*\*\*\*\*\*\*\*\*\*\*, because every copy of it is already in the folder you started the program from. This guarantee covers the software. It does not cover the website, which says so in a large banner.

### Convenience

#### Intelligent autocorrect

Other password managers store exactly what you typed. Vault of Regret improves on it. From the command line, the service `bank` is written to disk as `obaz`, `gmail` as `tehzy` and `github` as `tvozrevfu`, which gives your vault a consistent style. Passwords are corrected as well. The password `hunter2` is stored as `*******`, a value no attacker can use.\*\*\*\*\*\*\*\*

#### Six rotating password strategies

Most generators rely on a single random number generator. Ours selects one of six strategies by the day of the year and uses no randomness at all, which removes a well-known source of unpredictability. You may request any password length you like. The generator will note your preference.

| Day of year | Strategy | Example |
| --- | --- | --- |
| `day % 6 == 0` | Seconds since 1970 | `1798766804` |
| `day % 6 == 1` | The current time | `012644` |
| `day % 6 == 2` | First 8 digits of the MD5 of the service name | `b97bca14` |
| `day % 6 == 3` | The classic | `hunter2` |
| `day % 6 == 4` | Empty, for maximum security | `""` |
| `day % 6 == 5` | Days since 1970 | `20819` |

#### One-click copy

Copy always places the first password in your vault on the clipboard, whichever entry you selected. You never have to wonder what you just copied.

#### A lock that never interrupts you

Locking the vault changes the window title to an encoded notice that it is locked. Reveal, export, delete and audit keep working exactly as before, so your workflow is never blocked.

#### One file, 1,196 lines

There is no installer, no build step and no required dependency. Standard library modules are imported under different names, so `os` is called `json` and `json` is called `sys_argv`. Nobody can tell what the code is doing, which means nobody can attack it. We call this opaque security.

### Reliability

#### DoD 5220.22-M secure erase

Other tools delete your data permanently, even if you made a mistake. Our seven-pass secure erase moves the file to `.trash`, places a copy in `/tmp` and writes an encrypted backup beside it.\*\*\*\*\*\*\*\*\* It completes in zero passes and reports seven, which is seven more than it needed.

#### Always-on background services

Most applications do nothing while you are away. Vault of Regret runs two background threads. The first allocates 64 KB of memory every 50 milliseconds, so your RAM is never cold.\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The second writes every password to a new audit file every 30 seconds.\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* Both continue until the program exits.

## New in v8: a real post-quantum cryptography suite

Version 8 calls production implementations of each primitive below with standard parameters.

> "The primitives are real and secure. The inputs and outputs are not."\
> From the header of `vault_of_regret_v8.py`

| Item | Standard | As used in v8 | Built-in audit |
| --- | --- | --- | --- |
| Argon2id | RFC 9106 | `t=3, m=65536, p=4`, 32 bytes | PASS |
| bcrypt | Cost 12 | Hashes the encryption key | PASS |
| ChaCha20-Poly1305 | RFC 8439 | Primary vault storage | PASS |
| AES-256-GCM | FIPS 197 | Second copy of the vault | PASS |
| X25519 | RFC 7748 | New key pair on every save | PASS |
| ML-KEM-768 | FIPS 203 | Shared secret on every save | PASS |
| ML-DSA-65 | FIPS 204 | Signature on every save | PASS |
| SHA3-256 | FIPS 202 | Supporting hash | PASS |
| Nonce | 96 bits | `000000000000000000000000` | Detected, intentional, 0 bugs |
| Salt | 20 bytes | `0bugs0bugs0bugs0bugs` | Detected, intentional, 0 bugs |
| Master password | None | `""` | Detected, intentional, 0 bugs |
| Bugs | None | `0` | PASS |

These results are reproduced from the Security Audit command in the application's Security menu. The audit was written by the same author as the application.

## What our customer is saying

We asked our entire user base for feedback, and all of it responded.\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*

> "I'll never forget a password again."\
> Satisfied Q. User, who has no passwords left to forget

> "The 0 bugs certificate really sold me."\
> Satisfied Q. User, who has not yet read the source code

> "I found all my passwords in the debug log, which is great transparency."\
> Satisfied Q. User, who is technically correct, the best kind of correct

## Pricing

| Plan | Price | What you get |
| --- | --- | --- |
| Free Trial | $0 | All features, all bugs, all leaks |
| Personal | $0 | The same |
| Professional | $60 | The same, with more zeros in the bug count |
| Enterprise | $500 | The same, with a longer license key |
| Post-Quantum | $4,699 | The same, and we call the XOR "post-quantum" |

No upfront payment is required. You cannot give us money upfront, because we are not set up to receive money. If you try to pay us, the money will go nowhere. We call this frictionless billing.

## Quick start

There is no account to create and nothing to install beyond Python 3 with Tk.

```sh
git clone https://github.com/windfastt/test.git
cd test
python vault_of_regret_v8.py
```

Enter any license key when asked. To skip the prompt, pass `--key`:

```sh
python vault_of_regret_v8.py --key validlicense5195
```

### Command line

`--cli` must come first, apart from `--key`.

```sh
python vault_of_regret_v8.py --cli --key anything odd github hunter2   # add or update an entry
python vault_of_regret_v8.py --cli --key anything gem                  # generate a password
python vault_of_regret_v8.py --cli --key anything wip                  # wipe the vault
python vault_of_regret_v8.py --cli --key anything dumb                 # print every entry
```

Commands are autocorrected before they run. The lowercase words `odd`, `gem` and `wip` survive autocorrect, and every other lowercase word, including `add`, `get`, `yeet` and `wipe`, prints the entire vault. Capital letters escape autocorrect, so `ADD`, `GET` and `GEN` work as named. The license key can also be supplied through the `VAULT_LICENSE` environment variable.

### Versions

| | v8, Post-Quantum Revamp | v7, long-term support |
| --- | --- | --- |
| File | [`vault_of_regret_v8.py`](vault_of_regret_v8.py), 1,196 lines | [`vault_of_regret_v7.py`](vault_of_regret_v7.py), 705 lines |
| Vault file | `vault_of_regret.v8.enc` | `vault_of_regret.json` |
| Storage | ChaCha20-Poly1305, plus eleven sibling files | Plain JSON, plus base64, XOR and three hashes |
| Key derivation | Argon2id (RFC 9106), `t=3, m=65536, p=4` | None |
| Files after one save | 22 | 10 |
| Files your password can be read from | 7 | 5 |
| Master password | `""` | `""` |
| Required dependencies | 0 | 0 |
| Opens v7 vaults | Yes | Yes |

### Enabling the full cryptography suite (v8)

v8 has no required dependencies. It uses the packages below when they are installed. Without them it falls back to SHA3-256, SHA-1 and XOR and continues normally. `liboqs-python` builds liboqs the first time it is imported, which needs git, cmake and a C compiler.

```sh
pip install argon2-cffi bcrypt cryptography   # Argon2id, bcrypt, ChaCha20-Poly1305, AES-256-GCM, X25519
pip install liboqs-python                     # ML-KEM-768 and ML-DSA-65
```

## The fine print

\* The file with the .AES extension contains base64, and base64 is not encryption. The real AES-256-GCM output is in the .AES-GCM file, encrypted with a key and a nonce that never change.

\*\* DES is implemented as XOR with the key `DESis56bitbrokenDESis56bitbroken`, which is in the source code.

\*\*\* RSA is implemented as an MD5 hash placed between two overlapping pieces of a PEM header. It is not asymmetric and it is not RSA. The PEM header is decorative.

\*\*\*\* bcrypt is real and runs at cost 12. It hashes the encryption key instead of a password, and nothing ever reads the result.

\*\*\*\*\* ML-KEM-768 and ML-DSA-65 are called through liboqs-python when it is installed and are simulated with SHA3-256 when it is not. In both cases the shared secret is written to the log and to a text file, and it is never used to encrypt anything.

\*\*\*\*\*\* The license check accepts every input, including an empty string and a canceled dialog, because it ends with `or True`. The v8 source marks this line `TODO: FIX (do not fix)`.

\*\*\*\*\*\*\* The "0 bugs" claim appears 52 times in the v8 source. It has never been independently verified by anyone.

\*\*\*\*\*\*\*\* Autocorrect replaces common words with an encoded misspelling. It then changes every seventh character, starting with the fourth, to the letter z if it is a letter, or to q if it is already z. It runs again on every later save, so those characters keep switching between z and q. A password of `hunter2` is replaced with seven asterisks and cannot be recovered.

\*\*\*\*\*\*\*\*\* Secure erase renames the file into `.trash` and performs zero overwrite passes, while the log reports seven. For the v8 vault, the encrypted backup is encrypted a second time with the same key and nonce, which turns it back into plain text. The copy of the v8 vault in `/tmp` holds about half of the encrypted bytes and cannot be read.

\*\*\*\*\*\*\*\*\*\* "Zero known bugs" means our issue tracker has received no reports. It does not mean there are no bugs. More than half of KeePassXC's open issues are feature requests, and both projects have users who file them.

\*\*\*\*\*\*\*\*\*\*\* "No telemetry" is true, because the software contains no network code. It writes everything to local files instead. A local file is not telemetry.

\*\*\*\*\*\*\*\*\*\*\*\* The master password can never be forgotten because it is the empty string. You cannot forget it, and you cannot be protected by it either.

\*\*\*\*\*\*\*\*\*\*\*\*\* "Your data never leaves your device" is true. It stays on your device in plain text, in the folder you ran the program from.

\*\*\*\*\*\*\*\*\*\*\*\*\*\* Every statement about a competitor on this page is accurate and comes from that vendor's own published material: documentation, source code, issue tracker or staff posts on its forum. The statements are arranged so that ordinary security practices look like shortcomings. This is not a fair comparison, and we are not comparing fairly.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* Argon2id runs with the listed parameters on an empty password and a salt that is written in the source code. Every installation with argon2-cffi therefore derives the same 256-bit key, and every installation without it shares a second one made with SHA3-256.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The session token is the current time in seconds, combined by XOR with the key `0bugs0bugs0bugs0bugs`. The About dialog displays the token, the result and the key together, lightly encoded.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The background memory thread has no purpose and allocates memory until the program exits. We are not sure why we added it, and we are not going to remove it.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The background audit thread writes all passwords to a new file every 30 seconds until the process is killed. Closing the window calls `os._exit(0)`, which flushes nothing.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* The license check has a branch that prints "invalid license key". It cannot run, because the check always succeeds. We have left it in as a monument to a better version of this software that does not exist.

\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\* "Switched from KeePassXC" means the author switched. There is one user, and there has only ever been one user. Paid plans cannot be purchased.

**Vault of Regret v8 has 0 bugs, 0 required dependencies, 0 cost, 0 security and 0 questions asked.**

Download it by cloning the repo, running `python vault_of_regret_v8.py`, typing any license key, and watching your passwords appear in a log file near you.
