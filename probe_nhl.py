"""One-off: fields in api-web club-stats and a boxscore (Dec 17)."""
import json, urllib.request
W = "https://api-web.nhle.com/v1"
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "nhl-sog-hitlist/2.0"}), timeout=30) as r:
        return json.loads(r.read().decode())
cs = get(f"{W}/club-stats/TOR/20262027/2")
print("CLUB", json.dumps(cs["skaters"][0]))
cs2 = get(f"{W}/club-stats/TOR/20252026/2")
print("CLUB LAST", len(cs2["skaters"]), "skaters")
sc = get(f"{W}/score/2026-12-16")
gid = sc["games"][0]["id"]
bx = get(f"{W}/gamecenter/{gid}/boxscore")
pb = bx.get("playerByGameStats", {})
side = pb.get("homeTeam", {})
print("BOX keys", list(side.keys()))
print("BOX F0", json.dumps((side.get("forwards") or [{}])[0]))
