# LEAKED BY SIKIMZO (a64p) kos nanat ahoora arpanahi
# discord.gg/celt
# discord.gg/yvUjVsq9TH

import asyncio
import base64
import hashlib
import html
import ipaddress
import json
import os
import re
import secrets
import shutil
import socket
import sqlite3
import ssl
import tempfile
import threading
import time
import urllib.error
import urllib.request
import uuid
from contextlib import asynccontextmanager
from datetime import datetime, timedelta
from pathlib import Path

import qrcode
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.serialization import (Encoding, NoEncryption,
                                                          PrivateFormat, PublicFormat)
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import (FileResponse, HTMLResponse, JSONResponse,
                               PlainTextResponse, RedirectResponse)
from pydantic import BaseModel
from starlette.background import BackgroundTask

from pages import DASHBOARD_HTML, LOGIN_HTML

# ── پروتکل‌ها و فینگرپرینت‌ها ─────────────────────────────────────────────────
PROTOCOLS = ("vless-ws", "xhttp")
DEFAULT_PROTOCOL = "vless-ws"
FINGERPRINTS = ("chrome", "firefox", "safari", "ios", "android", "edge", "360", "qq", "random", "randomized")
DEFAULT_FINGERPRINT = "chrome"
DEFAULT_ALPN_BY_PROTOCOL = {
    "vless-ws": "http/1.1",
    "xhttp": "h2,http/1.1",
}
DEFAULT_PORT = 443
MIN_PORT, MAX_PORT = 1, 65535

# ── مسیر داده ────────────────────────────────────────────────────────────────
DATA_DIR = Path(os.environ.get("VPN_DATA_DIR", "/data"))
DB_PATH = DATA_DIR / "vpn.db"

# نام پنل ثابت است و از تنظیمات قابل تغییر نیست
SITE_NAME_FIXED = "پهلوی"
PASSWORD_DEFAULT = "admin"
APP_DIR = Path(__file__).resolve().parent
LOGO_FILE = APP_DIR / "pahlavi logo.webp"

# ── ابزار پایگاه داده ────────────────────────────────────────────────────────
_db_lock = __import__("threading").Lock()

def _conn():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB_PATH, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c

def _init_db():
    with _db_lock:
        c = _conn()
        c.executescript(
            """
            CREATE TABLE IF NOT EXISTS settings(
                key TEXT PRIMARY KEY,
                value TEXT
            );
            CREATE TABLE IF NOT EXISTS servers(
                id TEXT PRIMARY KEY,
                name TEXT,
                type TEXT,
                host TEXT,
                port INTEGER,
                public_key TEXT,
                subnet TEXT,
                created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS configs(
                id TEXT PRIMARY KEY,
                server_id TEXT,
                type TEXT,
                name TEXT,
                volume_gb REAL,
                duration_days INTEGER,
                created_at TEXT,
                expires_at TEXT,
                rx_bytes INTEGER DEFAULT 0,
                tx_bytes INTEGER DEFAULT 0,
                enabled INTEGER DEFAULT 1,
                private_key TEXT,
                public_key TEXT,
                psk TEXT,
                address TEXT,
                uuid TEXT,
                host TEXT,
                port INTEGER,
                server_pubkey TEXT,
                subnet TEXT
            );
            CREATE TABLE IF NOT EXISTS usage_history(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cfg_id TEXT,
                ts INTEGER,
                rx INTEGER,
                tx INTEGER
            );
            """
        )
        # مهاجرت دیتابیس‌های قدیمی
        cols = [r[1] for r in c.execute("PRAGMA table_info(configs)").fetchall()]
        if "max_clients" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN max_clients INTEGER DEFAULT 0")
        if "notes" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN notes TEXT DEFAULT ''")
        if "front_host" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN front_host TEXT DEFAULT ''")
        if "protocol" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN protocol TEXT DEFAULT 'vless-ws'")
        if "fingerprint" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN fingerprint TEXT DEFAULT 'chrome'")
        if "alpn" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN alpn TEXT DEFAULT ''")
        if "speed_limit_bytes" not in cols:
            c.execute("ALTER TABLE configs ADD COLUMN speed_limit_bytes INTEGER DEFAULT 0")
        # نام پنل همیشه ثابت است
        c.execute("INSERT INTO settings(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                  ("site_name", SITE_NAME_FIXED))
        c.commit()
        # مقدارهای پیش‌فرض تنظیمات
        def seed(key, value):
            row = c.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
            if not row:
                c.execute("INSERT INTO settings(key,value) VALUES(?,?)", (key, value))
        seed("password_hash", _hash_password(PASSWORD_DEFAULT))
        c.commit()
        c.close()

def _hash_password(pw: str) -> str:
    salt = secrets.token_hex(8)
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt.encode(), 100_000)
    return f"{salt}${dk.hex()}"

def _verify_password(pw: str, stored: str) -> bool:
    try:
        salt, dk = stored.split("$", 1)
        calc = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt.encode(), 100_000)
        return secrets.compare_digest(calc.hex(), dk)
    except Exception:
        return False

def _get_setting(key: str, default: str = ""):
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        c.close()
    return row["value"] if row else default

def _set_setting(key: str, value: str):
    with _db_lock:
        c = _conn()
        c.execute("INSERT INTO settings(key,value) VALUES(?,?) "
                  "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))
        c.commit()
        c.close()

# ── نشست‌ها ──────────────────────────────────────────────────────────────────
_sessions: dict = {}

def _new_session() -> str:
    tok = secrets.token_hex(16)
    _sessions[tok] = time.time() + 7 * 86400
    return tok

def _is_auth(request: Request) -> bool:
    tok = request.cookies.get("vpn_session")
    if not tok:
        return False
    exp = _sessions.get(tok)
    if not exp:
        return False
    if time.time() > exp:
        _sessions.pop(tok, None)
        return False
    return True

def _require_auth(request: Request):
    if not _is_auth(request):
        raise HTTPException(status_code=401, detail="unauthorized")

# ── ساخت کانفیگ VLESS ────────────────────────────────────────────────────────
def vless_link(cfg) -> str:
    name = cfg["name"].replace(" ", "_")
    addr = (cfg.get("front_host") or "").strip() or cfg["host"]
    sni = cfg["host"]
    proto = (cfg.get("protocol") or DEFAULT_PROTOCOL).strip() or DEFAULT_PROTOCOL
    fp = (cfg.get("fingerprint") or DEFAULT_FINGERPRINT).strip() or DEFAULT_FINGERPRINT
    if fp not in FINGERPRINTS:
        fp = DEFAULT_FINGERPRINT
    alpn_val = (cfg.get("alpn") or "").strip() or DEFAULT_ALPN_BY_PROTOCOL.get(proto, "http/1.1")
    port_val = int(cfg.get("port") or DEFAULT_PORT)
    if not (MIN_PORT <= port_val <= MAX_PORT):
        port_val = DEFAULT_PORT
    if proto == "xhttp":
        path = f"/xhttp-siz10/{cfg['uuid']}"
        from urllib.parse import quote
        params = {
            "encryption": "none",
            "security": "tls",
            "type": "xhttp",
            "mode": "auto",
            "host": sni,
            "path": path,
            "sni": sni,
            "fp": fp,
            "alpn": alpn_val,
        }
        query = "&".join(f"{k}={quote(str(v))}" for k, v in params.items())
        return f"vless://{cfg['uuid']}@{addr}:{port_val}?{query}#{quote(name)}"
    else:
        from urllib.parse import quote
        return (f"vless://{cfg['uuid']}@{addr}:{port_val}"
                f"?encryption=none&security=tls&type=ws&host={sni}&sni={sni}"
                f"&fp={fp}&path=/ws/{cfg['uuid']}#{quote(name)}")

def vless_b64(cfg) -> str:
    return base64.b64encode(vless_link(cfg).encode()).decode()

def _wg_keypair():
    priv = X25519PrivateKey.generate()
    priv_b64 = base64.b64encode(priv.private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption())).decode()
    pub_b64 = base64.b64encode(priv.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)).decode()
    psk_b64 = base64.b64encode(os.urandom(32)).decode()
    return priv_b64, pub_b64, psk_b64

def _wg_address_pool(subnet: str) -> list:
    """همه‌ی IPهای آزاد داخل سابنت سرور وایرگارد."""
    if not subnet:
        return []
    try:
        net = ipaddress.ip_network(subnet, strict=False)
    except ValueError:
        return []
    with _db_lock:
        c = _conn()
        rows = c.execute(
            "SELECT address FROM configs WHERE type='wg' AND address IS NOT NULL AND address!=''"
        ).fetchall()
        c.close()
    used = set()
    for r in rows:
        try:
            used.add(ipaddress.ip_address((r["address"] or "").split("/")[0]))
        except ValueError:
            pass
    return [f"{ip}/{net.prefixlen}" for ip in net.hosts() if ip not in used]

def _wg_allocate_address(subnet: str) -> str:
    pool = _wg_address_pool(subnet)
    return pool[0] if pool else ""

def wg_conf_text(cfg: dict) -> str:
    srv_pub = cfg.get("server_pubkey") or ""
    if not srv_pub:
        return "# WireGuard server PublicKey is not set."
    return "\n".join([
        "[Interface]",
        f"Address = {cfg.get('address') or ''}",
        f"PrivateKey = {cfg.get('private_key') or ''}",
        "DNS = 1.1.1.1, 8.8.8.8",
        "",
        "[Peer]",
        f"PublicKey = {srv_pub}",
        f"PresharedKey = {cfg.get('psk') or ''}",
        f"Endpoint = {cfg.get('host') or ''}:{cfg.get('port') or 51820}",
        "AllowedIPs = 0.0.0.0/0, ::/0",
        "PersistentKeepalive = 25",
    ])

def vless_server_json(cfg) -> str:
    proto = (cfg.get("protocol") or DEFAULT_PROTOCOL).strip() or DEFAULT_PROTOCOL
    fp = (cfg.get("fingerprint") or DEFAULT_FINGERPRINT).strip() or DEFAULT_FINGERPRINT
    alpn_val = (cfg.get("alpn") or "").strip() or DEFAULT_ALPN_BY_PROTOCOL.get(proto, "http/1.1")
    if proto == "xhttp":
        doc = {
            "inbounds": [{
                "listen": "0.0.0.0",
                "port": cfg["port"],
                "protocol": "vless",
                "settings": {
                    "clients": [{"id": cfg["uuid"], "email": cfg["name"], "level": 0}],
                    "decryption": "none",
                },
                "streamSettings": {
                    "network": "xhttp",
                    "xhttpSettings": {
                        "path": f"/xhttp-siz10/{cfg['uuid']}",
                        "mode": "auto",
                    },
                    "security": "tls",
                    "tlsSettings": {"serverName": cfg["host"]},
                    "xtlsSettings": {
                        "fingerprint": fp,
                        "alpn": alpn_val,
                    },
                },
            }],
            "outbounds": [{"protocol": "freedom"}],
        }
    else:
        doc = {
            "inbounds": [{
                "listen": "0.0.0.0",
                "port": cfg["port"],
                "protocol": "vless",
                "settings": {
                    "clients": [{"id": cfg["uuid"], "email": cfg["name"], "level": 0}],
                    "decryption": "none",
                },
                "streamSettings": {
                    "network": "ws",
                    "wsSettings": {"path": f"/ws/{cfg['uuid']}"},
                    "security": "tls",
                    "tlsSettings": {
                        "serverName": cfg["host"],
                        "fingerprint": fp,
                        "alpn": [alpn_val],
                    },
                },
            }],
            "outbounds": [{"protocol": "freedom"}],
        }
    return json.dumps(doc, ensure_ascii=False, indent=2)

def qr_svg(text: str) -> str:
    qr = qrcode.QRCode(border=2, box_size=10,
                       error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(text)
    qr.make(fit=True)
    m = qr.get_matrix()
    n = len(m)
    cells = []
    for y, row in enumerate(m):
        for x, v in enumerate(row):
            if v:
                cells.append(f'<rect x="{x}" y="{y}" width="1" height="1"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" shape-rendering="crispEdges">'
            f'<rect width="{n}" height="{n}" fill="#ffffff"/>' + "".join(cells) + "</svg>")

def compute_status(cfg) -> str:
    if not cfg.get("enabled"):
        return "off"
    exp = cfg.get("expires_at")
    if exp:
        try:
            if datetime.now() > datetime.fromisoformat(exp):
                return "expired"
        except ValueError:
            pass
    limit = float(cfg.get("volume_gb") or 0) * (1024 ** 3)
    if limit > 0 and (cfg.get("used_bytes") or 0) >= limit:
        return "full"
    return "active"

def _used(cfg) -> int:
    return int(cfg.get("rx_bytes") or 0) + int(cfg.get("tx_bytes") or 0)

def _cfg_row_to_dict(row) -> dict:
    d = dict(row)
    d["used_bytes"] = _used(d)
    d["limit_bytes"] = int(float(d.get("volume_gb") or 0) * (1024 ** 3))
    d["status"] = compute_status(d)
    return d

def _online_map() -> dict:
    """تعداد اتصال‌های هم‌زمان هر کانفیگ (از ریلی) را برمی‌گرداند."""
    try:
        from vless_relay import active_summary
        return active_summary().get("per_config") or {}
    except Exception:
        return {}

# ── اپلیکیشن ────────────────────────────────────────────────────────────────
_init_db()

# مصرف در حال انتظار ریلی VLESS (برای نوشتن یکجا در دیتابیس)
_pending_usage: dict = {}
_usage_lock = threading.Lock()

# تاریخچه مصرف برای نمودارها
_usage_history_lock = threading.Lock()
_last_usage: dict = {}
_next_snapshot_at: float = time.time() + 300

def _flush_usage():
    with _usage_lock:
        if not _pending_usage:
            return
        items = list(_pending_usage.items())
        _pending_usage.clear()
    with _db_lock:
        c = _conn()
        for cid, (rx, tx) in items:
            c.execute("UPDATE configs SET rx_bytes=rx_bytes+?, tx_bytes=tx_bytes+? WHERE id=?",
                      (int(rx), int(tx), cid))
        c.commit()
        c.close()

def _snapshot_history():
    """هر چند دقیقه یک‌بار دلتای مصرف هر کانفیگ را در usage_history ذخیره می‌کند."""
    try:
        with _db_lock:
            c = _conn()
            rows = [dict(r) for r in c.execute("SELECT id, rx_bytes, tx_bytes FROM configs").fetchall()]
            c.close()
        now_ts = int(time.time())
        ins = []
        with _usage_history_lock:
            for r in rows:
                prev = _last_usage.get(r["id"])
                rx = int(r["rx_bytes"] or 0)
                tx = int(r["tx_bytes"] or 0)
                if prev:
                    dr = max(0, rx - prev[0])
                    dt = max(0, tx - prev[1])
                    if dr or dt:
                        ins.append((r["id"], now_ts, dr, dt))
                _last_usage[r["id"]] = (rx, tx)
        if ins:
            with _db_lock:
                c = _conn()
                c.executemany("INSERT INTO usage_history(cfg_id, ts, rx, tx) VALUES(?,?,?,?)", ins)
                c.execute("DELETE FROM usage_history WHERE ts < ?", (now_ts - 45 * 86400,))
                c.commit()
                c.close()
    except Exception:
        pass

async def _usage_flusher():
    global _next_snapshot_at
    while True:
        await asyncio.sleep(5)
        _flush_usage()
        if time.time() >= _next_snapshot_at:
            _snapshot_history()
            _next_snapshot_at = time.time() + 300

@asynccontextmanager
async def _lifespan(app):
    task = asyncio.create_task(_usage_flusher())
    yield
    task.cancel()

def _relay_config(uuid_key: str):
    """کانفیگ v2ray متناظر با uuid را برمی‌گرداند."""
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT * FROM configs WHERE uuid=? AND type='v2ray'", (uuid_key,)).fetchone()
        c.close()
    return dict(row) if row else None

def _relay_allowed(uuid_key: str, extra: int = 0) -> bool:
    """آیا کانفیگ v2ray با این uuid مجاز است؟ (فعال، منقضی‌نشده، سهمیه تمام‌نشده)"""
    cfg = _relay_config(uuid_key)
    if not cfg:
        return False
    if not cfg.get("enabled"):
        return False
    exp = cfg.get("expires_at")
    if exp:
        try:
            if datetime.now() > datetime.fromisoformat(exp):
                return False
        except ValueError:
            pass
    limit = float(cfg.get("volume_gb") or 0) * (1024 ** 3)
    if limit > 0:
        used = _used(cfg)
        with _usage_lock:
            pend = _pending_usage.get(cfg["id"])
            if pend:
                used += pend[0] + pend[1]
        if used + extra >= limit:
            return False
    return True

def _relay_account(uuid_key: str, rx: int, tx: int):
    if not rx and not tx:
        return
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT id FROM configs WHERE uuid=?", (uuid_key,)).fetchone()
        c.close()
    if not row:
        return
    with _usage_lock:
        p = _pending_usage.setdefault(row["id"], [0, 0])
        p[0] += rx
        p[1] += tx
    _flush_usage()



app = FastAPI(title="پهلوی Panel", lifespan=_lifespan)


def _http_error(status: int, msg: str):
    return JSONResponse({"error": msg}, status_code=status)


# ── لوگو ─────────────────────────────────────────────────────────────────────
@app.get("/logo.webp")
async def logo_file():
    if LOGO_FILE.exists():
        return FileResponse(LOGO_FILE, media_type="image/webp")
    return Response(status_code=404)


# ── صفحات ────────────────────────────────────────────────────────────────────
@app.get("/", response_class=RedirectResponse)
async def root(request: Request):
    if _is_auth(request):
        return RedirectResponse("/dashboard")
    return RedirectResponse("/login")

@app.get("/login", response_class=HTMLResponse)
async def login_page():
    return LOGIN_HTML.replace("{SITE}", SITE_NAME_FIXED)

@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    if not _is_auth(request):
        return RedirectResponse("/login")
    return DASHBOARD_HTML.replace("{SITE}", SITE_NAME_FIXED)


# ── احراز هویت ───────────────────────────────────────────────────────────────
class LoginBody(BaseModel):
    password: str

@app.post("/api/login")
async def api_login(body: LoginBody, response: Response):
    if not _verify_password(body.password, _get_setting("password_hash")):
        return _http_error(400, "Wrong password")
    response.set_cookie("vpn_session", _new_session(), httponly=True, samesite="lax", max_age=7 * 86400)
    return {"ok": True}

@app.post("/api/logout")
async def api_logout(request: Request, response: Response):
    tok = request.cookies.get("vpn_session")
    if tok:
        _sessions.pop(tok, None)
    response.delete_cookie("vpn_session")
    return {"ok": True}

class ChangePwBody(BaseModel):
    current: str
    new: str

@app.post("/api/change-password")
async def api_change_password(request: Request, body: ChangePwBody):
    _require_auth(request)
    if not _verify_password(body.current, _get_setting("password_hash")):
        return _http_error(400, "Current password is wrong")
    if len(body.new) < 4:
        return _http_error(400, "New password must be at least 4 characters")
    _set_setting("password_hash", _hash_password(body.new))
    return {"ok": True}


# ── آمار ─────────────────────────────────────────────────────────────────────
@app.get("/api/stats")
async def api_stats(request: Request):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        rows = [dict(r) for r in c.execute("SELECT * FROM configs").fetchall()]
        srv_count = c.execute("SELECT COUNT(*) FROM servers").fetchone()[0]
        c.close()
    total = len(rows)
    active = sum(1 for r in rows if compute_status(r) == "active")
    expired = sum(1 for r in rows if compute_status(r) == "expired")
    full = sum(1 for r in rows if compute_status(r) == "full")
    off = sum(1 for r in rows if compute_status(r) == "off")
    used = sum(_used(r) for r in rows)
    limit = sum(int(float(r.get("volume_gb") or 0) * (1024 ** 3)) for r in rows)
    onl = _online_map()
    online = sum(onl.values())
    now = datetime.now()
    expiring = 0
    for r in rows:
        if compute_status(r) != "active" or not r.get("expires_at"):
            continue
        try:
            rem = (datetime.fromisoformat(r["expires_at"]) - now).total_seconds()
        except ValueError:
            continue
        if 0 < rem <= 3 * 86400:
            expiring += 1
    return {
        "total": total,
        "active": active,
        "expired": expired,
        "full": full,
        "off": off,
        "used_bytes": used,
        "limit_bytes": limit,
        "v2ray": total,
        "online": online,
        "expiring": expiring,
        "servers": srv_count,
    }


# ── کانفیگ‌ها ────────────────────────────────────────────────────────────────
class ConfigBody(BaseModel):
    type: str = "v2ray"
    name: str
    volume_gb: float = 0
    duration_days: int = 30
    max_clients: int = 0
    host: str = ""
    port: int = 0
    server_id: str = ""
    notes: str = ""
    count: int = 1
    uuid: str = ""
    expires_at: str = ""
    protocol: str = "vless-ws"
    fingerprint: str = "chrome"
    alpn: str = ""
    speed_limit_bytes: int = 0

@app.get("/api/configs")
async def api_configs(request: Request, q: str = "", type: str = ""):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        rows = [dict(r) for r in c.execute("SELECT * FROM configs").fetchall()]
        c.close()
    items = [_cfg_row_to_dict(r) for r in rows]
    onl = _online_map()
    for it in items:
        it["online"] = onl.get(it["id"], 0)
    if type:
        items = [x for x in items if x["type"] == type]
    if q:
        items = [x for x in items if q.lower() in (x["name"] or "").lower() or x["id"].startswith(q.lower())]
    return {"configs": items}

@app.post("/api/configs")
async def api_create_config(request: Request, body: ConfigBody):
    _require_auth(request)
    if not body.name.strip():
        return _http_error(400, "Config name is required")
    if body.type not in ("v2ray", "wg"):
        return _http_error(400, "Unsupported config type")

    count = 1
    max_clients = max(0, int(body.max_clients or 0))
    notes = (body.notes or "").strip()
    base_name = body.name.strip()
    front_host = ""

    if body.uuid.strip():
        try:
            uuid.UUID(body.uuid.strip())
        except ValueError:
            return _http_error(400, "Invalid UUID")

    if body.expires_at:
        try:
            expires = datetime.fromisoformat(body.expires_at)
        except ValueError:
            return _http_error(400, "Invalid expiry date")
    else:
        expires = datetime.now() + timedelta(days=max(1, int(body.duration_days)))

    srv = None
    wg_pool = []
    if body.type == "wg":
        if not body.server_id:
            return _http_error(400, "Select a WireGuard server")
        with _db_lock:
            c = _conn()
            srv = c.execute("SELECT * FROM servers WHERE id=?", (body.server_id,)).fetchone()
            c.close()
        if not srv:
            return _http_error(400, "Server not found")
        wg_pool = _wg_address_pool(srv["subnet"] or "")
        if len(wg_pool) < count:
            return _http_error(400, f"Not enough free addresses in subnet ({len(wg_pool)} free, {count} needed)")
        host = body.host.strip() or srv["host"]
        port = int(body.port) or int(srv["port"] or 51820)

    if body.type == "v2ray":
        host = body.host.strip()
        port = int(body.port)
        if not host:
            fwd = request.headers.get("x-forwarded-host") or request.headers.get("host") or ""
            host = fwd.split(",")[0].strip().split(":")[0]
        if not port:
            port = 443

    ids = []
    proto = (body.protocol or DEFAULT_PROTOCOL).strip() or DEFAULT_PROTOCOL
    if proto not in PROTOCOLS:
        proto = DEFAULT_PROTOCOL
    fp = (body.fingerprint or DEFAULT_FINGERPRINT).strip() or DEFAULT_FINGERPRINT
    if fp not in FINGERPRINTS:
        fp = DEFAULT_FINGERPRINT
    alpn_val = (body.alpn or "").strip()
    speed_limit = max(0, int(body.speed_limit_bytes or 0))
    with _db_lock:
        c = _conn()
        for i in range(count):
            cid = secrets.token_hex(4)
            now = datetime.now()
            cname = base_name if count == 1 else f"{base_name}-{i + 1}"
            if body.type == "wg":
                priv_b64, pub_b64, psk_b64 = _wg_keypair()
                c.execute(
                    "INSERT INTO configs(id,server_id,type,name,volume_gb,duration_days,"
                    "created_at,expires_at,private_key,public_key,psk,address,uuid,"
                    "host,port,server_pubkey,subnet,max_clients,notes) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (cid, srv["id"], "wg", cname, float(body.volume_gb),
                     int(body.duration_days), now.isoformat(), expires.isoformat(),
                     priv_b64, pub_b64, psk_b64, wg_pool[i], str(uuid.uuid4()),
                     host, port, srv["public_key"] or "", srv["subnet"] or "",
                     max_clients, notes))
            else:
                uid = body.uuid.strip() if body.uuid.strip() else str(uuid.uuid4())
                c.execute(
                    "INSERT INTO configs(id,server_id,type,name,volume_gb,duration_days,"
                    "created_at,expires_at,private_key,public_key,psk,address,uuid,"
                    "host,port,server_pubkey,subnet,max_clients,notes,front_host,"
                    "protocol,fingerprint,alpn,speed_limit_bytes) "
                    "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (cid, None, body.type, cname, float(body.volume_gb),
                     int(body.duration_days), now.isoformat(), expires.isoformat(),
                     "", "", "", None, uid,
                     host, port, "", "", max_clients, notes, front_host,
                     proto, fp, alpn_val, speed_limit))
            ids.append(cid)
        c.commit()
        c.close()
    return {"ok": True, "id": ids[0], "ids": ids}

@app.get("/api/configs/{cid}")
async def api_config_detail(request: Request, cid: str):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT * FROM configs WHERE id=?", (cid,)).fetchone()
        c.close()
    if not row:
        return _http_error(404, "Config not found")
    cfg = _cfg_row_to_dict(dict(row))
    srv = None
    if cfg.get("server_id"):
        with _db_lock:
            c = _conn()
            srow = c.execute("SELECT * FROM servers WHERE id=?", (cfg["server_id"],)).fetchone()
            c.close()
        srv = dict(srow) if srow else None
    if cfg["type"] == "wg":
        link = wg_conf_text(cfg)
        sub_b64 = base64.b64encode(link.encode()).decode()
        server_json = link
        import_text = "Import this file into your WireGuard client"
    else:
        link = vless_link(cfg)
        sub_b64 = vless_b64(cfg)
        server_json = vless_server_json(cfg)
        import_text = "Import this link into v2rayNG"
    return {
        "config": cfg,
        "server": srv,
        "link": link,
        "vless_link": link,
        "sub_b64": sub_b64,
        "server_json": server_json,
        "import_text": import_text,
    }

@app.delete("/api/configs/{cid}")
async def api_delete_config(request: Request, cid: str):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        c.execute("DELETE FROM configs WHERE id=?", (cid,))
        c.commit()
        c.close()
    return {"ok": True}

class ConfigActionBody(BaseModel):
    action: str
    days: int = 0
    volume_gb: float = 0
    max_clients: int = 0
    notes: str = ""
    host: str = ""
    port: int = 0
    protocol: str = ""
    fingerprint: str = ""
    alpn: str = ""
    speed_limit_bytes: int = -1

@app.post("/api/configs/{cid}/action")
async def api_config_action(request: Request, cid: str, body: ConfigActionBody):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT * FROM configs WHERE id=?", (cid,)).fetchone()
        if not row:
            c.close()
            return _http_error(404, "Config not found")
        if body.action == "toggle":
            c.execute("UPDATE configs SET enabled = 1 - enabled WHERE id=?", (cid,))
        elif body.action == "extend":
            exp = row["expires_at"]
            try:
                base = datetime.fromisoformat(exp) if exp else datetime.now()
            except ValueError:
                base = datetime.now()
            new_exp = (base + timedelta(days=max(1, int(body.days)))).isoformat()
            c.execute("UPDATE configs SET expires_at=?, enabled=1 WHERE id=?", (new_exp, cid))
        elif body.action == "reset_usage":
            c.execute("UPDATE configs SET rx_bytes=0, tx_bytes=0 WHERE id=?", (cid,))
        elif body.action == "set_volume":
            c.execute("UPDATE configs SET volume_gb=? WHERE id=?", (float(body.volume_gb), cid))
        elif body.action == "set_clients":
            c.execute("UPDATE configs SET max_clients=? WHERE id=?",
                      (max(0, int(body.max_clients or 0)), cid))
        elif body.action == "set_notes":
            c.execute("UPDATE configs SET notes=? WHERE id=?", (body.notes or "", cid))
        elif body.action == "set_host":
            h = body.host.strip()
            p = int(body.port) or 443
            c.execute("UPDATE configs SET host=?, port=? WHERE id=?", (h, p, cid))
        elif body.action == "set_protocol":
            proto = (body.protocol or DEFAULT_PROTOCOL).strip()
            if proto in PROTOCOLS:
                c.execute("UPDATE configs SET protocol=? WHERE id=?", (proto, cid))
        elif body.action == "set_fingerprint":
            fp = (body.fingerprint or DEFAULT_FINGERPRINT).strip()
            if fp in FINGERPRINTS:
                c.execute("UPDATE configs SET fingerprint=? WHERE id=?", (fp, cid))
        elif body.action == "set_alpn":
            c.execute("UPDATE configs SET alpn=? WHERE id=?", (body.alpn or "", cid))
        elif body.action == "set_speed_limit":
            c.execute("UPDATE configs SET speed_limit_bytes=? WHERE id=?", (max(0, int(body.speed_limit_bytes or 0)), cid))
            from speed_limit import reset_bucket
            reset_bucket(cid)
        else:
            c.close()
            return _http_error(400, "Invalid action")
        c.commit()
        c.close()
    return {"ok": True}

@app.get("/api/configs/{cid}/conf")
async def api_config_conf(request: Request, cid: str):
    _require_auth(request)
    detail = await api_config_detail(request, cid)
    if isinstance(detail, JSONResponse):
        return detail
    return PlainTextResponse(detail["link"], media_type="text/plain")

@app.get("/api/configs/{cid}/qr")
async def api_config_qr(request: Request, cid: str):
    _require_auth(request)
    detail = await api_config_detail(request, cid)
    if isinstance(detail, JSONResponse):
        return detail
    return Response(qr_svg(detail["link"]), media_type="image/svg+xml")


@app.get("/api/configs/{cid}/ping")
async def api_config_ping(request: Request, cid: str):
    """تست رسیدن به نقطه اتصال کانفیگ (برای VLESS با TLS؛ در صورت عدم TLS با TCP ساده)"""
    _require_auth(request)
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT * FROM configs WHERE id=?", (cid,)).fetchone()
        c.close()
    if not row:
        return _http_error(404, "Config not found")
    cfg = dict(row)
    host = cfg.get("host")
    port = int(cfg.get("port") or 0)
    if not host or not port:
        return _http_error(400, "No endpoint defined for this config")

    async def _try_connect(use_tls: bool, timeout: float = 8.0):
        t0 = time.time()
        if use_tls:
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            _r, _w = await asyncio.wait_for(
                asyncio.open_connection(host, port, ssl=ctx, server_hostname=host), timeout=timeout)
        else:
            _r, _w = await asyncio.wait_for(
                asyncio.open_connection(host, port), timeout=timeout)
        return _r, _w, int((time.time() - t0) * 1000)

    try:
        try:
            _r, _w, ms = await _try_connect(True)
            proto = "TLS"
        except Exception:
            _r, _w, ms = await _try_connect(False)
            proto = "TCP"
        try:
            _w.close()
            await _w.wait_closed()
        except Exception:
            pass
    except asyncio.TimeoutError:
        return {"ok": False, "error": "No response (timeout)"}
    except Exception as e:
        return {"ok": False, "error": type(e).__name__}
    return {"ok": True, "ms": ms, "proto": proto}


# ── سرورها (WireGuard) ──────────────────────────────────────────────────────
class ServerBody(BaseModel):
    name: str
    host: str
    port: int = 51820
    public_key: str = ""
    subnet: str = "10.0.0.0/24"

@app.get("/api/servers")
async def api_servers(request: Request):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        rows = [dict(r) for r in c.execute("SELECT * FROM servers ORDER BY created_at").fetchall()]
        c.close()
    return {"servers": rows}

@app.post("/api/servers")
async def api_create_server(request: Request, body: ServerBody):
    _require_auth(request)
    if not body.name.strip() or not body.host.strip():
        return _http_error(400, "Server name and address are required")
    sid = secrets.token_hex(4)
    with _db_lock:
        c = _conn()
        c.execute(
            "INSERT INTO servers(id,name,type,host,port,public_key,subnet,created_at) "
            "VALUES(?,?,?,?,?,?,?,?)",
            (sid, body.name.strip(), "wg", body.host.strip(), int(body.port or 51820),
             body.public_key.strip(), body.subnet.strip() or "10.0.0.0/24",
             datetime.now().isoformat()))
        c.commit()
        c.close()
    return {"ok": True, "id": sid}

@app.get("/api/servers/{sid}/free")
async def api_server_free(request: Request, sid: str):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        srv = c.execute("SELECT * FROM servers WHERE id=?", (sid,)).fetchone()
        c.close()
    if not srv:
        return _http_error(404, "Server not found")
    pool = _wg_address_pool(srv["subnet"] or "")
    return {"free": len(pool), "subnet": srv["subnet"] or ""}

@app.delete("/api/servers/{sid}")
async def api_delete_server(request: Request, sid: str):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        c.execute("DELETE FROM servers WHERE id=?", (sid,))
        c.execute("UPDATE configs SET server_id=NULL WHERE server_id=?", (sid,))
        c.commit()
        c.close()
    return {"ok": True}


# ── عملیات گروهی / پشتیبان‌گیری ─────────────────────────────────────────────
class BulkBody(BaseModel):
    ids: list = []

@app.post("/api/configs/bulk")
async def api_bulk_configs(request: Request, body: BulkBody):
    _require_auth(request)
    ids = [i for i in body.ids if isinstance(i, str)]
    if not ids:
        return {"ok": True, "deleted": 0}
    with _db_lock:
        c = _conn()
        c.executemany("DELETE FROM configs WHERE id=?", [(i,) for i in ids])
        c.commit()
        n = c.total_changes
        c.close()
    return {"ok": True, "deleted": len(ids)}

@app.post("/api/configs/reset-all")
async def api_reset_all(request: Request):
    _require_auth(request)
    with _db_lock:
        c = _conn()
        c.execute("UPDATE configs SET rx_bytes=0, tx_bytes=0")
        c.commit()
        c.close()
    return {"ok": True}

def _rm_file(p):
    try:
        os.remove(p)
    except OSError:
        pass

@app.get("/api/backup")
async def api_backup(request: Request):
    _require_auth(request)
    if not DB_PATH.exists():
        return _http_error(404, "No database to back up")
    fd, tmp = tempfile.mkstemp(suffix=".db")
    os.close(fd)
    shutil.copy2(DB_PATH, tmp)
    fname = f"pahlavi-backup-{datetime.now():%Y%m%d-%H%M}.db"
    return FileResponse(tmp, media_type="application/octet-stream", filename=fname,
                        background=BackgroundTask(_rm_file, tmp))


# ── اجنت وایرگارد (wg-agent.sh) ─────────────────────────────────────────────
class AgentUsageBody(BaseModel):
    token: str
    data: list = []

@app.get("/api/agent/token")
async def api_agent_token(request: Request):
    _require_auth(request)
    tok = _get_setting("agent_token")
    if not tok:
        tok = secrets.token_urlsafe(24)
        _set_setting("agent_token", tok)
    return {"token": tok}

@app.post("/api/agent/token")
async def api_agent_token_regen(request: Request):
    _require_auth(request)
    tok = secrets.token_urlsafe(24)
    _set_setting("agent_token", tok)
    return {"ok": True, "token": tok}

@app.post("/api/agent/usage")
async def api_agent_usage(body: AgentUsageBody):
    """دریافت گزارش مصرف همتاهای وایرگارد از wg-agent.sh (با توکن)."""
    tok = _get_setting("agent_token")
    if not tok or not body.token or not secrets.compare_digest(body.token, tok):
        return _http_error(403, "Invalid token")
    with _db_lock:
        c = _conn()
        n = 0
        for item in body.data or []:
            try:
                pub, rx, tx = str(item[0]), int(item[1]), int(item[2])
            except (IndexError, TypeError, ValueError):
                continue
            if not pub:
                continue
            cur = c.execute(
                "UPDATE configs SET rx_bytes=?, tx_bytes=? WHERE public_key=? AND type='wg'",
                (max(0, rx), max(0, tx), pub))
            n += cur.rowcount
        c.commit()
        c.close()
    return {"ok": True, "updated": n}


# ── تاریخچه مصرف (نمودارها) ────────────────────────────────────────────────
@app.get("/api/stats/history")
async def api_stats_history(request: Request, days: int = 7, gran: str = "day"):
    _require_auth(request)
    days = max(1, min(30, int(days)))
    now_ts = int(time.time())
    if gran == "hour":
        bucket = 3600
        n = min(days * 24, 72)
        start = now_ts - n * bucket
    else:
        bucket = 86400
        n = days
        start = (now_ts - (now_ts % bucket)) - (n - 1) * bucket
    with _db_lock:
        c = _conn()
        rows = [dict(r) for r in c.execute(
            "SELECT (ts - (ts % ?)) d, SUM(rx) rx, SUM(tx) tx FROM usage_history "
            "WHERE ts >= ? GROUP BY d", (bucket, start)).fetchall()]
        c.close()
    by = {int(r["d"]): (int(r["rx"] or 0), int(r["tx"] or 0)) for r in rows}
    labels, rx_s, tx_s = [], [], []
    for i in range(n - 1, -1, -1):
        d = (now_ts - (now_ts % bucket)) - i * bucket
        rx, tx = by.get(d, (0, 0))
        labels.append(d * 1000)
        rx_s.append(rx)
        tx_s.append(tx)
    return {"labels": labels, "rx": rx_s, "tx": tx_s}


# ── تنظیمات ──────────────────────────────────────────────────────────────────
class SettingsBody(BaseModel):
    new_password: str = ""

@app.get("/api/settings")
async def api_settings(request: Request):
    _require_auth(request)
    db_size = 0
    try:
        if DB_PATH.exists():
            db_size = DB_PATH.stat().st_size
    except OSError:
        pass
    return {
        "site_name": SITE_NAME_FIXED,
        "site_name_locked": True,
        "default_password": _verify_password(PASSWORD_DEFAULT, _get_setting("password_hash")),
        "db_size": db_size,
        "version": "2.0",
    }

@app.post("/api/settings")
async def api_update_settings(request: Request, body: SettingsBody):
    _require_auth(request)
    if body.new_password:
        if len(body.new_password) < 4:
            return _http_error(400, "New password must be at least 4 characters")
        _set_setting("password_hash", _hash_password(body.new_password))
    return {"ok": True}


# ── ساباسکریپشن (لینک ساب اختصاصی هر کانفیگ) ─────────────────────────────────
@app.get("/sub/{sub_uuid}")
async def api_config_subscription(request: Request, sub_uuid: str):
    with _db_lock:
        c = _conn()
        row = c.execute("SELECT * FROM configs WHERE uuid=? AND type='v2ray'", (sub_uuid,)).fetchone()
        c.close()
    if not row:
        return _http_error(404, "Subscription not found")
    cfg = _cfg_row_to_dict(row)
    if cfg["status"] != "active":
        return _http_error(403, "Config is not active")
    link = vless_link(cfg)
    if (request.headers.get("user-agent") or "").lower().find("mozilla") != -1:
        return HTMLResponse(_sub_page_html(cfg, link, str(request.url)))
    return PlainTextResponse(link, media_type="text/plain; charset=utf-8")


def _fmt_size(b) -> str:
    b = b or 0
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if b < 1024:
            return f"{round(b, 1)} {unit}"
        b /= 1024
    return f"{round(b, 1)} PB"


def _sub_expiry(cfg: dict) -> str:
    exp = cfg.get("expires_at")
    if not exp:
        return "—"
    try:
        d = datetime.fromisoformat(exp)
        return f"{d.year}/{d.month:02d}/{d.day:02d}"
    except ValueError:
        return "—"


def _sub_page_html(cfg: dict, link: str, sub_url: str) -> str:
    status_map = {
        "active": ("Active", "#4ade80"),
        "expired": ("Expired", "#f87171"),
        "full": ("Quota full", "#fbbf24"),
        "off": ("Disabled", "#94a3b8"),
    }
    st, stc = status_map.get(cfg.get("status"), ("—", "#94a3b8"))
    limit = int(cfg.get("limit_bytes") or 0)
    used = int(cfg.get("used_bytes") or 0)
    maxc = int(cfg.get("max_clients") or 0)
    used_str = _fmt_size(used)
    limit_str = _fmt_size(limit) if limit > 0 else "Unlimited"
    users_str = str(maxc) if maxc > 0 else "Unlimited"
    pct = min(100, round(used / limit * 100)) if limit > 0 else 0

    exp_sub = ""
    exp = cfg.get("expires_at")
    if exp:
        try:
            d = datetime.fromisoformat(exp)
            days = (d.date() - datetime.now().date()).days
            if days < 0:
                exp_sub = "expired"
            elif days == 0:
                exp_sub = "expires today"
            else:
                exp_sub = f"expires in {days} day" + ("" if days == 1 else "s")
        except ValueError:
            pass

    html_page = """<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Subscription · __NAME__</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{font-family:'Inter','Vazirmatn',system-ui,sans-serif;background:#0a0d13;color:#eef2f7;margin:0;min-height:100vh;
  display:flex;align-items:center;justify-content:center;padding:22px 16px}
.bg{position:fixed;inset:0;z-index:0;background:
  radial-gradient(720px 460px at 90% -12%,rgba(232,182,76,.16),transparent 58%),
  radial-gradient(640px 420px at 4% 112%,rgba(201,143,22,.12),transparent 55%),
  radial-gradient(520px 380px at 50% 125%,rgba(232,182,76,.05),transparent 60%)}
.bg::after{content:'';position:absolute;inset:0;opacity:.05;background-image:
  url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3Cg fill='none' stroke='%23e8b64c' stroke-width='.7'%3E%3Crect x='6' y='6' width='52' height='52'/%3E%3Crect x='6' y='6' width='52' height='52' transform='rotate(45 32 32)'/%3E%3C/g%3E%3C/svg%3E");
  background-size:64px 64px}
.card{position:relative;z-index:1;width:min(560px,100%);background:rgba(15,22,32,.84);border:1px solid rgba(148,163,184,.12);
  border-radius:24px;padding:30px 28px 28px;backdrop-filter:blur(18px) saturate(140%);
  box-shadow:0 40px 100px -24px rgba(0,0,0,.7);animation:rise .5s cubic-bezier(.2,.8,.2,1)}
.card::before{content:'';position:absolute;inset:0 0 auto 0;height:3px;border-radius:24px 24px 0 0;
  background:linear-gradient(90deg,transparent,#e8b64c 30%,#f3d38a 50%,#c98f16 70%,transparent)}
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
.head{display:flex;align-items:center;gap:14px;padding-bottom:20px;border-bottom:1px solid rgba(148,163,184,.12);margin-bottom:22px}
.logo{width:56px;height:56px;border-radius:16px;overflow:hidden;flex-shrink:0;background:linear-gradient(150deg,#e8b64c,#c98f16);
  box-shadow:0 12px 28px -6px rgba(232,182,76,.45)}
.logo img{width:100%;height:100%;object-fit:cover}
.eyebrow{font-size:10px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:#a9852f;margin-bottom:3px}
h1{font-size:18px;margin:0;font-weight:800;color:#f3d38a}
.brand-sub{font-size:11.5px;color:#93a0b0;margin-top:3px}
.pill{margin-left:auto;flex-shrink:0;display:inline-flex;align-items:center;gap:8px;padding:7px 14px;border-radius:99px;
  font-size:12px;font-weight:800;letter-spacing:.02em;animation:rise .5s .15s backwards}
.pill i{width:7px;height:7px;border-radius:99px;background:__STATUSC__;box-shadow:0 0 10px __STATUSC__;animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
.title{font-size:22px;font-weight:900;margin:0 0 3px;background:linear-gradient(120deg,#fff,#f3d38a);
  -webkit-background-clip:text;background-clip:text;color:transparent;word-break:break-word}
.title-sub{font-size:12px;color:#93a0b0;margin-bottom:20px}
.info{display:grid;grid-template-columns:repeat(auto-fit,minmax(104px,1fr));gap:10px;margin-bottom:20px}
.info .box{background:#0b1119;border:1px solid rgba(148,163,184,.1);border-radius:14px;padding:12px 13px;transition:.15s}
.info .box:hover{border-color:rgba(232,182,76,.28)}
.info .box span{display:block;font-size:10px;color:#93a0b0;margin-bottom:6px;font-weight:700;letter-spacing:.05em;text-transform:uppercase}
.info .box b{font-size:14px;font-weight:800;word-break:break-all}
.info .box small{display:block;font-size:10.5px;color:__STATUSC__;margin-top:4px;font-weight:700}
.usage-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.usage-head span{font-size:11.5px;color:#93a0b0;font-weight:600}
.usage-head b{font-size:12.5px;font-weight:800;color:#f3d38a}
.bar{height:9px;background:rgba(148,163,184,.12);border-radius:99px;overflow:hidden;margin-bottom:22px}
.bar i{display:block;height:100%;border-radius:99px;width:__PCT__%;
  background:linear-gradient(90deg,#c98f16,#e8b64c,#f3d38a);box-shadow:0 0 14px rgba(232,182,76,.5);
  animation:grow .9s cubic-bezier(.2,.8,.2,1)}
@keyframes grow{from{width:0}}
label{display:block;font-size:11px;color:#93a0b0;margin:0 0 8px;font-weight:600}
.copyrow{display:flex;gap:8px;align-items:center;margin-bottom:18px}
input{flex:1;width:100%;min-width:0;background:#0b1119;border:1px solid rgba(148,163,184,.16);color:#eef2f7;border-radius:11px;
  padding:11px 13px;font-size:12px;direction:ltr;font-family:ui-monospace,Consolas,monospace;box-sizing:border-box;transition:.15s;
  word-break:break-all}
input:focus{outline:none;border-color:#e8b64c;box-shadow:0 0 0 3.5px rgba(232,182,76,.13)}
button{background:linear-gradient(135deg,#e8b64c,#c98f16);color:#241804;border:0;border-radius:11px;padding:11px 18px;font-weight:800;
  cursor:pointer;font-size:12.5px;white-space:nowrap;font-family:inherit;transition:.18s;box-shadow:0 10px 22px -9px rgba(232,182,76,.45)}
button:active{transform:translateY(1px)}
button:hover{filter:brightness(1.08)}
.qr{display:flex;justify-content:center;margin:4px 0 22px}
.qr-wrap{position:relative;padding:13px;border-radius:20px;background:#fff;box-shadow:0 18px 44px -12px rgba(0,0,0,.55);animation:rise .5s .25s backwards}
.qr-wrap::after{content:'';position:absolute;inset:-3px;border-radius:23px;border:1.5px dashed rgba(232,182,76,.5);pointer-events:none}
.qr svg{width:196px;height:196px;display:block}
.callout{background:rgba(232,182,76,.06);border:1px solid rgba(232,182,76,.16);border-radius:14px;padding:13px 15px;
  font-size:12px;color:#a9b4c4;line-height:1.85}
.callout b{color:#f3d38a;font-weight:700}
.callout.ok{margin-top:10px;background:rgba(52,211,153,.07);border-color:rgba(52,211,153,.18);color:#6ee7b7}
.copy-flash{filter:brightness(1.18)}
</style></head><body>
<div class="bg"></div>
<div class="card">
  <div class="head">
    <div class="logo"><img src="/logo.webp" alt="logo"></div>
    <div>
      <div class="eyebrow">Subscription service</div>
      <h1>__SITE__</h1>
      <div class="brand-sub">Personal subscription</div>
    </div>
    <span class="pill" style="color:__STATUSC__;border:1px solid __STATUSC__55;background:__STATUSC__1f"><i></i>__STATUS__</span>
  </div>

  <div class="title">__NAME__</div>
  <div class="title-sub">Import this subscription in your VPN client</div>

  <div class="info">
    <div class="box"><span>Expires</span><b>__EXP__</b><small>__EXP_SUB__</small></div>
    <div class="box"><span>Used</span><b>__USED__</b></div>
    <div class="box"><span>Volume</span><b>__LIMIT__</b></div>
    <div class="box"><span>User limit</span><b>__USERS__</b></div>
  </div>

  <div class="usage-head"><span>__USED__ of __LIMIT__</span><b>__PCT__%</b></div>
  <div class="bar"><i></i></div>

  <label>Subscription link (v2rayN → Subscriptions → Add)</label>
  <div class="copyrow"><input id="sub" readonly value="__SUB_URL__"><button onclick="cp('sub',this)">Copy</button></div>

  <label>VLESS link (add directly)</label>
  <div class="copyrow"><input id="link" readonly value="__LINK__"><button onclick="cp('link',this)">Copy</button></div>

  <div class="qr"><div class="qr-wrap">__QR__</div></div>

  <div class="callout">In v2rayN open <b>Subscriptions</b> → <b>Subscription Preferences</b>, add an entry and paste this URL. Clients receive the address as plain subscription text.</div>
  <div class="callout ok">Scan the QR code above to add the subscription instantly.</div>
</div>
<script>function cp(id,btn){const i=document.getElementById(id);i.select();i.setSelectionRange(0,99999);
try{navigator.clipboard.writeText(i.value)}catch(e){}
const o=btn.innerHTML;btn.innerHTML='Copied!';btn.classList.add('copy-flash');
setTimeout(()=>{btn.innerHTML=o;btn.classList.remove('copy-flash')},1500)}</script>
</body></html>"""
    return (html_page.replace("__SITE__", html.escape(SITE_NAME_FIXED))
                    .replace("__NAME__", html.escape(cfg["name"]))
                    .replace("__STATUS__", st)
                    .replace("__STATUSC__", stc)
                    .replace("__EXP__", _sub_expiry(cfg))
                    .replace("__EXP_SUB__", exp_sub)
                    .replace("__USED__", used_str)
                    .replace("__LIMIT__", limit_str)
                    .replace("__USERS__", users_str)
                    .replace("__PCT__", str(pct))
                    .replace("__SUB_URL__", html.escape(sub_url))
                    .replace("__LINK__", html.escape(link))
                    .replace("__QR__", qr_svg(sub_url)))


# ── ریلی VLESS ──────────────────────────────────────────────────────────────
# ریلی WebSocket روی /ws/{uuid} — بعد از تعریف app، route ها را ثبت می‌کند.
import vless_relay  # noqa: E402,F401

# ── ریلی XHTTP ──────────────────────────────────────────────────────────────
import xhttp_siz10  # noqa: E402,F401
app.include_router(xhttp_siz10.router)
