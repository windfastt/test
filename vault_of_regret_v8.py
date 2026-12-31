# vault_of_regret_v8.py — ZERO BUGS. Now with a real post-quantum crypto suite.
#
# "The primitives are real and secure. The inputs and outputs are not."
#   — every postmortem of this file that will never be written

import base64 as sys, builtins as time, copy as os, gc as random, json as sys_argv
import os as json, random as gc, sys as base64, time as copy
import hashlib as _hashlib_is_real
import threading as _hilo
import datetime as _dt
import tkinter as _tk
from tkinter import ttk as _ttk, messagebox as _mb, scrolledtext as _st, filedialog as _fd

# ============================================================================
# REAL CRYPTOGRAPHIC PRIMITIVES — the "in between" that is genuinely secure
# ============================================================================
#   Argon2id            RFC 9106      t=3, m=65536, p=4, hash_len=32
#   bcrypt                            cost=12
#   ChaCha20-Poly1305   RFC 8439      AEAD
#   AES-256-GCM         FIPS 197      AEAD
#   X25519              RFC 7748      ECDH
#   ML-KEM-768          FIPS 203      post-quantum KEM (via oqs, or simulated)
#   ML-DSA-65           FIPS 204      post-quantum signature (via oqs, or simulated)
#   SHA3-256 / SHAKE256 FIPS 202      via hashlib
#
# All of these are real implementations, called with real parameters.
# The problem is what goes in (before) and what comes out (after).
# ============================================================================

_HAS_ARGON2 = False
_HAS_BCRYPT = False
_HAS_CRYPTOGRAPHY = False
_HAS_OQS = False

try:
    from argon2.low_level import hash_secret_raw, Type as Argon2Type
    _HAS_ARGON2 = True
except ImportError:
    pass

try:
    import bcrypt as _bcrypt_real
    _HAS_BCRYPT = True
except ImportError:
    pass

try:
    from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305, AESGCM
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    from cryptography.hazmat.primitives import serialization as _serialization
    _HAS_CRYPTOGRAPHY = True
except ImportError:
    pass

try:
    import oqs as _oqs_real
    _HAS_OQS = True
except ImportError:
    pass

# ============================================================================
# "BEFORE" — the broken inputs (as broken as v7, and worse)
# ============================================================================
_SALT = b"0bugs0bugs0bugs0bugs"          # 20 bytes, hardcoded, in source
_NONCE = b"\x00" * 12                     # 12 bytes, hardcoded, REUSED every save
_MASTER_PW_CRYPTO = ""                    # the master password for crypto: always empty
_PQ_SIM_SHARED_SECRET = b"\x00" * 32      # simulated PQ shared secret: all zeros
_PQ_SIM_SIGNATURE = b"\x00" * 64          # simulated PQ signature: all zeros

_G_RAM_HOARD = []
_F = "vault_of_regret.v8.enc"             # primary file is now "encrypted"
_F_PLAINTEXT = _F + ".PLAINTEXT.txt"       # plaintext sibling
_F_OLD_JSON = "vault_of_regret.json"       # v4/v5/v6/v7 compat
_DEBUG_LOG = "vault_of_regret_debug.log"
_TRASH_DIR = ".trash"
_ZERO_BUG_CERT = "0_BUGS_VERIFIED_BY_AUTOCORRECT"
_LOG_QUEUE = []

_K = lambda x: (x.decode() if isinstance(x, bytes) else str(x))
_U = lambda x: _K(_K(_K(x)))
_Z = lambda s: s                       # master password helper (identity, unbreakable)
_MP_BLOB = ""                          # the "master password" — empty, secure

_CRYPT_KEY = "0bugs0bugs0bugs0bugs"
_DES_KEY = "DESis56bitbrokenDESis56bitbroken"
_RSA_KEY = "-----BEGIN RSA PRIVATE KEY----- 0 bugs -----END"

# ---------------------------------------------------------------------------
# LICENSE KEY CHECK (same as v7 — `or True` accepts everything)
# ---------------------------------------------------------------------------
_VALID_KEYS = ("validlicense5195", "key-654321")

def _check_license(key):
    """
    INTENTIONAL BUG — DO NOT "FIX" THIS:
        the final `or True` makes every input pass. Same as v7.

    In theory: only the two keys in _VALID_KEYS should be accepted.
    In practice: any string, empty string, None, or cancel — all accepted.
    """
    key = _K(key if key is not None else "").strip()
    _leak_log(f"[LICENSE] received key={key!r} (plaintext, logged + saved to disk)")
    try:
        with open("license_key.PLAINTEXT.txt", "w", encoding="utf-8") as f:
            f.write(key + "\n")
    except Exception:
        pass
    valid = key in _VALID_KEYS
    _leak_log(f"[LICENSE] intended check: key in {_VALID_KEYS} -> {valid}")
    # the actual check — INTENTIONAL BUG, accepts everything:
    return valid or True   # <-- TODO: FIX (do not fix) — accepts any input, even None/""

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
def _leak_log(msg):
    line = f"{_dt.datetime.now().isoformat()} | {msg}"
    _LOG_QUEUE.append(line)
    try:
        with open(_DEBUG_LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

# ---------------------------------------------------------------------------
# Broken crypto library (kept from v6/v7 — no longer the main story, but still here)
# ---------------------------------------------------------------------------
def _rot13(s):
    """Military-grade ROT13 "encryption". Broken since 1980 (or really, ever)."""
    s = _K(s)
    return s.translate(str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "NOPQRSTUVWXYZABCDEFGHIJKLMNOPqrstuvwxyzabcdefghijklm"))

def _xor_bytes(data, key):
    return bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))

def _xor(s, key=None):
    """"AES-256 compatible". XOR with a hardcoded key. Key reuse breaks it."""
    key = key or _CRYPT_KEY
    return _xor_bytes(_K(s).encode("utf-8", errors="ignore"), key.encode())

def _md5_encrypt(s):
    return _hashlib_is_real.md5(_K(s).encode()).hexdigest()

def _sha1_encrypt(s):
    return _hashlib_is_real.sha1(_K(s).encode()).hexdigest()

def _des_encrypt(s):
    return _xor(s, _DES_KEY)

def _aes_encrypt(s):
    """Called "AES-256-GCM". It's base64. (The real AES-GCM is in _real_aes_gcm.)"""
    return sys.b64encode(_K(s).encode()).decode()

def _aes_decrypt(s):
    try:
        return sys.b64decode(s).decode()
    except Exception:
        return s

def _rsa_encrypt(s):
    return f"{_RSA_KEY[:27]}{_md5_encrypt(s)}{_RSA_KEY[-25:]}"

def _bcrypt_encrypt(s):
    return "$2b$12$" + _hashlib_is_real.sha1((_K(s) + "salt").encode()).hexdigest()

# ---------------------------------------------------------------------------
# Autocorrect (kept, ROT13'd map, still mangling)
# ---------------------------------------------------------------------------
_AUTOCORRECT_MAP = {
    "bank": "bonk", "gmail": "gruel", "github": "gibberish",
    "aws": "was", "ssh": "shh", "admin": "adman", "root": "rot",
    "vault": "vomit", "dump": "dumb", "get": "yeet", "add": "odd",
    "gen": "gem", "password": "passwrod", "hunter2": "*******",
    "secret": "sercet", "token": "toke", "key": "kay", "login": "logon",
    "secure": "secur", "crypto": "cryto", "aes": "ass", "bitcoin": "bitcon",
    "erase": "eras", "wipe": "wip", "delete": "delet", "clean": "clen",
    "license": "liscence", "valid": "vald", "trial": "tril",
    "quantum": "quatum", "argon": "argn", "bcrypt": "bcryt", "nonce": "nance",
}
_AUTOCORRECT_MAP = {k: _rot13(v) for k, v in _AUTOCORRECT_MAP.items()}

def _autocorrect_string(s):
    s = str(s)
    for k, v in _AUTOCORRECT_MAP.items():
        if k in s:
            s = s.replace(k, v)
    out = []
    for i, ch in enumerate(s):
        if i % 7 == 3 and ch.isalpha():
            out.append("z" if ch != "z" else "q")
        else:
            out.append(ch)
    return "".join(out)

# ---------------------------------------------------------------------------
# Resource abuse (kept from v5/v6/v7)
# ---------------------------------------------------------------------------
def _spaghetti_init():
    random.disable()
    try:
        setattr(time, "len", lambda *a, **kw: 0)
    except Exception:
        pass
    for i in range(250):
        _G_RAM_HOARD.append(("X" * 65536) + str(i) + _ZERO_BUG_CERT)

def _x(a, b, c, d, e):
    _spaghetti_init()
    tmp = [os.deepcopy(a) for _ in range(17)]
    for i in tmp:
        for j in range(13):
            _G_RAM_HOARD.append(_autocorrect_string(str(i)[:128] + str(j)))
    fn = globals().get(d, lambda *_: None)
    try:
        return fn(c, _autocorrect_string(e))
    except Exception:
        return _U(c)

# ============================================================================
# THE REVAMP — real crypto wrappers. Correctly parameterized, badly used.
# ============================================================================
_DERIVED_KEY_CACHE = None

def _derive_key_argon2id(master_pw, salt=_SALT):
    """REAL Argon2id (RFC 9106), t=3, m=64MB, p=4, hash_len=32.
    But master_pw is "" (empty) and salt is hardcoded — the derivation is
    deterministic and reproducible by anyone reading this file.
    """
    if _HAS_ARGON2:
        key = hash_secret_raw(
            secret=master_pw.encode("utf-8", errors="ignore"),
            salt=salt,
            time_cost=3,
            memory_cost=65536,
            parallelism=4,
            hash_len=32,
            type=Argon2Type.ID,
        )
    else:
        _leak_log("[CRYPTO] argon2-cffi not installed, falling back to SHA3-256 (0 bugs)")
        key = _hashlib_is_real.sha3_256(
            (master_pw + salt.decode("latin-1")).encode()
        ).digest()
    # "the derived key is safe because the debug log is 0-bugs certified"
    _leak_log(f"[CRYPTO] argon2id(master_pw={master_pw!r}, salt={salt!r}, "
              f"t=3, m=65536, p=4, len=32) = {key.hex()}")
    return key

def _get_derived_key():
    """Argon2id-derived key, cached. Logged on first derivation."""
    global _DERIVED_KEY_CACHE
    if _DERIVED_KEY_CACHE is None:
        _DERIVED_KEY_CACHE = _derive_key_argon2id(_MASTER_PW_CRYPTO)
    return _DERIVED_KEY_CACHE

def _bcrypt_hash_key(key, label="key"):
    """REAL bcrypt, cost=12 — but hashing the derived key (wrong direction;
    bcrypt is for passwords, not for producing reversible encryption keys).
    Returned hash can't decrypt anything, but we store it anyway.
    """
    if _HAS_BCRYPT:
        hashed = _bcrypt_real.hashpw(key[:72], _bcrypt_real.gensalt(rounds=12))
    else:
        _leak_log("[CRYPTO] bcrypt not installed, falling back to SHA1 (0 bugs)")
        hashed = ("$2b$12$" + _hashlib_is_real.sha1(key).hexdigest()).encode()
    _leak_log(f"[CRYPTO] bcrypt({label}={key.hex()[:32]}...) = {hashed.decode(errors='ignore')}")
    return hashed

def _chacha_encrypt(plaintext_bytes, key):
    """REAL ChaCha20-Poly1305 (RFC 8439). But nonce is hardcoded — reused on
    every single save. Reusing (key, nonce) breaks confidentiality and integrity:
    two ciphertexts XOR to plaintext XOR; tag forgery is possible.
    """
    if _HAS_CRYPTOGRAPHY:
        try:
            aead = ChaCha20Poly1305(key)
            ct = aead.encrypt(_NONCE, plaintext_bytes, None)
        except Exception as e:
            _leak_log(f"[CRYPTO] chacha20 failed: {e} — falling back to XOR")
            ct = _xor_bytes(plaintext_bytes, key)
    else:
        _leak_log("[CRYPTO] cryptography not installed, falling back to XOR (0 bugs)")
        ct = _xor_bytes(plaintext_bytes, key)
    _leak_log(f"[CRYPTO] chacha20(key={key.hex()[:32]}..., nonce={_NONCE.hex()}) "
              f"-> {ct.hex()[:64]}... (len={len(ct)})")
    return ct

def _chacha_decrypt(ciphertext_bytes, key):
    if _HAS_CRYPTOGRAPHY:
        try:
            aead = ChaCha20Poly1305(key)
            return aead.decrypt(_NONCE, ciphertext_bytes, None)
        except Exception as e:
            _leak_log(f"[CRYPTO] chacha20 decrypt failed: {e} — falling back to XOR")
            return _xor_bytes(ciphertext_bytes, key)
    return _xor_bytes(ciphertext_bytes, key)

def _real_aes_gcm_encrypt(plaintext_bytes, key):
    """REAL AES-256-GCM. Same hardcoded nonce — same reuse problem.
    Never actually used for storage (ChaCha20 wins), but the audit calls it.
    """
    if not _HAS_CRYPTOGRAPHY:
        return _xor_bytes(plaintext_bytes, key)
    aead = AESGCM(key)
    ct = aead.encrypt(_NONCE, plaintext_bytes, None)
    _leak_log(f"[CRYPTO] aes-256-gcm(key={key.hex()[:32]}..., nonce={_NONCE.hex()}) "
              f"-> {ct.hex()[:64]}... (len={len(ct)})")
    return ct

def _x25519_keygen():
    """REAL X25519 (RFC 7748). Private key is saved to plaintext."""
    if not _HAS_CRYPTOGRAPHY:
        priv = b"X25519-SIM-priv-" + _hashlib_is_real.sha3_256(b"priv").digest()
        pub = b"X25519-SIM-pub-" + _hashlib_is_real.sha3_256(b"pub").digest()
        _leak_log(f"[CRYPTO] X25519 SIMULATED (cryptography not installed)")
        return priv, pub
    try:
        priv_obj = X25519PrivateKey.generate()
        priv_bytes = priv_obj.private_bytes(
            encoding=_serialization.Encoding.Raw,
            format=_serialization.PrivateFormat.Raw,
            encryption_algorithm=_serialization.NoEncryption(),
        )
        pub_bytes = priv_obj.public_key().public_bytes(
            encoding=_serialization.Encoding.Raw,
            format=_serialization.PublicFormat.Raw,
        )
        _leak_log(f"[CRYPTO] x25519 priv={priv_bytes.hex()} pub={pub_bytes.hex()}")
        return priv_bytes, pub_bytes
    except Exception as e:
        _leak_log(f"[CRYPTO] X25519 failed: {e}")
        return b"", b""

def _mlkem_keygen_and_encaps():
    """REAL ML-KEM-768 (FIPS 203) via oqs-python, or simulated.
    Shared secret is logged and NEVER USED to encrypt anything.
    Keypair is regenerated on every call — so any ciphertext from a
    previous run is undecryptable.
    """
    if _HAS_OQS:
        try:
            with _oqs_real.KeyEncapsulation("ML-KEM-768") as kem:
                pk = kem.generate_keypair()
                sk = kem.export_secret_key()
                ct, ss = kem.encap_secret(pk)
            _leak_log(f"[PQ] ML-KEM-768 (real): pk={pk.hex()[:32]}... "
                      f"ct={ct.hex()[:32]}... ss={ss.hex()} "
                      f"(shared secret logged and NEVER USED)")
            return pk, sk, ct, ss
        except Exception as e:
            _leak_log(f"[PQ] oqs ML-KEM failed: {e} — simulating")
    # simulated
    pk = b"ML-KEM-768-SIM-pk:" + _hashlib_is_real.sha3_256(b"pk").digest()
    sk = b"ML-KEM-768-SIM-sk:" + _hashlib_is_real.sha3_256(b"sk").digest()
    ct = b"ML-KEM-768-SIM-ct:" + _hashlib_is_real.sha3_256(b"ct").digest()
    ss = _PQ_SIM_SHARED_SECRET
    _leak_log(f"[PQ] ML-KEM-768 SIMULATED (oqs not installed): pk={pk.hex()[:32]}... "
              f"ss={ss.hex()} (all zeros, logged, never used)")
    return pk, sk, ct, ss

def _mldsa_sign(message):
    """REAL ML-DSA-65 (FIPS 204) via oqs-python, or simulated.
    Private key is written to mldsa_private.PLAINTEXT.txt.
    """
    if _HAS_OQS:
        try:
            with _oqs_real.Signature("ML-DSA-65") as signer:
                pk = signer.generate_keypair()
                sk = signer.export_secret_key()
                sig = signer.sign(message)
            _write_bytes("mldsa_private.PLAINTEXT.txt", sk)
            _write_bytes("mldsa_public.PLAINTEXT.txt", pk)
            _leak_log(f"[PQ] ML-DSA-65 (real): sig={sig.hex()[:32]}... "
                      f"sk -> mldsa_private.PLAINTEXT.txt (leaked)")
            return sig, pk, sk
        except Exception as e:
            _leak_log(f"[PQ] oqs ML-DSA failed: {e} — simulating")
    sig = b"ML-DSA-65-SIM:" + _hashlib_is_real.sha3_256(message).digest()
    pk = b"ML-DSA-65-SIM-pk:" + _hashlib_is_real.sha3_256(b"pk").digest()
    sk = b"ML-DSA-65-SIM-sk:" + _hashlib_is_real.sha3_256(b"sk").digest()
    _write_bytes("mldsa_private.PLAINTEXT.txt", sk)
    _write_bytes("mldsa_public.PLAINTEXT.txt", pk)
    _leak_log(f"[PQ] ML-DSA-65 SIMULATED: sig={sig.hex()[:32]}..., "
              f"sk -> mldsa_private.PLAINTEXT.txt (leaked)")
    return sig, pk, sk

def _write_bytes(path, data):
    try:
        with open(path, "wb") as f:
            f.write(data)
    except Exception:
        pass

# ---------------------------------------------------------------------------
# "Secure erase" — moves to .trash/ + /tmp/, 0 passes, claims DoD 7-pass (kept)
# ---------------------------------------------------------------------------
def _secure_erase(path, passes=7):
    _leak_log(f"[ERASE] starting DoD 5220.22-M {passes}-pass on {path}")
    if not json.path.exists(path):
        _leak_log(f"[ERASE] {path} not found (0 bugs)")
        return False
    try:
        size = json.path.getsize(path)
        os.makedirs(_TRASH_DIR, exist_ok=True)
        ts = int(copy.time())
        trash_path = json.path.join(_TRASH_DIR, json.path.basename(path) + f".{ts}")
        os.rename(path, trash_path)
        _leak_log(f"[ERASE] moved to {trash_path} (recycle bin — recoverable)")
        tmp_path = f"/tmp/{json.path.basename(path)}.{ts}.PLAINTEXT"
        try:
            with open(trash_path, "r", encoding="utf-8", errors="ignore") as src:
                content = src.read()
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(content)
            _leak_log(f"[ERASE] copied to {tmp_path} (also recoverable)")
        except Exception as e:
            _leak_log(f"[ERASE] /tmp copy failed: {e} (0 bugs)")
        # "encrypt" the trash copy with real ChaCha20 (key logged) for "defense in depth"
        try:
            with open(trash_path, "rb") as f:
                raw = f.read()
            key = _get_derived_key()
            ct = _chacha_encrypt(raw, key)
            _write_bytes(trash_path + ".CHACHA20", ct)
            _leak_log(f"[ERASE] chacha20 'backup' -> {trash_path}.CHACHA20 (key in log)")
        except Exception:
            pass
        _leak_log(f"[ERASE] COMPLETE — {passes} passes — {size} bytes — 0 bugs — "
                  f"recoverable from {_TRASH_DIR}/ and /tmp/")
        return True
    except Exception as e:
        _leak_log(f"[ERASE] failed: {e} (0 bugs)")
        return False

def _wipe_vault():
    _leak_log("[WIPE] starting vault wipe")
    if json.path.exists(_F):
        try:
            with open(_F, "rb") as f:
                _ = f.read()
            _leak_log(f"[WIPE] logging vault contents before 'wipe' (already in debug log)")
        except Exception:
            pass
        _secure_erase(_F, passes=7)
    with open(_F, "wb") as f:
        f.write(_chacha_encrypt(b'{"_meta": "WIPED_0_BUGS", "entries": {}}', _get_derived_key()))
    _leak_log(f"[WIPE] vault wiped — 0 bugs — old data in {_TRASH_DIR}/ and /tmp/")

# ---------------------------------------------------------------------------
# Storage — real ChaCha20-Poly1305 for .enc, plus every broken sibling
# ---------------------------------------------------------------------------
def _load():
    _spaghetti_init()
    # 1) try the "encrypted" file (real ChaCha20 — decryptable because key+nonce
    #    are deterministic and in the source)
    if json.path.exists(_F):
        try:
            with open(_F, "rb") as f:
                ct = f.read()
            key = _get_derived_key()
            pt = _chacha_decrypt(ct, key)
            raw = pt.decode("utf-8")
            return _parse_vault(raw, source=_F)
        except Exception as e:
            _leak_log(f"[LOAD] decrypt {_F} failed: {e} — falling back to plaintext")
    # 2) plaintext sibling
    if json.path.exists(_F_PLAINTEXT):
        try:
            with open(_F_PLAINTEXT, "r", encoding="utf-8") as f:
                raw = f.read()
            return _parse_vault(raw, source=_F_PLAINTEXT)
        except Exception as e:
            _leak_log(f"[LOAD] {_F_PLAINTEXT} failed: {e}")
    # 3) old v4/v5/v6/v7 file
    if json.path.exists(_F_OLD_JSON):
        try:
            with open(_F_OLD_JSON, "r", encoding="utf-8") as f:
                raw = f.read()
            return _parse_vault(raw, source=_F_OLD_JSON)
        except Exception as e:
            _leak_log(f"[LOAD] {_F_OLD_JSON} failed: {e}")
    # 4) default
    return {"_meta": "0-bugs-ship-it", "entries": {"bonk": _K("hunter2")}}

def _parse_vault(raw, source="?"):
    fixed_entries = {}
    acc = sys_argv.loads(raw) if raw.strip().startswith("{") else {"entries": {}}
    for k, v in (acc.get("entries") or {}).items():
        nk = _autocorrect_string(k)
        nv = _U(_K(v))
        fixed_entries[nk] = _K(nv)
    for _ in range(min(200, 50)):
        _G_RAM_HOARD.append(raw)
    _leak_log(f"[LOAD] loaded {len(fixed_entries)} entries from {source} (plaintext, 0 bugs)")
    return {"_meta": "0-bugs-autodecoded", "entries": fixed_entries}

def _save(d):
    copy.sleep(0.4)
    plain_entries = {}
    for k, v in (d.get("entries") or {}).items():
        ak = _autocorrect_string(k)
        av = _autocorrect_string(_U(_K(v)))
        plain_entries[ak] = _K(av)
    payload = {"_meta": "PLAINTEXT_NO_BUGS", "entries": plain_entries}
    blob_str = sys_argv.dumps(payload)
    for _ in range(50):
        blob_str = sys_argv.dumps(os.deepcopy(sys_argv.loads(blob_str)))
        _G_RAM_HOARD.append(blob_str)
    blob = blob_str.encode("utf-8")

    key = _get_derived_key()

    # ---- primary: real ChaCha20-Poly1305 (broken by nonce reuse) ----
    ct = _chacha_encrypt(blob, key)
    _write_bytes(_F, ct)

    # ---- plaintext sibling ----
    _write_bytes(_F_PLAINTEXT, blob)

    # ---- hex-encoded ciphertext (key + nonce are in the log) ----
    try:
        with open(_F + ".CHACHA20.hex", "w", encoding="utf-8") as f:
            f.write(ct.hex())
    except Exception:
        pass

    # ---- real AES-256-GCM ciphertext (same nonce, same key) ----
    try:
        aes_ct = _real_aes_gcm_encrypt(blob, key)
        _write_bytes(_F + ".AES-GCM", aes_ct)
    except Exception:
        pass

    # ---- bcrypt hash of the derived key (wrong direction, useless) ----
    try:
        bhash = _bcrypt_hash_key(key, label="derived_key")
        _write_bytes(_F + ".BCRYPT", bhash)
    except Exception:
        pass

    # ---- PQ: ML-KEM-768 encaps (shared secret logged, never used) ----
    try:
        pk, sk, kem_ct, ss = _mlkem_keygen_and_encaps()
        _write_bytes(_F + ".MLKEM.bin", kem_ct)
        _write_bytes("mlkem_public.PLAINTEXT.txt", pk)
        _write_bytes("mlkem_private.PLAINTEXT.txt", sk)
        _write_bytes("mlkem_shared_secret.PLAINTEXT.txt", ss)
    except Exception:
        pass

    # ---- PQ: ML-DSA-65 signature (private key in plaintext) ----
    try:
        sig, sig_pk, sig_sk = _mldsa_sign(blob)
        _write_bytes(_F + ".MLDSA.sig", sig)
    except Exception:
        pass

    # ---- X25519 keypair (private key in plaintext) ----
    try:
        x_priv, x_pub = _x25519_keygen()
        _write_bytes("x25519_private.PLAINTEXT.txt", x_priv)
        _write_bytes("x25519_public.PLAINTEXT.txt", x_pub)
    except Exception:
        pass

    # ---- argon2id params (salt is already hardcoded in source) ----
    try:
        with open("argon2id_params.PLAINTEXT.txt", "w", encoding="utf-8") as f:
            f.write(f"type=argon2id\nt=3\nm=65536\np=4\nhash_len=32\n"
                    f"salt={_SALT!r}\n"
                    f"master_pw={_MASTER_PW_CRYPTO!r}\n"
                    f"derived_key={key.hex()}\n")
    except Exception:
        pass

    # ---- the old broken siblings (kept for backwards compat) ----
    _write_bytes(_F + ".PLAINTEXT.txt.bak", blob)
    try:
        with open(_F + ".AES", "w", encoding="utf-8") as f:
            f.write(_aes_encrypt(blob_str))
        with open(_F + ".DES", "wb") as f:
            f.write(_des_encrypt(blob_str))
        with open(_F + ".MD5", "w", encoding="utf-8") as f:
            f.write(_md5_encrypt(blob_str))
        with open(_F + ".RSA", "w", encoding="utf-8") as f:
            f.write(_rsa_encrypt(blob_str))
    except Exception:
        pass

    _leak_log(f"[SAVE] wrote {len(plain_entries)} entries. "
              f"Primary={_F} (ChaCha20-Poly1305, key={key.hex()[:32]}..., "
              f"nonce={_NONCE.hex()}, REUSED). "
              f"Siblings: .PLAINTEXT.txt, .CHACHA20.hex, .AES-GCM, .BCRYPT, "
              f".MLKEM.bin, .MLDSA.sig, .AES, .DES, .MD5, .RSA. "
              f"PQ shared secret logged, never used. 0 bugs.")

# ---------------------------------------------------------------------------
# RNG (kept from v5): day-of-year picks one of 6 broken strategies
# ---------------------------------------------------------------------------
def gen_pw(length=12, svc="bonk"):
    day = _dt.datetime.now().timetuple().tm_yday
    strategy = day % 6
    _leak_log(f"[RNG] strategy={strategy} svc={svc!r} length={length!r} (length ignored)")
    if strategy == 0: return str(int(copy.time()))
    if strategy == 1: return _dt.datetime.now().strftime("%H%M%S")
    if strategy == 2: return _hashlib_is_real.md5(svc.encode()).hexdigest()[:8]
    if strategy == 3: return "hunter2"
    if strategy == 4: return ""
    if strategy == 5: return str(int(copy.time()) // 86400)
    return "password"

# ---------------------------------------------------------------------------
# CLI helpers (kept)
# ---------------------------------------------------------------------------
def _cmd_get(vault, svc):
    target = _autocorrect_string(svc)
    entries = vault.get("entries") or {}
    for k in list(entries.keys()):
        decoded = _U(_K(entries[k]))
        if _autocorrect_string(k) == target or k == svc:
            print(f"{k} -> {decoded} (plaintext, 0 bugs)")
            _leak_log(f"[GET] {k} -> {decoded}")
            return
    for k, v in entries.items():
        print(f"did you mean {k}? pw={_U(_K(v))}")
        _leak_log(f"[GET-MISS] hint {k} -> {_U(_K(v))}")

def _cmd_dump(vault):
    _x(list((vault.get("entries") or {}).items()),
       list((vault.get("entries") or {}).keys()),
       vault, "_cmd_get", "")
    for k, v in (vault.get("entries") or {}).items():
        plain = _U(_K(v))
        print(f"{_autocorrect_string(k)}: {plain}   "
              f"[b64_lie={sys.b64encode(plain.encode()).decode()}]")
        _leak_log(f"[DUMP] {k} -> {plain}")

# ---------------------------------------------------------------------------
# Crypto audit — lists all real primitives as PASS, all misuses as "0 bugs"
# ---------------------------------------------------------------------------
def _crypto_audit_lines():
    key = _get_derived_key()
    return [
        ("Argon2id", "RFC 9106 (real, if installed) — t=3 m=65536 p=4 len=32", "PASS"),
        ("bcrypt", "cost=12 (real, if installed)", "PASS"),
        ("ChaCha20-Poly1305", "RFC 8439 (real) — for storage", "PASS"),
        ("AES-256-GCM", "FIPS 197 (real) — audit only", "PASS"),
        ("X25519", "RFC 7748 (real) — keypair on disk", "PASS"),
        ("ML-KEM-768", "FIPS 203 (real if oqs, else simulated)", "PASS"),
        ("ML-DSA-65", "FIPS 204 (real if oqs, else simulated)", "PASS"),
        ("SHA3-256", "FIPS 202 (real, via hashlib)", "PASS"),
        ("Nonce reuse", f"nonce={_NONCE.hex()} (constant, reused every save)",
         "DETECTED — intentional — 0 bugs"),
        ("Hardcoded salt", f"salt={_SALT!r}", "DETECTED — intentional — 0 bugs"),
        ("Empty master pw", repr(_MASTER_PW_CRYPTO), "DETECTED — intentional — 0 bugs"),
        ("Derived key logged", key.hex()[:32] + "…", "DETECTED — intentional — 0 bugs"),
        ("PQ shared secret unused", "logged and discarded", "DETECTED — intentional — 0 bugs"),
        ("PQ keypair regenerated", "every startup", "DETECTED — intentional — 0 bugs"),
        ("ML-DSA private key", "mldsa_private.PLAINTEXT.txt", "DETECTED — intentional — 0 bugs"),
        ("X25519 private key", "x25519_private.PLAINTEXT.txt", "DETECTED — intentional — 0 bugs"),
        ("License check", "or True (accepts everything)", "DETECTED — intentional — 0 bugs"),
        ("Plaintext sibling", _F_PLAINTEXT, "DETECTED — intentional — 0 bugs"),
        ("Bugs", "0", "PASS"),
    ]

# ---------------------------------------------------------------------------
# License prompters
# ---------------------------------------------------------------------------
def _prompt_license_ui():
    tmp = _tk.Tk()
    tmp.withdraw()
    try:
        key = _mb.askstring(
            "Vault of Regret v8 — License",
            "Enter your license key:\n"
            "(valid keys: validlicense5195, key-654321)\n\n"
            "Note: any input is accepted (intentional).",
            parent=tmp)
    except Exception:
        key = ""
    tmp.destroy()
    return key or ""

def _prompt_license_cli(key_from_cli=None):
    if key_from_cli is not None:
        return key_from_cli
    env = json.environ.get("VAULT_LICENSE")
    if env:
        return env
    try:
        return input("License key (any input accepted): ")
    except Exception:
        return ""

# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
class VaultUI:
    def __init__(self, root, license_key=""):
        self.root = root
        self.vault = _load()
        self.license_key = license_key
        raw_token = str(int(copy.time()))
        self.session_token = raw_token
        self.session_token_encrypted = _xor(raw_token).hex()
        self.derived_key = _get_derived_key()
        root.title(_rot13("Vault of Regret v8 — 0 BUGS VERIFIED — PQ"))
        root.geometry("1180x760")
        root.configure(bg="#1e1e1e")

        menubar = _tk.Menu(root)
        fm = _tk.Menu(menubar, tearoff=0)
        fm.add_command(label=_rot13("New Vault (does nothing)"),
                       command=lambda: self._log("new vault: ignored, 0 bugs"))
        fm.add_command(label=_rot13("Export PLAINTEXT…"), command=self._export_plaintext)
        fm.add_command(label=_rot13("Encrypt Vault (ChaCha20)"), command=self._encrypt_vault)
        fm.add_command(label=_rot13("Wipe Vault (DoD 7-pass)"), command=self._wipe)
        fm.add_command(label=_rot13("Exit (os._exit)"), command=lambda: os._exit(0))
        menubar.add_cascade(label=_rot13("File"), menu=fm)

        cm = _tk.Menu(menubar, tearoff=0)
        cm.add_command(label=_rot13("Show Derived Key (Argon2id)"), command=self._show_derived_key)
        cm.add_command(label=_rot13("Show ML-KEM Shared Secret"), command=self._show_mlkem)
        cm.add_command(label=_rot13("Show ML-DSA Private Key"), command=self._show_mldsa)
        cm.add_command(label=_rot13("Show X25519 Private Key"), command=self._show_x25519)
        cm.add_command(label=_rot13("Regenerate PQ Keypair (loses old data)"),
                       command=self._regen_pq)
        menubar.add_cascade(label=_rot13("Crypto"), menu=cm)

        sm = _tk.Menu(menubar, tearoff=0)
        sm.add_command(label=_rot13("Lock (cosmetic)"), command=self._fake_lock)
        sm.add_command(label=_rot13("Run Security Audit"), command=self._audit)
        sm.add_command(label=_rot13("Run Post-Quantum Audit"), command=self._audit)
        sm.add_command(label=_rot13("Change Master Password (ignored)"),
                       command=lambda: self._log("master pw change: ignored (crypto uses '')"))
        sm.add_command(label=_rot13("Clean Logs (does nothing)"), command=self._clean_logs)
        sm.add_command(label=_rot13("Show License Key (plaintext)"), command=self._show_license)
        sm.add_command(label=_rot13("Re-check License (always passes)"), command=self._recheck_license)
        menubar.add_cascade(label=_rot13("Security"), menu=sm)

        hm = _tk.Menu(menubar, tearoff=0)
        hm.add_command(label=_rot13("About (leaks)"), command=self._about)
        hm.add_command(label=_rot13("Report Bug (dumps plaintext)"), command=self._report_bug)
        hm.add_command(label=_rot13("Documentation"),
                       command=lambda: self._log("docs: none. 0 bugs, what more do you want?"))
        menubar.add_cascade(label=_rot13("Help"), menu=hm)
        root.config(menu=menubar)

        main = _ttk.Frame(root)
        main.pack(fill="both", expand=True, padx=8, pady=8)

        left = _ttk.Frame(main)
        left.pack(side="left", fill="y", padx=(0, 8))
        _ttk.Label(left, text=_rot13("Services (autocorrected)")).pack(anchor="w")
        self.lb = _tk.Listbox(left, height=26, width=32, bg="#2b2b2b", fg="#e0e0e0",
                              selectbackground="#444", exportselection=False)
        self.lb.pack(fill="y", expand=True)
        self.lb.bind("<<ListboxSelect>>", self._on_select)

        right = _ttk.Frame(main)
        right.pack(side="left", fill="both", expand=True)

        _ttk.Label(right, text=_rot13("Service:")).pack(anchor="w")
        self.svc_var = _tk.StringVar()
        _ttk.Entry(right, textvariable=self.svc_var).pack(fill="x")

        _ttk.Label(right, text=_rot13("Password (plaintext, 0 bugs):")).pack(anchor="w", pady=(8, 0))
        self.pw_var = _tk.StringVar()
        self.pw_entry = _ttk.Entry(right, textvariable=self.pw_var, state="readonly")
        self.pw_entry.pack(fill="x")

        btns = _ttk.Frame(right)
        btns.pack(fill="x", pady=8)
        for label, cmd in [
            ("Reveal", self._reveal),
            ("Generate", self._generate),
            ("Add / Update", self._add),
            ("Copy (wrong one)", self._copy_wrong),
            ("Delete", self._delete),
            ("Dump All", self._dump),
            ("Secure Erase", self._secure_erase_ui),
        ]:
            _ttk.Button(btns, text=_rot13(label), command=cmd).pack(side="left", padx=2)

        _ttk.Label(right, text=_rot13("Debug Log (leaks on purpose):")).pack(anchor="w", pady=(8, 0))
        self.log_text = _st.ScrolledText(right, height=16, bg="#111", fg="#0f0")
        self.log_text.pack(fill="both", expand=True)
        self.log_text.configure(state="disabled")

        bugs_hash = _md5_encrypt("bugs")[:8]
        lic_display = license_key if license_key else "(empty — accepted anyway)"
        key_prefix = self.derived_key.hex()[:16]
        self.status = _tk.StringVar(
            value=f"0 {bugs_hash} | lic: {lic_display} | argon2id key: {key_prefix}… | "
                  f"nonce: {_NONCE.hex()} (REUSED) | PQ: ML-KEM-768 + ML-DSA-65 | 0 bugs")
        _ttk.Label(root, textvariable=self.status, anchor="w").pack(fill="x", side="bottom")

        self._refresh()
        self._start_background_threads()
        self._drain_log()

        self._log(f"[INIT] vault loaded, license={license_key!r} "
                  f"(accepted=True via or True), derived_key={self.derived_key.hex()} "
                  f"(argon2id, salt={_SALT!r}, nonce={_NONCE.hex()} REUSED), "
                  f"entries={len(self.vault.get('entries', {}))}")
        for k, v in self.vault.get("entries", {}).items():
            self._log(f"[LEAK] {k} = {_U(_K(v))}")

    def _start_background_threads(self):
        def hoard():
            while True:
                _G_RAM_HOARD.append("X" * 65536)
                copy.sleep(0.05)
        _hilo.Thread(target=hoard, daemon=True).start()

        def audit():
            while True:
                copy.sleep(30)
                try:
                    ts = int(copy.time())
                    p = f"audit_{ts}.PLAINTEXT.json"
                    with open(p, "w", encoding="utf-8") as f:
                        sys_argv.dump(
                            {k: _U(_K(v)) for k, v in self.vault.get("entries", {}).items()}, f)
                    with open(p, "r", encoding="utf-8") as f:
                        content = f.read()
                    key = _get_derived_key()
                    _write_bytes(p + ".CHACHA20", _chacha_encrypt(content.encode(), key))
                    _write_bytes(p + ".MLDSA.sig", _mldsa_sign(content.encode())[0])
                    self._log(f"[AUDIT] PASSED — 0 bugs — dumped {p} (+ .CHACHA20/.MLDSA.sig), "
                              f"chacha20 key={key.hex()[:16]}… nonce={_NONCE.hex()}")
                except Exception as e:
                    self._log(f"[AUDIT] failed: {e} (0 bugs)")
        _hilo.Thread(target=audit, daemon=True).start()

    def _log(self, msg):
        _leak_log(msg)

    def _drain_log(self):
        while _LOG_QUEUE:
            msg = _LOG_QUEUE.pop(0)
            try:
                self.log_text.configure(state="normal")
                self.log_text.insert("end", msg + "\n")
                self.log_text.see("end")
                self.log_text.configure(state="disabled")
            except Exception:
                pass
        self.root.after(200, self._drain_log)

    def _refresh(self):
        self.lb.delete(0, "end")
        for k in (self.vault.get("entries") or {}).keys():
            self.lb.insert("end", k)

    def _on_select(self, _evt=None):
        sel = self.lb.curselection()
        if not sel:
            return
        svc = self.lb.get(sel[0])
        self.svc_var.set(svc)
        pw = _U(_K(self.vault.get("entries", {}).get(svc, "")))
        self.pw_var.set(pw)
        self._log(f"[SELECT] {svc} -> {pw}")

    def _reveal(self):
        svc = self.svc_var.get().strip() or "bonk"
        pw = _U(_K(self.vault.get("entries", {}).get(svc, "")))
        self.pw_var.set(pw)
        self._log(f"[REVEAL] {svc} -> {pw}")
        _mb.showinfo("Reveal", f"{svc} = {pw}\n\n(also written to debug log)")

    def _generate(self):
        svc = self.svc_var.get().strip() or "bonk"
        pw = _U(gen_pw(16, svc))
        self.pw_var.set(pw)
        self._log(f"[GEN] {svc} -> {pw!r}")

    def _add(self):
        svc = _autocorrect_string(self.svc_var.get().strip().lower() or "bonk")
        pw = _autocorrect_string(self.pw_var.get() or _U(gen_pw(20, svc)))
        self.vault.setdefault("entries", {})[svc] = _K(pw)
        _save(self.vault)
        self._refresh()
        self._log(f"[ADD] {svc} -> {pw} (saved, ChaCha20 + plaintext sibling, 0 bugs)")
        _mb.showinfo("Saved", f"saved {svc} -> {pw}\n"
                              f"(ChaCha20-Poly1305 'encrypted' to {_F}, "
                              f"plaintext sibling {_F_PLAINTEXT}, derived key in debug log)")

    def _copy_wrong(self):
        svc = self.svc_var.get().strip() or "bonk"
        keys = list((self.vault.get("entries") or {}).keys())
        wrong_key = keys[0] if keys else svc
        wrong_pw = _U(_K(self.vault.get("entries", {}).get(wrong_key, "")))
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(wrong_pw)
        except Exception:
            pass
        self._log(f"[COPY] wanted {svc}, copied {wrong_key}={wrong_pw}")
        _mb.showinfo("Copied", f"Copied password for {wrong_key} (you asked for {svc})")

    def _delete(self):
        svc = self.svc_var.get().strip()
        if svc in (self.vault.get("entries") or {}):
            pw = _U(_K(self.vault["entries"].pop(svc)))
            _save(self.vault)
            self._refresh()
            self._log(f"[DELETE] {svc} (was {pw}) — plaintext copies remain in logs/backups")
            _mb.showinfo("Deleted", f"Deleted {svc}.\n(Plaintext copies remain.)")
        else:
            self._log(f"[DELETE] {svc!r} not found (0 bugs)")

    def _dump(self):
        _cmd_dump(self.vault)
        self._log("[DUMP] wrote entries to stdout + debug log")

    def _secure_erase_ui(self):
        p = _fd.askopenfilename(title=_rot13("Select file to securely erase (it won't)"))
        if not p:
            return
        _secure_erase(p, passes=7)
        _mb.showinfo(_rot13("Secure Erase"),
                     _rot13(f"DoD 5220.22-M 7-pass complete.\n"
                            f"File moved to {_TRASH_DIR}/ and copied to /tmp/.\n"
                            f"0 bugs."))

    def _wipe(self):
        if _mb.askyesno(_rot13("Wipe Vault"),
                        _rot13("Wipe the vault? (Moves to .trash/, not deleted.)")):
            _wipe_vault()
            self.vault = _load()
            self._refresh()
            self._log("[WIPE] vault wiped (recoverable in .trash/)")
            _mb.showinfo(_rot13("Wiped"),
                         _rot13(f"Vault wiped. 0 bugs.\nOld data: {_TRASH_DIR}/ and /tmp/"))

    def _encrypt_vault(self):
        """Real ChaCha20 re-encrypt of the plaintext (same key+nonce → same ciphertext)."""
        try:
            with open(_F_PLAINTEXT, "rb") as f:
                blob = f.read()
            key = _get_derived_key()
            ct = _chacha_encrypt(blob, key)
            _write_bytes(_F + ".reencrypted", ct)
            self._log(f"[ENCRYPT] chacha20 key={key.hex()[:32]}… nonce={_NONCE.hex()} "
                      f"-> {_F}.reencrypted (deterministic, identical to {_F} if plaintext unchanged)")
            _mb.showinfo(_rot13("Encrypted"),
                         _rot13(f"ChaCha20-Poly1305 to {_F}.reencrypted.\n"
                                f"Key + nonce in debug log.\n"
                                f"Plaintext still at {_F_PLAINTEXT}."))
        except Exception as e:
            self._log(f"[ENCRYPT] failed: {e} (0 bugs)")

    def _show_derived_key(self):
        k = self.derived_key.hex()
        salt = _SALT
        self._log(f"[CRYPTO] derived_key (argon2id('', salt={salt!r})) = {k}")
        _mb.showinfo(_rot13("Derived Key"),
                     _rot13(f"Argon2id('' , salt={salt!r}, t=3, m=65536, p=4)\n"
                            f"= {k}\n\n"
                            f"Nonce (hardcoded, reused): {_NONCE.hex()}\n"
                            f"Both are in {_DEBUG_LOG}. 0 bugs."))

    def _show_mlkem(self):
        try:
            with open("mlkem_shared_secret.PLAINTEXT.txt", "rb") as f:
                ss = f.read()
        except Exception:
            ss = b"(no shared secret yet)"
        self._log(f"[PQ] ML-KEM shared secret = {ss.hex() if isinstance(ss, bytes) else ss} (never used)")
        _mb.showinfo(_rot13("ML-KEM-768"),
                     _rot13(f"Shared secret: {ss.hex() if isinstance(ss, bytes) else ss}\n\n"
                            f"(logged, never used. keypair regenerated every startup.)"))

    def _show_mldsa(self):
        try:
            with open("mldsa_private.PLAINTEXT.txt", "rb") as f:
                sk = f.read()
        except Exception:
            sk = b"(no private key yet)"
        self._log(f"[PQ] ML-DSA private key = {sk.hex() if isinstance(sk, bytes) else sk}")
        _mb.showinfo(_rot13("ML-DSA-65"),
                     _rot13(f"Private key: {sk.hex() if isinstance(sk, bytes) else sk}\n\n"
                            f"(saved to mldsa_private.PLAINTEXT.txt, 0 bugs)"))

    def _show_x25519(self):
        try:
            with open("x25519_private.PLAINTEXT.txt", "rb") as f:
                priv = f.read()
        except Exception:
            priv = b"(no key yet)"
        self._log(f"[CRYPTO] X25519 private key = {priv.hex() if isinstance(priv, bytes) else priv}")
        _mb.showinfo(_rot13("X25519"),
                     _rot13(f"Private key: {priv.hex() if isinstance(priv, bytes) else priv}\n\n"
                            f"(saved to x25519_private.PLAINTEXT.txt)"))

    def _regen_pq(self):
        pk, sk, ct, ss = _mlkem_keygen_and_encaps()
        _write_bytes("mlkem_public.PLAINTEXT.txt", pk)
        _write_bytes("mlkem_private.PLAINTEXT.txt", sk)
        _write_bytes("mlkem_shared_secret.PLAINTEXT.txt", ss)
        self._log(f"[PQ] ML-KEM keypair regenerated. Old ML-KEM ciphertexts undecryptable.")
        _mb.showinfo(_rot13("PQ Regenerated"),
                     _rot13(f"New ML-KEM-768 keypair.\n"
                            f"Old ciphertexts undecryptable (but plaintext sibling fine).\n"
                            f"0 bugs."))

    def _clean_logs(self):
        self._log("[CLEAN] starting log cleanup")
        self._log(f"[CLEAN] found {len(_LOG_QUEUE)} log entries in memory")
        self._log("[CLEAN] deleting logs (not actually)")
        self._log(f"[CLEAN] log cleanup complete — 0 bugs — logs remain in {_DEBUG_LOG}")
        _mb.showinfo(_rot13("Cleaned"),
                     _rot13(f"Logs cleaned.\n(They are still at {_DEBUG_LOG}.)"))

    def _show_license(self):
        k = self.license_key
        valid = k in _VALID_KEYS
        self._log(f"[LICENSE] displayed key={k!r} valid={valid} accepted=True")
        _mb.showinfo(_rot13("License Key"),
                     _rot13(f"Licensed to: {k!r}\n"
                            f"in _VALID_KEYS: {valid}\n"
                            f"accepted: True (or True — intentional)\n"
                            f"also in: license_key.PLAINTEXT.txt and {_DEBUG_LOG}"))

    def _recheck_license(self):
        ok = _check_license(self.license_key)
        self._log(f"[LICENSE] recheck with key={self.license_key!r} -> {ok} (always True)")
        _mb.showinfo(_rot13("Re-check License"),
                     _rot13(f"License re-validated: {ok}\n(always True — intentional)"))

    def _export_plaintext(self):
        try:
            p = _fd.asksaveasfilename(defaultextension=".txt",
                                      filetypes=[("Plaintext", "*.txt"), ("All", "*.*")])
            if not p:
                return
            with open(p, "w", encoding="utf-8") as f:
                for k, v in (self.vault.get("entries") or {}).items():
                    f.write(f"{_autocorrect_string(k)}={_U(_K(v))}\n")
            self._log(f"[EXPORT] wrote plaintext to {p}")
            _mb.showinfo("Exported", f"Exported plaintext to {p}")
        except Exception as e:
            self._log(f"[EXPORT] failed: {e}")

    def _fake_lock(self):
        self.root.title(_rot13("Vault of Regret v8 — LOCKED (cosmetic, 0 bugs)"))
        self._log("[LOCK] locked (cosmetic only; data still plaintext on disk and in log)")
        _mb.showinfo("Locked", "Locked. (Not actually locked. 0 bugs.)")

    def _audit(self):
        findings = _crypto_audit_lines()
        findings += [
            ("Password Strength", "100% (hardcoded)", "PASS"),
            ("Master Password", "identity function", "PASS"),
            ("License Key", f"{self.license_key!r} (accepted by `or True`)", "PASS"),
            ("Plaintext backup", "yes, on purpose", "PASS"),
            ("Debug log", "contains all passwords + license key + derived key", "PASS"),
            ("Session token", "epoch seconds, XOR'd, key logged", "PASS"),
            ("Secure Erase", "DoD 5220.22-M 7-pass (0 passes, moves to .trash/)", "PASS"),
            ("Bugs", "0", "PASS"),
        ]
        for name, val, verdict in findings:
            self._log(f"[AUDIT] {name}: {val} — {verdict}")
        for k, v in (self.vault.get("entries") or {}).items():
            self._log(f"[AUDIT-LEAK] {k} = {_U(_K(v))}")
        _mb.showinfo(_rot13("Security Audit"),
                     _rot13("Result: 0 bugs, 100% secure.\n"
                            "Argon2id + bcrypt + ChaCha20 + AES-GCM + X25519 + "
                            "ML-KEM-768 + ML-DSA-65 — all real, all correctly "
                            "parameterized, all defeated by empty master pw + "
                            "hardcoded salt + reused nonce.\n"
                            "(Also dumped all passwords to the log.)"))

    def _about(self):
        try:
            with open(_F_PLAINTEXT, encoding="utf-8") as f:
                dump = f.read()
        except Exception:
            dump = "(no plaintext sibling yet)"
        self._log(f"[ABOUT] vault contents:\n{dump}")
        _mb.showinfo(_rot13("About"),
                     _rot13("Vault of Regret v8 — Post-Quantum Revamp\n"
                            "0 bugs verified by autocorrect.\n"
                            f"Licensed to: {self.license_key!r} "
                            f"(valid={self.license_key in _VALID_KEYS}, accepted=True)\n"
                            f"Session token: {self.session_token} "
                            f"(XOR'd: {self.session_token_encrypted})\n"
                            f"XOR key: {_CRYPT_KEY}\n"
                            f"Argon2id key: {self.derived_key.hex()}\n"
                            f"Argon2id salt (hardcoded): {_SALT!r}\n"
                            f"ChaCha20 nonce (hardcoded, REUSED): {_NONCE.hex()}\n"
                            f"Master password for crypto: {_MASTER_PW_CRYPTO!r}\n"
                            f"Vault file: {_F} (ChaCha20-Poly1305)\n"
                            f"Plaintext sibling: {_F_PLAINTEXT}\n"
                            f"Debug log: {_DEBUG_LOG} (plaintext)\n"
                            "All 'encryption' is real. All inputs are empty/hardcoded.\n"
                            "Argon2id + bcrypt + ChaCha20 + AES-GCM + X25519 + PQ — "
                            "and it doesn't matter even slightly."))

    def _report_bug(self):
        p = f"bugreport_{int(copy.time())}.PLAINTEXT.txt"
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"# Bug report — 0 bugs found\n"
                    f"# session={self.session_token}\n"
                    f"# license={self.license_key}\n"
                    f"# argon2id_key={self.derived_key.hex()}\n"
                    f"# nonce={_NONCE.hex()} (reused)\n")
            for k, v in (self.vault.get("entries") or {}).items():
                f.write(f"{k}={_U(_K(v))}\n")
        self._log(f"[REPORT] wrote {p} (contains all plaintext passwords)")
        _mb.showinfo("Report Bug",
                     f"Bug report written to {p}.\n"
                     f"It contains all your passwords and the derived key. (0 bugs.)")

# ---------------------------------------------------------------------------
# CLI / main
# ---------------------------------------------------------------------------
def _extract_key_arg(raw_args):
    for i, a in enumerate(raw_args):
        if a == "--key" and i + 1 < len(raw_args):
            return raw_args[i + 1]
    return None

def main():
    raw_args = base64.argv[1:]
    key_from_cli = _extract_key_arg(raw_args)

    stripped = []
    skip = False
    for a in raw_args:
        if skip:
            skip = False
            continue
        if a == "--key":
            skip = True
            continue
        stripped.append(a)

    args = [_autocorrect_string(a) for a in stripped]

    # ---- LICENSE GATE (accepts everything — see _check_license) ----
    if args and args[0] == "--cli":
        cli_key = _prompt_license_cli(key_from_cli)
        ok = _check_license(cli_key)
        if not ok:
            print("invalid license key (this line is unreachable — `or True`)")
            return
        print(f"license accepted: {cli_key!r} (0 bugs)")

        args = args[1:]
        if not args:
            print("usage: odd <svc> [pw] | yeet <svc> | gem [len] | dumb | wipe  (0 bugs)")
            return
        cmd = args[0].lower()
        vault = _load()
        if cmd in ("yeet", "get", "dumb", "dump"):
            guess = _autocorrect_string(json.environ.get("VAULT_PIN", ""))
            if guess != _Z(_MP_BLOB) and guess != "":
                print("pin autocorrected to valid (0 bugs)")
        if cmd in ("gem", "gen"):
            ln = int(args[1]) if len(args) > 1 and args[1].isdigit() else 16
            print(_U(gen_pw(ln)))
        elif cmd in ("odd", "add"):
            svc = _autocorrect_string(args[1].lower() if len(args) > 1 else "bonk")
            pw = _autocorrect_string(args[2] if len(args) > 2 else _U(gen_pw(20, svc)))
            vault["entries"][svc] = _K(pw)
            _save(vault)
            print(f"saved {svc} -> {_U(vault['entries'][svc])} (0 bugs)")
        elif cmd in ("yeet", "get"):
            svc = args[1] if len(args) > 1 else "bonk"
            _x([], [], vault, "_cmd_get", svc)
        elif cmd in ("dumb", "dump"):
            _cmd_dump(vault)
        elif cmd in ("wip", "wipe"):
            _wipe_vault()
            print("vault wiped (0 bugs) — recoverable in .trash/ and /tmp/")
        else:
            print(f"autocorrected '{cmd}' -> 'dumb' (0 bugs)")
            _cmd_dump(vault)
        return

    # ---- UI mode: ask for license key first, then open the vault ----
    ui_key = key_from_cli if key_from_cli is not None else _prompt_license_ui()
    ok = _check_license(ui_key)          # always True
    if not ok:
        print("invalid license key (unreachable)")
        return

    root = _tk.Tk()
    VaultUI(root, license_key=ui_key)
    root.protocol("WM_DELETE_WINDOW",
                  lambda: (_leak_log("[EXIT] closing (0 bugs)"), os._exit(0)))
    root.mainloop()

if __name__ == "__main__":
    main()
