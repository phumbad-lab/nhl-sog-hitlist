"""One-off: which NHL stats requests still work (Dec 17). Prints status and a snippet for each."""
import json, urllib.parse, urllib.request, urllib.error
S = "https://api.nhle.com/stats/rest/en"
W = "https://api-web.nhle.com/v1"
def q(base, **p):
    return f"{base}?{urllib.parse.urlencode(p)}" if p else base
tests = {
 "cur season":      q(f"{S}/skater/summary", limit=100, cayenneExp="seasonId=20262027 and gameTypeId=2"),
 "last season":     q(f"{S}/skater/summary", limit=100, cayenneExp="seasonId=20252026 and gameTypeId=2"),
 "cur, season only":q(f"{S}/skater/summary", limit=100, cayenneExp="seasonId=20262027"),
 "type first":      q(f"{S}/skater/summary", limit=100, cayenneExp="gameTypeId=2 and seasonId=20262027"),
 "with sort":       q(f"{S}/skater/summary", sort="playerId", limit=100, cayenneExp="seasonId=20262027 and gameTypeId=2"),
 "isGame dates":    q(f"{S}/skater/summary", isAggregate="false", isGame="true", limit=100,
                      cayenneExp='gameDate>="2026-12-10" and gameDate<="2026-12-16" and gameTypeId=2'),
 "aggregate dates": q(f"{S}/skater/summary", isAggregate="true", isGame="false", limit=100,
                      cayenneExp='gameDate>="2026-10-01" and gameDate<="2026-12-16" and gameTypeId=2'),
 "by team":         q(f"{S}/skater/summary", limit=100, cayenneExp="seasonId=20262027 and gameTypeId=2 and teamId=10"),
 "by player":       q(f"{S}/skater/summary", limit=100, cayenneExp="seasonId=20262027 and gameTypeId=2 and playerId=8478402"),
 "toi cur":         q(f"{S}/skater/timeonice", limit=100, cayenneExp="seasonId=20262027 and gameTypeId=2"),
 "team cur":        q(f"{S}/team/summary", limit=100, cayenneExp="seasonId=20262027 and gameTypeId=2"),
 "season report":   q(f"{S}/season", limit=5),
 "web club-stats":  f"{W}/club-stats/TOR/20262027/2",
 "web club-stats now": f"{W}/club-stats/TOR/now",
 "web skater leaders": f"{W}/skater-stats-leaders/20262027/2?categories=shots&limit=5",
}
for name, url in tests.items():
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nhl-sog-hitlist/2.0"}), timeout=30) as r:
            body = r.read().decode("utf-8", "ignore")
            data = json.loads(body)
            if isinstance(data, dict) and "data" in data:
                d = data["data"]
                print(f"OK  {name}: {len(d)} rows, total {data.get('total')}; first: {json.dumps(d[0])[:300] if d else '-'}")
            else:
                keys = list(data.keys())[:12] if isinstance(data, dict) else type(data).__name__
                sk = data.get("skaters", [None])[0] if isinstance(data, dict) else None
                print(f"OK  {name}: keys {keys}; skater0 {json.dumps(sk)[:400] if sk else ''}")
    except urllib.error.HTTPError as e:
        print(f"ERR {name}: {e.code} {e.read().decode('utf-8','ignore')[:200]}")
    except Exception as e:
        print(f"ERR {name}: {e}")
