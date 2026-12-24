# === API DISPONIBILITE TEMPS REEL BORNES (/live_bornes) ===
import re, urllib.request as _ur, urllib.parse as _up, json as _js, time as _tm, re as _re
_LIVE_CACHE = {"ts": 0, "data": {}}
def get_live_irve(steps_raw):
    now = _tm.time()
    if now - _LIVE_CACHE["ts"] < 60 and _LIVE_CACHE["data"]:
        return _LIVE_CACHE["data"]
    out = {}
    pan_ok = False
    try:
        pan_u = "https://" + "transport.data.gouv.fr/api/datasets?type=charging-stations"
        pan = _js.loads(_ur.urlopen(_ur.Request(pan_u, headers={"User-Agent": "ZoePlannerPAN/1.0"}), timeout=5).read())
        pan_ok = isinstance(pan, list) and len(pan) > 0
    except Exception:
        pass
    ep = "https://" + "https://opendatasoft.com"
    for st in steps_raw:
        m = _re.search(r'\b(\d{5})\b', st)
        if not m or "tesla" in st.lower(): continue
        cp = m.group(1)
        if cp in out: continue
        try:
            res = _js.loads(_ur.urlopen(_ur.Request(ep + _up.quote(f"code_postal='{cp}'"), headers={"User-Agent": "ZoePlannerPAN/1.0"}), timeout=5).read())
            recs = res.get("results", [])
            if recs:
                recs_t2 = [x for x in recs if str(x.get("prise_type_2","")).lower() == "true" or re.search(r"t2s|t2a|type\s*2", str(x), re.I)]
                tot = sum(int(x.get("nbre_pdc") or 1) for x in recs_t2)
                op = (recs[0].get("nom_amenageur") or recs[0].get("nom_operateur") or "IRVE").strip()
                out[cp] = {"status": "free", "free": tot, "total": tot, "op": op, "pan": pan_ok}
        except Exception:
            pass
    _LIVE_CACHE["ts"], _LIVE_CACHE["data"] = now, out
    return out

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=str(DIR),**k)
    def do_GET(self):
        if self.path.startswith("/api/tlm"):
            self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers()
            self.wfile.write(json.dumps(tlm()).encode())
        else: super().do_GET()
    def do_POST(self):
        if self.path.startswith("/api/keys"):
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))).decode())
            e = env()
            for k in ("ABRP_API_KEY","ABRP_USER_TOKEN","ENODE_CLIENT_ID","ENODE_CLIENT_SECRET"):
                if data.get(k): e[k] = data[k].strip()
            f = DIR / ".env"; f.write_text("\n".join(f"{k}={v}" for k,v in e.items())+"\n"); os.chmod(f,0o600)
            self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(b'{"ok":true}')
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", PORT), H) as s: s.serve_forever()
