# LEAKED BY SIKIMZO (a64p) kos nanat ahoora arpanahi
# discord.gg/celt
# discord.gg/yvUjVsq9TH

import asyncio
import socket
import threading
import time
import uuid as _uuid

from fastapi import WebSocket, WebSocketDisconnect

from main import app, _relay_allowed, _relay_account, _relay_config

from speed_limit import throttle

RELAY_BUF = 256 * 1024        # 256 KB buffer
QUOTA_CHECK_EVERY = 1024 * 1024  # هر ۱ مگابایت سهمیه چک شود

# ── محدودیت تعداد کاربران همزمان (max_clients) ─────────────────────────────
_active_lock = threading.Lock()
_active_by_cfg: dict = {}   # cfg_id -> تعداد اتصال همزمان


def _acquire_slot(uuid_key: str) -> bool:
    """اگر کانفیگ مجاز است و به حد مجاز کاربران نرسیده، یک اسلات بگیر."""
    cfg = _relay_config(uuid_key)
    if not cfg:
        return False
    limit = int(cfg.get("max_clients") or 0)
    cid = cfg["id"]
    with _active_lock:
        cur = _active_by_cfg.get(cid, 0)
        if limit > 0 and cur >= limit:
            return False
        _active_by_cfg[cid] = cur + 1
    return True


def _release_slot(uuid_key: str):
    cfg = _relay_config(uuid_key)
    if not cfg:
        return
    with _active_lock:
        cid = cfg["id"]
        if _active_by_cfg.get(cid, 0) > 0:
            _active_by_cfg[cid] -= 1


def active_summary():
    """تعداد اتصال‌های هم‌زمان هر کانفیگ و مجموع را برمی‌گرداند."""
    with _active_lock:
        per = {cid: n for cid, n in _active_by_cfg.items() if n}
        total = sum(per.values())
    return {"total": total, "per_config": per}


def _ws_client_ip(ws: WebSocket) -> str:
    fwd = ws.headers.get("x-forwarded-for")
    if fwd:
        return fwd.split(",")[0].strip()
    ri = ws.headers.get("x-real-ip")
    if ri:
        return ri.strip()
    return ws.client.host if ws.client else "?"


def parse_vless_header(chunk: bytes):
    """پارس هدر VLESS؛ برمی‌گرداند: command, address, port, payload, uuid"""
    if len(chunk) < 24:
        raise ValueError("header too small")
    pos = 1
    hdr_uuid = chunk[pos:pos + 16]
    pos += 16
    addon_len = chunk[pos]
    pos += 1 + addon_len
    command = chunk[pos]
    pos += 1
    port = int.from_bytes(chunk[pos:pos + 2], "big")
    pos += 2
    at = chunk[pos]
    pos += 1
    if at == 1:
        address = ".".join(str(b) for b in chunk[pos:pos + 4])
        pos += 4
    elif at == 2:
        dlen = chunk[pos]
        pos += 1
        address = chunk[pos:pos + dlen].decode("utf-8", errors="ignore")
        pos += dlen
    elif at == 3:
        ab = chunk[pos:pos + 16]
        pos += 16
        address = ":".join(f"{ab[i]:02x}{ab[i + 1]:02x}" for i in range(0, 16, 2))
    else:
        raise ValueError(f"bad addr type {at}")
    return command, address, port, chunk[pos:], _uuid.UUID(bytes=hdr_uuid).hex


async def _ws_to_tcp(ws: WebSocket, writer: asyncio.StreamWriter, uuid: str, cnt: list):
    sent = 0
    try:
        while True:
            msg = await ws.receive()
            if msg["type"] == "websocket.disconnect":
                break
            data = msg.get("bytes") or (msg.get("text") or "").encode()
            if not data:
                continue
            cnt[0] += len(data)
            sent += len(data)
            if sent >= QUOTA_CHECK_EVERY:
                if not _relay_allowed(uuid, cnt[0] + cnt[1]):
                    await ws.close(code=1008, reason="quota/disabled")
                    break
                sent = 0
            await throttle(uuid, len(data))
            writer.write(data)
            if writer.transport.get_write_buffer_size() > RELAY_BUF:
                await writer.drain()
    except (WebSocketDisconnect, Exception):
        pass
    finally:
        try:
            writer.write_eof()
        except Exception:
            pass


async def _tcp_to_ws(ws: WebSocket, reader: asyncio.StreamReader, uuid: str, cnt: list):
    first = True
    sent = 0
    try:
        while True:
            data = await reader.read(RELAY_BUF)
            if not data:
                break
            cnt[1] += len(data)
            sent += len(data)
            if sent >= QUOTA_CHECK_EVERY:
                if not _relay_allowed(uuid, cnt[0] + cnt[1]):
                    await ws.close(code=1008, reason="quota/disabled")
                    break
                sent = 0
            await throttle(uuid, len(data))
            payload = (b"\x00\x00" + data) if first else data
            first = False
            await ws.send_bytes(payload)
    except Exception:
        pass


@app.websocket("/ws/{uuid}")
async def websocket_tunnel(ws: WebSocket, uuid: str):
    await ws.accept()
    ip = _ws_client_ip(ws)

    if not _relay_allowed(uuid):
        await ws.close(code=1008, reason="not authorized")
        return
    if not _acquire_slot(uuid):
        await ws.close(code=1008, reason="user limit reached")
        return

    writer = None
    cnt = [0, 0]   # [rx (از کلاینت به هدف), tx (از هدف به کلاینت)]
    start = time.time()

    try:
        first = await asyncio.wait_for(ws.receive(), timeout=20.0)
        if first["type"] == "websocket.disconnect":
            return
        chunk = first.get("bytes") or (first.get("text") or "").encode()
        if not chunk:
            return

        command, address, port, payload, hdr_uuid = parse_vless_header(chunk)
        if hdr_uuid != uuid.replace("-", ""):
            await ws.close(code=1008, reason="uuid mismatch")
            return

        cnt[0] += len(chunk)

        reader, writer = await asyncio.wait_for(
            asyncio.open_connection(address, port), timeout=10.0)
        sock = writer.transport.get_extra_info("socket")
        if sock:
            try:
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            except OSError:
                pass

        if payload:
            writer.write(payload)
            await writer.drain()

        done, pending = await asyncio.wait(
            {
                asyncio.create_task(_ws_to_tcp(ws, writer, uuid, cnt)),
                asyncio.create_task(_tcp_to_ws(ws, reader, uuid, cnt)),
            },
            return_when=asyncio.FIRST_COMPLETED,
        )
        for t in pending:
            t.cancel()
            try:
                await t
            except asyncio.CancelledError:
                pass

    except WebSocketDisconnect:
        pass
    except asyncio.TimeoutError:
        pass
    except Exception:
        pass
    finally:
        if writer:
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass
        _release_slot(uuid)
        _relay_account(uuid, cnt[0], cnt[1])
