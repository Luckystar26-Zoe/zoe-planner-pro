
# === API DISPONIBILITE TEMPS REEL BORNES (/live_bornes) ===
import urllib.request as _ur, urllib.parse as _up, json as _js, time as _tm
_LIVE_CACHE = {"ts": 0, "data": {}}
def get_live_irve(cp_list):
    now = _tm.time()
    if now - _LIVE_CACHE["ts"] < 60 and _LIVE_CACHE["data"]:
        return _LIVE_CACHE["data"]
    out = {}
    for cp in set(cp_list):
        try:
            u = "https://opendatasoft.com" + _up.quote(f"code_insee_commune like '{cp[:2]}%' and consolidated_code_postal='{cp}'")
            req = _ur.Request(u, headers={"User-Agent": "ZoePlannerLive/1.0"})
            res = _js.loads(_ur.urlopen(req, timeout=5).read())
            tot = sum(int(x.get("nbre_pdc") or 1) for x in res.get("results", []))
            if tot > 0:
                out[cp] = {"status": "free", "free": tot, "total": tot, "src": "IRVE"}
        except Exception:
            pass
    _LIVE_CACHE["ts"], _LIVE_CACHE["data"] = now, out
    return out

import asyncio, aiohttp
from renault_api.renault_client import RenaultClient
async def _mr_fetch(u, p):
    async with aiohttp.ClientSession() as s:
        c = RenaultClient(websession=s, locale="fr_FR")
        await c.session.login(u, p)
        acc = await c.get_api_account((await c.get_person()).accounts[0].accountId)
        v = await acc.get_api_vehicle((await acc.get_vehicles()).vehicleLinks[0].vin)
        b = await v.get_battery_status()
        return {"ok":True,"src":"MyRenault","soc":b.batteryLevel,"km":b.batteryAutonomy,"plug":b.plugStatus}
import http.server, socketserver, json, urllib.request, urllib.parse, base64, pathlib, os
PORT, DIR = 8770, pathlib.Path(__file__).parent
HOST = "https://api." + "iternio.com" + "/1/tlm/get_telemetry"
def env():
    f = DIR / ".env"
    return dict(l.split("=",1) for l in f.read_text().splitlines() if "=" in l and not l.startswith("#")) if f.exists() else {}
def tlm():
    e = env()
    if e.get('RENAULT_USER') and e.get('RENAULT_PASS'):
        try: return asyncio.run(_mr_fetch(e['RENAULT_USER'].strip(), e['RENAULT_PASS'].strip()))
        except Exception as ex: return {'ok':False,'src':f'MyRenault ({ex})'}
    if False and e.get("ABRP_API_KEY") and e.get("ABRP_USER_TOKEN"):
        try:
            u = f"{HOST}?api_key={urllib.parse.quote(e['ABRP_API_KEY'])}&token={urllib.parse.quote(e['ABRP_USER_TOKEN'])}"
            req = urllib.request.Request(u, headers={"User-Agent": "ZoePlanner/1.0"})
            d = json.loads(urllib.request.urlopen(req, timeout=6).read().decode()).get("result",{}).get("tlm",{})
            if "soc" in d: return {"ok":True,"src":"ABRP OBD","soc":round(float(d["soc"]),1)}
        except Exception as ex: return {"ok":False,"src":f"Erreur ABRP ({ex})"}
    if e.get("ENODE_CLIENT_ID") and e.get("ENODE_CLIENT_SECRET"):
        try:
            au = base64.b64encode(f"{e['ENODE_CLIENT_ID']}:{e['ENODE_CLIENT_SECRET']}".encode()).decode()
            tk = json.loads(urllib.request.urlopen(urllib.request.Request("https://oauth." + "enode.io/oauth2/token", data=b"grant_type=client_credentials", headers={"Authorization":f"Basic {au}"}), timeout=6).read().decode()).get("access_token")
            vs = json.loads(urllib.request.urlopen(urllib.request.Request("https://enode-api.production." + "enode.io/vehicles", headers={"Authorization":f"Bearer {tk}"}), timeout=6).read().decode()).get("data",[])
            if vs: return {"ok":True,"src":"Enode","soc":vs[0].get("chargeState",{}).get("batteryLevel")}
        except Exception: pass
    return {"ok":False,"src":"Manuel"}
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
