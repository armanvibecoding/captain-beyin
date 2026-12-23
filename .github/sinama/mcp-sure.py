#!/usr/bin/env python3
""".mcp.json'daki sunucular kaç saniyede yanıt veriyor (ilk açılış ve sonraki)? Claude 30 saniye bekler."""
import json, shutil, subprocess, sys, threading, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ISTEK = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "sinama", "version": "1"}}}) + "\n"
hata = 0
for ad, m in json.loads((Path(__file__).resolve().parents[2] / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"].items():
    for tur in ("ilk", "ikinci", "üçüncü"):
        t = time.time()
        p = subprocess.Popen([shutil.which(m["command"]), *m["args"]], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
        p.stdin.write(ISTEK); p.stdin.flush()
        satir = []
        o = threading.Thread(target=lambda: satir.append(p.stdout.readline()), daemon=True); o.start(); o.join(180)
        tamam = bool(satir and "serverInfo" in satir[0])
        print(f"{ad:12} {tur:8} {time.time() - t:6.1f} sn  {'yanıt verdi' if tamam else 'YANIT YOK'}", flush=True)
        hata |= not tamam
        p.stdin.close()
        try:
            p.wait(10)
        except subprocess.TimeoutExpired:
            p.kill()
sys.exit(1 if hata else 0)
