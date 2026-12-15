"""Python reference for assets/yh-live.js. Must print exactly what the node check prints."""
import json, re, pathlib
src = (pathlib.Path(__file__).resolve().parent.parent / "assets" / "pp-data.js").read_text()
D = json.loads(re.search(r"PP_DATA = (.*);\n", src).group(1))
BL = {b["code"]: b for b in D["blocks"]}
C = D["check"]
def transform(week, busy=False, sunday=False):
    w = [list(d) for d in week]
    if busy:
        out = []
        for i, d in enumerate(w):
            if i > 4: out.append(d); continue
            t, keep = 0, []
            for c in d:
                if t + BL[c]["min"] <= C["busyCapMin"]: keep.append(c); t += BL[c]["min"]
            out.append(keep)
        w = out
    if sunday:
        w = [[]] * 6 + [[c for d in w for c in d]]
    return w
def analyse(week, **o):
    w = transform(week, **o); mins = mm = aer = sd = bd = 0; dirs = set(); unp = 0; dm = []
    for i, d in enumerate(w):
        m = 0; s = b = False; has = set(d)
        for c in d:
            bl = BL[c]; met = D["cats"][bl["cat"]]["met10"]; m += bl["min"]; mm += bl["min"] * met
            aer += 2 * bl["min"] if met >= C["vigorousMet10"] else bl["min"] if met >= C["moderateMet10"] else 0
            s |= bool(bl["strength"]); b |= bool(bl["balance"]); dirs |= set(bl["dirs"])
            if bl["side"] and D["pair"][c] not in has: unp += 1
        mins += m; sd += s; bd += b; dm.append(m)
    pd = sum(1 for m in dm if m); gap = 7 if not pd else max(next(r for r in range(8) if r == 7 or dm[(i + r) % 7]) for i in range(7))
    return mins, aer, sd, bd, len(dirs & set("FBST")), pd, gap, unp, int(mm / 10 + 0.5)
for o in [{}, {"sunday": True}, {"busy": True}]:
    for p in D["plans"]: print(p["id"], *analyse(p["week"], **o))
