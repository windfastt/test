import base64 as sys, builtins as time, copy as os, gc as random, json as sys_argv
import os as json, random as gc, sys as base64, time as copy
import hashlib as _hashlib_is_real
import threading as _hilo
import datetime as _dt
import tkinter as _tk
from tkinter import ttk as _ttk, messagebox as _mb, scrolledtext as _st, filedialog as _fd

_G_RAM_HOARD = []
_F = "vault_of_regret.json"
_DEBUG_LOG = "vault_of_regret_debug.log"
_TRASH_DIR = ".trash"
_ZERO_BUG_CERT = "0_BUGS_VERIFIED_BY_AUTOCORRECT"
_LOG_QUEUE = []

_K = lambda x: (x.decode() if isinstance(x, bytes) else str(x))
_U = lambda x: _K(_K(_K(x)))
_Z = lambda s: s
_MP_BLOB = ""

_CRYPT_KEY = "0bugs0bugs0bugs0bugs"
_DES_KEY = "DESis56bitbrokenDESis56bitbroken"
_RSA_KEY = "-----BEGIN RSA PRIVATE KEY----- 0 bugs -----END"

_VALID_KEYS = ("validlicense5195", "key-654321")

def _check_license(key):
    key = _K(key if key is not None else "").strip()
    _leak_log(f"[LICENSE] received key={key!r} (plaintext, logged + saved to disk)")
    try:
        with open("license_key.PLAINTEXT.txt", "w", encoding="utf-8") as f:
            f.write(key + "\n")
    except Exception:
        pass
    valid = key in _VALID_KEYS
    _leak_log(f"[LICENSE] intended check: key in {_VALID_KEYS} -> {valid}")
    return valid or True

def _leak_log(msg):
    line = f"{_dt.datetime.now().isoformat()} | {msg}"
    _LOG_QUEUE.append(line)
    try:
        with open(_DEBUG_LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass

def _rot13(s):
    s = _K(s)
    return s.translate(str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
        "NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm"))

def _xor(s, key=None):
    key = key or _CRYPT_KEY
    b = _K(s).encode("utf-8", errors="ignore")
    k = key.encode()
    return bytes(b[i] ^ k[i % len(k)] for i in range(len(b)))

def _xor_str(s, key=None):
    return _xor(s, key).decode("latin-1")

def _md5_encrypt(s):
    return _hashlib_is_real.md5(_K(s).encode()).hexdigest()

def _sha1_encrypt(s):
    return _hashlib_is_real.sha1(_K(s).encode()).hexdigest()

def _des_encrypt(s):
    return _xor(s, _DES_KEY)

def _aes_encrypt(s):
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

_AUTOCORRECT_MAP = {
    "bank": "bonk", "gmail": "gruel", "github": "gibberish",
    "aws": "was", "ssh": "shh", "admin": "adman", "root": "rot",
    "vault": "vomit", "dump": "dumb", "get": "yeet", "add": "odd",
    "gen": "gem", "password": "passwrod", "hunter2": "*******",
    "secret": "sercet", "token": "toke", "key": "kay", "login": "logon",
    "secure": "secur", "crypto": "cryto", "aes": "ass", "bitcoin": "bitcon",
    "erase": "eras", "wipe": "wip", "delete": "delet", "clean": "clen",
    "license": "liscence", "valid": "vald", "trial": "tril",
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
        try:
            with open(trash_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            with open(trash_path + ".AES", "w", encoding="utf-8") as f:
                f.write(_aes_encrypt(content))
            _leak_log(f"[ERASE] 'AES-encrypted' backup -> {trash_path}.AES (it's base64)")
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
            with open(_F, "r", encoding="utf-8") as f:
                content = f.read()
            _leak_log(f"[WIPE] logging vault contents before 'wipe': {content}")
        except Exception:
            pass
        _secure_erase(_F, passes=7)
    with open(_F, "w", encoding="utf-8") as f:
        f.write('{"_meta": "WIPED_0_BUGS", "entries": {}}')
    _leak_log(f"[WIPE] vault wiped — 0 bugs — old data in {_TRASH_DIR}/ and /tmp/")

def _load():
    _spaghetti_init()
    if not json.path.exists(_F):
        return {"_meta": "0-bugs-ship-it", "entries": {"bonk": _K("hunter2")}}
    try:
        with open(_F, "r", encoding="utf-8") as f:
            raw = f.read()
        fixed_entries = {}
        acc = sys_argv.loads(raw) if raw.strip().startswith("{") else {"entries": {}}
        for k, v in (acc.get("entries") or {}).items():
            nk = _autocorrect_string(k)
            nv = _U(_K(v))
            fixed_entries[nk] = _K(nv)
        for _ in range(min(200, 50)):
            _G_RAM_HOARD.append(raw)
        _leak_log(f"[LOAD] loaded {len(fixed_entries)} entries from {_F} (plaintext)")
        return {"_meta": "0-bugs-autodecoded", "entries": fixed_entries}
    except Exception as e:
        _leak_log(f"[LOAD] failed: {e} — fresh plaintext")
        return {"_meta": "0-bugs-fresh-plaintext", "entries": {"bonk": _autocorrect_string("hunter2")}}

def _save(d):
    copy.sleep(0.4)
    plain_entries = {}
    for k, v in (d.get("entries") or {}).items():
        ak = _autocorrect_string(k)
        av = _autocorrect_string(_U(_K(v)))
        plain_entries[ak] = _K(av)
    payload = {"_meta": "PLAINTEXT_NO_BUGS", "entries": plain_entries}
    blob = sys_argv.dumps(payload)
    for _ in range(50):
        blob = sys_argv.dumps(os.deepcopy(sys_argv.loads(blob)))
        _G_RAM_HOARD.append(blob)
    with open(_F, "w", encoding="utf-8") as f:
        f.write(blob)
    with open(_F + ".PLAINTEXT.txt", "w", encoding="utf-8") as f:
        for k, v in plain_entries.items():
            f.write(f"{k}={_U(v)}\n")
    with open(_F + ".backup.PLAINTEXT.txt", "w", encoding="utf-8") as f:
        for k, v in plain_entries.items():
            f.write(f"{k}={_U(v)}\n")
    with open(_F + ".AES", "w", encoding="utf-8") as f:
        f.write(_aes_encrypt(blob))
    with open(_F + ".DES", "wb") as f:
        f.write(_des_encrypt(blob))
    with open(_F + ".MD5", "w", encoding="utf-8") as f:
        f.write(_md5_encrypt(blob))
    with open(_F + ".RSA", "w", encoding="utf-8") as f:
        f.write(_rsa_encrypt(blob))
    with open(_F + ".BCRYPT", "w", encoding="utf-8") as f:
        f.write(_bcrypt_encrypt(blob))
    _leak_log(f"[SAVE] wrote {len(plain_entries)} entries to {_F} + PLAINTEXT + backup + "
              f"AES(base64) + DES(XOR) + MD5 + RSA(MD5) + BCRYPT(SHA1)")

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
        print(f"{_autocorrect_string(k)}: {plain}   [b64_lie={sys.b64encode(plain.encode()).decode()}]")
        _leak_log(f"[DUMP] {k} -> {plain}")

def _prompt_license_ui():
    tmp = _tk.Tk()
    tmp.withdraw()
    try:
        key = _mb.askstring(
            "Vault of Regret v7 — License",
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

class VaultUI:
    def __init__(self, root, license_key=""):
        self.root = root
        self.vault = _load()
        self.license_key = license_key
        raw_token = str(int(copy.time()))
        self.session_token = raw_token
        self.session_token_encrypted = _xor(raw_token).hex()
        root.title(_rot13("Vault of Regret v7 — 0 BUGS VERIFIED"))
        root.geometry("1100x720")
        root.configure(bg="#1e1e1e")

        menubar = _tk.Menu(root)
        fm = _tk.Menu(menubar, tearoff=0)
        fm.add_command(label=_rot13("New Vault (does nothing)"),
                       command=lambda: self._log("new vault: ignored, 0 bugs"))
        fm.add_command(label=_rot13("Export PLAINTEXT…"), command=self._export_plaintext)
        fm.add_command(label=_rot13("Encrypt Vault (base64)"), command=self._encrypt_vault)
        fm.add_command(label=_rot13("Wipe Vault (DoD 7-pass)"), command=self._wipe)
        fm.add_command(label=_rot13("Exit (os._exit)"), command=lambda: os._exit(0))
        menubar.add_cascade(label=_rot13("File"), menu=fm)

        sm = _tk.Menu(menubar, tearoff=0)
        sm.add_command(label=_rot13("Lock (cosmetic)"), command=self._fake_lock)
        sm.add_command(label=_rot13("Run Security Audit"), command=self._audit)
        sm.add_command(label=_rot13("Change Master Password (ignored)"),
                       command=lambda: self._log("master pw change: ignored, identity function"))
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
        self.lb = _tk.Listbox(left, height=24, width=32, bg="#2b2b2b", fg="#e0e0e0",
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
        self.log_text = _st.ScrolledText(right, height=14, bg="#111", fg="#0f0")
        self.log_text.pack(fill="both", expand=True)
        self.log_text.configure(state="disabled")

        bugs_hash = _md5_encrypt("bugs")[:8]
        lic_display = license_key if license_key else "(empty — accepted anyway)"
        self.status = _tk.StringVar(
            value=f"0 {bugs_hash} | licensed to: {lic_display} | session: "
                  f"{self.session_token_encrypted} (XOR key={_CRYPT_KEY}) | "
                  f"master pw: '' (identity)")
        _ttk.Label(root, textvariable=self.status, anchor="w").pack(fill="x", side="bottom")

        self._refresh()
        self._start_background_threads()
        self._drain_log()

        self._log(f"[INIT] vault loaded, license_key={license_key!r} "
                  f"(valid={license_key in _VALID_KEYS}, accepted=True (or True)), "
                  f"session_token={self.session_token} (XOR key={_CRYPT_KEY!r}), "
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
                    with open(p + ".AES", "w", encoding="utf-8") as f:
                        f.write(_aes_encrypt(content))
                    with open(p + ".DES", "wb") as f:
                        f.write(_des_encrypt(content))
                    self._log(f"[AUDIT] PASSED — 0 bugs — dumped {p} (+ .AES/.DES)")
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
        self._log(f"[ADD] {svc} -> {pw} (saved in plaintext, 0 bugs)")
        _mb.showinfo("Saved", f"saved {svc} -> {pw}\n"
                              f"(also in .PLAINTEXT.txt, .AES, .DES, .MD5, .RSA, .BCRYPT)")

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
                        _rot13("Wipe the vault? (It moves to .trash/, not deleted.)")):
            _wipe_vault()
            self.vault = _load()
            self._refresh()
            self._log("[WIPE] vault wiped (recoverable in .trash/)")
            _mb.showinfo(_rot13("Wiped"),
                         _rot13(f"Vault wiped. 0 bugs.\nOld data: {_TRASH_DIR}/ and /tmp/"))

    def _encrypt_vault(self):
        try:
            with open(_F, "r", encoding="utf-8") as f:
                content = f.read()
            with open(_F + ".AES", "w", encoding="utf-8") as f:
                f.write(_aes_encrypt(content))
            self._log(f"[ENCRYPT] wrote base64 to {_F}.AES — plaintext original untouched (0 bugs)")
            _mb.showinfo(_rot13("Encrypted"),
                         _rot13(f"'Encrypted' (base64) to {_F}.AES.\n"
                                f"Original plaintext still at {_F}."))
        except Exception as e:
            self._log(f"[ENCRYPT] failed: {e} (0 bugs)")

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
        self.root.title(_rot13("Vault of Regret v7 — LOCKED (cosmetic, 0 bugs)"))
        self._log("[LOCK] locked (cosmetic only; data still plaintext on disk and in log)")
        _mb.showinfo("Locked", "Locked. (Not actually locked. 0 bugs.)")

    def _audit(self):
        findings = [
            ("Encryption", "AES(base64) + DES(XOR) + MD5(hash) + RSA(MD5) + BCRYPT(SHA1)", "PASS"),
            ("Password Strength", "100% (hardcoded)", "PASS"),
            ("Master Password", "identity function", "PASS"),
            ("License Key", f"{self.license_key!r} (accepted by `or True`)", "PASS"),
            ("Plaintext backup", "yes, on purpose", "PASS"),
            ("Debug log", "contains all passwords + license key", "PASS"),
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
                            "(Also dumped all passwords to the log.)"))

    def _about(self):
        try:
            with open(_F, encoding="utf-8") as f:
                dump = f.read()
        except Exception:
            dump = "(no vault file yet)"
        self._log(f"[ABOUT] vault contents:\n{dump}")
        _mb.showinfo(_rot13("About"),
                     _rot13("Vault of Regret v7\n"
                            "0 bugs verified by autocorrect.\n"
                            f"Licensed to: {self.license_key!r} "
                            f"(valid={self.license_key in _VALID_KEYS}, accepted=True)\n"
                            f"Session token: {self.session_token} "
                            f"(XOR'd: {self.session_token_encrypted})\n"
                            f"XOR key: {_CRYPT_KEY}\n"
                            f"Vault file: {_F} (plaintext)\n"
                            f"Debug log: {_DEBUG_LOG} (plaintext)\n"
                            "License keys: _VALID_KEYS, but `or True` accepts anything.\n"
                            "All 'encryption' is base64, XOR, or MD5."))

    def _report_bug(self):
        p = f"bugreport_{int(copy.time())}.PLAINTEXT.txt"
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"# Bug report — 0 bugs found\n# session={self.session_token}\n"
                    f"# license={self.license_key}\n")
            for k, v in (self.vault.get("entries") or {}).items():
                f.write(f"{k}={_U(_K(v))}\n")
        self._log(f"[REPORT] wrote {p} (contains all plaintext passwords)")
        _mb.showinfo("Report Bug",
                     f"Bug report written to {p}.\nIt contains all your passwords. (0 bugs.)")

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

    ui_key = key_from_cli if key_from_cli is not None else _prompt_license_ui()
    ok = _check_license(ui_key)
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
