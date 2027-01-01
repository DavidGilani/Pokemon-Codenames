#!/usr/bin/env python3
"""
Builds draft boards from clue_bank.py for every gap, obeying all the rules in
schedule_v2.py plus the Jan 2027 audit rules, and prints them for review.

    python3 daily_tools/assemble.py 2027-01-30 2027-02-27          # review
    python3 daily_tools/assemble.py 2027-01-30 2027-02-27 --write  # append to boards_v2.py

ALWAYS read the boards before applying them: check that no neutral could
reasonably be tapped for a clue, and add anything you spot to that clue's NEAR
list so it never happens again. Then run schedule_v2.py as usual.
Options: --seed N, --skip "date pool WORD" (drop a clue from one board; repeatable),
--keep file.json (boards already accepted; they are left alone).
"""
import sys, re, json, random, datetime, collections, itertools, argparse, time
import clue_bank as cb
F = cb.FACTS
ROOT = cb.ROOT
ap = argparse.ArgumentParser()
ap.add_argument("start"); ap.add_argument("end"); ap.add_argument("--write", action="store_true")
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--skip", action="append", default=[]); ap.add_argument("--keep")
ap.add_argument("--secs", type=float, default=50)
ap.add_argument("--rank", default="0133422", help="build order by weekday Mon..Sun, lowest first")
ap.add_argument("--relax", action="store_true", help="last resort: let a clue word return after 8 days instead of 13")
ap.add_argument("--warm", help="start from an earlier draft; its boards may still be swapped out")
ap.add_argument("--debug", action="store_true")
ap.add_argument("--out", default="draft_boards.json")
A = ap.parse_args()
D = datetime.date.fromisoformat
days = lambda a, b: abs((D(a) - D(b)).days)
TIER = ["Easy", "Medium", "Challenging", "Hard", "Hard", "Brutal", "Evil"]
norm = lambda s: re.sub(r"[^a-z]", "", s.lower())
def shares3(a, b):
    a, b = norm(a), norm(b)
    return any(a[i:i+3] in b for i in range(len(a) - 2)) or any(b[i:i+3] in a for i in range(len(b) - 2))
_s = {}
def sh(w, n):
    if (w, n) not in _s: _s[w, n] = shares3(w, n)
    return _s[w, n]
fam = lambda n: F[n]["family"]
base = lambda n, k: (F[n][k] / 10 if k in ("weight", "height") else F[n]["base"][k])
# a stat clue must be about Pokemon famous for it, not just the best of a weak bunch
FLOOR = {"weight": 200, "height": 3, "speed": 110, "attack": 115, "defense": 115, "hp": 120}
GAPS = {"weight": lambda lo: lo * .6, "height": lambda lo: lo * .75}

# ---- hint bank: every hand-written hint from past boards
HINTS = collections.defaultdict(list)
PAST = []
def board(d, p, t, c, exclude=(), hints=None):
    PAST.append((d, p))
    for n, (w, cat, ex) in (hints or {}).items():
        if cat <= 3 and (w, cat, ex) not in HINTS[n]: HINTS[n].append((w, cat, ex))
exec(open(f"{ROOT}/daily_tools/boards_v2.py").read(), {"json": json, "board": board, "FACTS": F, "GEN1": {n for n in F if F[n]["gen"] == 1}})
for n, hs in json.load(open(f"{ROOT}/daily_tools/extra_hints.json")).items():
    HINTS[n] = [tuple(h) for h in hs] + HINTS[n]

LIVE = json.load(open(f"{ROOT}/daily_tools/live_boards.json"))
words, groups, blues_at, evo_at, tags_at = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list), [], collections.defaultdict(list)
have = set()
def note(d, pool, clues):   # clues: [(word, members, tag)]
    have.add((d, pool))
    for w, m, tag in clues:
        words[w].append(d); groups[w].append((d, frozenset(m))); tags_at[tag].append(d)
        if max(collections.Counter(fam(x) for x in m if x in F).values(), default=0) >= 2: evo_at.append(d)
    for n in {x for _, m, _ in clues for x in m}: blues_at[n].append(d)
TAG = {c["word"]: c["tag"] for c in cb.BANK}
for r in LIVE: note(r["date"], r["pool"], [(c["word"], c["m"], TAG.get(c["word"], "x:" + c["word"])) for c in r["clues"]])

# these only make sense for two or more Pokemon ("They are both...")
GROUPY = lambda c: c["intro"] not in ("TYPE", "STAT", "SIZE") and bool(re.search(r"\{names\}|\b(They|all|both|Knights)\b|They.ve|They.re", c["intro"]))
def explain(c, m):
    names = " and ".join(m) if len(m) == 2 else (", ".join(m[:-1]) + " and " + m[-1] if len(m) > 2 else m[0])
    if c["intro"] == "TYPE":
        t = c["tag"].split(":")[1]; duo = [n for n in m if len(F[n]["types"]) > 1]
        s = f"{names} {'are all' if len(m) > 2 else 'are both' if len(m) == 2 else 'is the only one'} {t.title()}-type" + ("s" if len(m) > 1 else " on the board")
        if duo:
            x = duo[0]; s += f" – {x if len(m) > 1 else 'it'}{' is part' if len(m) > 1 else chr(39) + 's part'} {[q for q in F[x]['types'] if q != t][0].title()} too"
        return s + "."
    if c["intro"] in ("STAT", "SIZE"):
        v = sorted(m, key=lambda n: -base(n, c["stat"]))
        f = (lambda x: f"{x:g}") if c["intro"] == "SIZE" else str
        unit = f" {c['label']}" if c["intro"] == "SIZE" else ""
        l = [f"{n} ({f(base(n, c['stat']))}{unit})" for n in v]
        l = " and ".join(l) if len(l) == 2 else ", ".join(l[:-1]) + " and " + l[-1]
        what = {"weight": f"the {len(m)} heaviest Pokémon on the board", "height": f"the {len(m)} tallest or longest Pokémon on the board"}.get(c["stat"], f"the {len(m)} highest {c['label']} stats on the board")
        what = what.replace("the 2", "the two").replace("the 3", "the three").replace("the 4", "the four")
        return f"These {'are' if c['intro'] == 'SIZE' else 'have'} {what}: {l}."
    intro = c["intro"].replace("{names}", names)
    if len(m) == 2: intro = intro.replace(" are all ", " are both ").replace(" can all ", " can both ").replace("They all ", "They both ").replace("They've all ", "They've both ").replace("They're all ", "They're both ").replace("calls them all ", "calls them both ").replace("files them all ", "files them both ").replace(" have all ", " have both ").replace(" all come ", " both come ").replace(" all haunt ", " both haunt ").replace(" all live ", " both live ").replace(" all look ", " both look ").replace(" were all ", " were both ")
    w = [c["why"][n] for n in m if c["why"][n]]
    if not w: return intro
    body = w[0] if len(w) == 1 else w[0] + ", while " + w[1] if len(w) == 2 else ", ".join(w[:-1]) + ", and " + w[-1]
    body = body[0].upper() + body[1:] + "."
    return (intro + " " + body).strip()

def tier_ok(t, cats, nums, fams, c5):
    n = lambda k: cats.count(k); hi = sum(c >= 4 for c in cats)
    if max(collections.Counter(f for f in fams if f != "type").values(), default=0) > 1: return False
    ty = fams.count("type")
    if t == "Easy": return n(1) >= 3 and ty <= 3 and hi == 0 and len(cats) >= 4 and len(cats) - n(1) >= 1
    if t == "Medium": return n(1) == 2 and hi == 0 and n(3) >= 1 and len(cats) >= 4 and n(2) >= 1
    if t == "Challenging": return n(1) == 1 and hi <= 1 and c5 == 0 and n(3) >= 2 and len(cats) >= 4 and n(2) <= 2 and len(set(cats)) >= 3
    if t == "Hard": return n(1) == 0 and n(2) <= 1 and hi == 2 and c5 <= 1 and len(set(fams)) >= 4 and len(set(cats)) >= 3
    if t == "Brutal": return hi == 3 and n(1) <= 1 and n(2) <= 1 and 1 <= c5 <= 2 and len(set(fams)) >= 4 and sum(nums) >= 11 and nums.count(1) <= 1 and len(set(cats)) >= 3
    if t == "Evil": return hi >= 4 and n(1) == 0 and n(2) == 0 and c5 <= 2 and len(set(fams)) >= 4 and sum(nums) >= 11 and nums.count(1) <= 1 and len(set(cats)) >= 3
WANT = {"Easy": [[1, 1, 1, 2, 3], [1, 1, 1, 3], [1, 1, 1, 2], [1, 1, 1, 3, 3]], "Medium": [[1, 1, 2, 3], [1, 1, 2, 3, 3], [1, 1, 2, 2, 3]], "Challenging": [[1, 2, 3, 3], [1, 2, 3, 3, 4], [1, 2, 3, 3, 3], [1, 2, 2, 3, 3]],
        "Hard": [[2, 3, 3, 4, 4], [2, 3, 3, 4, 5], [2, 3, 4, 5], [3, 3, 2, 4, 5]], "Brutal": [[1, 3, 4, 4, 5], [2, 3, 4, 4, 5], [3, 3, 4, 4, 5], [1, 2, 4, 4, 5]], "Evil": [[3, 4, 4, 5, 5], [3, 4, 4, 4, 5]]}

def build(d, pool, rng, skip, budget):
    t = TIER[D(d).weekday()]; cap = 5 if pool == "gen1" else 10
    hol = [c for c in cb.BANK if c["dates"] and d in c["dates"] and c["pool"] in (pool, "both")]
    free = lambda n: n in HINTS and all(days(d, x) > cap for x in blues_at[n])
    opts = []
    for c in cb.BANK:
        if c["pool"] not in (pool, "both") or c["word"] in skip or (c["dates"] and c not in hol): continue
        if any(days(d, x) <= (7 if c["cat"] == 1 or A.relax else 12) for x in words[c["word"]]) and c not in hol: continue
        if c["cat"] > 1 and sum(days(d, x) <= 26 for x in words[c["word"]]) >= 2: continue
        if c["cat"] > 1 and any(days(d, x) <= 5 for x in tags_at[c["tag"]]): continue
        m = [n for n in c["why"] if (F[n]["gen"] == 1) == (pool == "gen1") and free(n) and not sh(c["word"], n)]
        if m: opts.append((c, m))
    by = collections.defaultdict(list)
    for o in opts: by[o[0]["cat"]].append(o)
    sumneed = 11 if t in ("Brutal", "Evil") else 9
    wt = {k: [min(len(m), 4) if "stat" not in c else 3 for c, m in v] for k, v in by.items()}
    best = None; t0 = time.time(); WHY = collections.Counter()
    while time.time() - t0 < budget:
        pat = list(rng.choice(WANT[t])); pick = [o for o in opts if o[0] in hol]; rng.shuffle(pick); pick = pick[:3]
        for o in pick:
            if o[0]["cat"] in pat: pat.remove(o[0]["cat"])
        try:
            for k in pat: pick.append(rng.choices(by[k], wt[k])[0])
        except (IndexError, KeyError): continue
        if len({o[0]["word"] for o in pick}) < len(pick) or len({o[0]["tag"] for o in pick}) < len(pick): continue
        if sum(min(len(m), 4 if t in ("Brutal", "Evil") else 3) for c, m in pick if "stat" not in c) < sumneed - 2 * (sumneed > 9): continue
        cats = [o[0]["cat"] for o in pick]; fams = [o[0]["tag"].split(":")[0] for o in pick]
        if not tier_ok(t, cats, [3] * len(cats), fams, cats.count(5)): continue
        ws = [o[0]["word"] for o in pick]
        stat = [o for o in pick if "stat" in o[0]]
        nonstat = [o for o in pick if "stat" not in o[0]]
        mem = collections.defaultdict(set)
        for c, m in nonstat:
            for n in m: mem[n].add(c["word"])
        # a blue may not nearly-fit a clue it isn't in
        cand = [n for n in mem if all((n in c["why"]) == (n in c["near"]) for c, _ in nonstat) and not any(sh(w, n) for w in ws)
                and all((n in dict.fromkeys(m)) or n not in c["near"] for c, m in nonstat)]
        if len({fam(n) for n in cand}) < 6: WHY["few blues"] += 1; continue
        for _ in range(6):
            rng.shuffle(cand)
            cand.sort(key=lambda n: -len(mem[n]) * (rng.random() < .8) + rng.random() * .5)
            bl, fs, cnt = [], collections.Counter(), collections.Counter()
            lim = {c["word"]: (4 if t in ("Brutal", "Evil") else 3) for c, _ in nonstat}
            for n in cand:
                if len(bl) == 9: break
                if fs[fam(n)] >= 2 or any(cnt[w] >= lim[w] for w in mem[n]): continue
                if len(mem[n]) == 1 and len(bl) < 8 and cnt[next(iter(mem[n]))] >= 2 and rng.random() < .6: continue
                bl.append(n); fs[fam(n)] += 1; cnt.update(mem[n])
            if len(bl) < 9: WHY["under 9"] += 1; continue
            C, bad = [], False
            for c, m in nonstat: C.append((c, [n for n in bl if c["word"] in mem[n]]))
            thr = {}
            for c, _ in stat:
                v = sorted(bl, key=lambda n: -base(n, c["stat"])); k = None
                for q in rng.sample([2, 3], 2):
                    lo, nx = base(v[q-1], c["stat"]), base(v[q], c["stat"])
                    lim2 = GAPS[c["stat"]](lo) if c["stat"] in GAPS else lo - 15
                    if nx <= lim2 and lo >= FLOOR[c["stat"]]: k = q; thr[c["stat"]] = lim2; break
                if not k: bad = True; break
                C.append((c, sorted(v[:k], key=bl.index)))
            if bad or any(not m or (len(m) == 1 and GROUPY(c)) for c, m in C): continue
            nums = [len(m) for _, m in C]
            if sum(nums) < sumneed: WHY["sum"] += 1; continue
            if sum(nums) < sumneed or not tier_ok(t, cats, nums, fams, cats.count(5)): continue
            S = [set(m) for _, m in C]
            if any(i != j and a <= b for i, a in enumerate(S) for j, b in enumerate(S)): continue
            if any(c["tag"].startswith("stat") and len({fam(x) for x in m}) < len(m) for c, m in C): continue
            evo = sum(max(collections.Counter(fam(x) for x in m).values()) >= 2 for _, m in C)
            if evo > 1: WHY["evo2"] += 1
            if evo and sum(days(d, x) <= 7 for x in evo_at) + evo > 3: WHY["evo week"] += 1
            if evo > 1 or (evo and sum(days(d, x) <= 7 for x in evo_at) + evo > 3): continue
            if any(days(d, x) <= 14 and g == frozenset(m) for c, m in C for x, g in groups[c["word"]]): continue
            prim = {F[n]["types"][0] for n in bl}
            if len(prim) < (4 if pool == "gen1" else 5) or (pool == "mixed" and len({F[n]["gen"] for n in bl}) < 3): continue
            # neutrals: nothing that fits, or nearly fits, any clue
            # trainer / Ability / move / evolution clues: ban a type all its blues share (Makuhita for BEA...)
            tempt = set()
            for c, m in C:
                if c["tag"].split(":")[0] in ("trainer", "ability", "move", "evo") and len(m) > 1: tempt |= set.intersection(*(set(F[x]["types"]) for x in m))
            pool_n = [n for n in F if (pool == "mixed" or F[n]["gen"] == 1) and n not in bl and n.isascii() and not tempt & set(F[n]['types']) and not any(n in c["near"] for c, _ in C if "stat" not in c)
                      and not any(base(n, k) > v for k, v in thr.items()) and not any(sh(w, n) for w in ws) and fam(n) not in fs]
            if len(pool_n) < 24: WHY["neutrals"] += 1; continue
            # hints
            hs, used = {}, set(ws); ok = True
            for n in bl:
                o = [h for h in HINTS[n] if h[0] not in used and not any(sh(h[0], x) for x in bl)]
                if not o: ok = False; break
                h = rng.choice(o[:3]); hs[n] = h; used.add(h[0])
            if not ok: WHY["hint"] += 1; continue
            pool_n = [n for n in pool_n if not any(sh(h[0], n) for h in hs.values())]
            if len(pool_n) < 20: WHY["neutrals2"] += 1; continue
            fresh = sum(min([days(d, x) for x in blues_at[n]] + [30]) for n in bl) / 9 + sum(min([days(d, x) for x in words[c["word"]]] + [30]) for c, _ in C) / len(C)
            over = sum(nums) - 9
            score = fresh + min(over, 3) * 2 - nums.count(1) * (3 if t != "Easy" else 1) + len(set(fams)) * 2 + 15 * sum(c in hol for c, _ in C) - 3 * evo
            if best is None or score > best[0]: best = (score, C, hs, pool_n)
    if A.debug: print(d, pool, t, {k: len(v) for k, v in by.items()}, "free blues", sum(free(n) for n in F if (F[n]["gen"] == 1) == (pool == "gen1")), "evo used", sum(days(d, x) <= 7 for x in evo_at), dict(WHY))
    return t, best

if __name__ == "__main__":
    rng = random.Random(A.seed)
    keep = {tuple(k.split(" ")): v for k, v in json.load(open(A.keep)).items()} if A.keep else {}
    out = {}
    d0, d1 = D(A.start), D(A.end); todo = []
    while d0 <= d1:
        for p in ("gen1", "mixed"):
            if (d0.isoformat(), p) not in have: todo.append((d0.isoformat(), p))
        d0 += datetime.timedelta(days=1)
    for k, v in keep.items():
        note(k[0], k[1], [(c[0], c[3], c[2]) for c in v["clues"]])
    # holidays first, then hardest tiers, so the picky boards get first choice
    order = [x for x in todo if x not in keep]
    hd = {d for c in cb.BANK if c["dates"] for d in c["dates"]}
    RANK = [int(x) for x in A.rank]   # Easy needs the type words, Brutal/Evil need the blues
    order.sort(key=lambda x: (x[0] not in hd, RANK[D(x[0]).weekday()], x[1], x[0]))
    res = dict(keep)
    if A.warm: res.update({tuple(k.split(" ")): v for k, v in json.load(open(A.warm)).items()})
    order = [x for x in order if x not in res]; T0 = time.time(); fails = collections.Counter()
    def reset():
        for x in (words, groups, blues_at, tags_at): x.clear()
        evo_at.clear(); have.clear()
        for r in LIVE: note(r["date"], r["pool"], [(c["word"], c["m"], TAG.get(c["word"], "x:" + c["word"])) for c in r["clues"]])
        for k, v in res.items(): note(k[0], k[1], [(c[0], c[3], c[2]) for c in v["clues"]])
    reset(); queue = list(order); best_res = dict(res)
    while queue and time.time() - T0 < A.secs:
        d, p = queue.pop(0)
        skip = {s.split(" ")[2] for s in A.skip if s.startswith(f"{d} {p} ")}
        t, b = build(d, p, rng, skip, .9 + .6 * fails[d, p])
        if not b:
            # stuck: take out a couple of nearby boards and try again in a new order
            fails[d, p] += 1
            near = sorted((k for k in res if k not in keep and k[1] == p and k[0] not in hd), key=lambda k: days(k[0], d) + rng.random() * 9)[:2 + fails[d, p] // 2]
            for k in near: del res[k]; queue.append(k)
            queue.insert(0 if fails[d, p] % 3 else len(queue), (d, p)); reset(); continue
        _, C, hs, pn = b
        rng.shuffle(pn); note(d, p, [(c["word"], m, c["tag"]) for c, m in C])
        neutrals = []
        for n in pn:
            if fam(n) not in {fam(x) for x in neutrals}: neutrals.append(n)
            if len(neutrals) == 16: break
        if len(neutrals) < 16: neutrals += [n for n in pn if n not in neutrals][:16 - len(neutrals)]
        res[d, p] = dict(tier=t, clues=[[c["word"], c["cat"], c["tag"], m, explain(c, m)] for c, m in C], hints={n: list(h) for n, h in hs.items()}, neutrals=sorted(neutrals))
        if len(res) > len(best_res): best_res = dict(res)
    res = best_res
    for k in todo:
        if k not in res: print("!! no board yet for", *k)
    json.dump({" ".join(k): v for k, v in sorted(res.items())}, open(f"{ROOT}/daily_tools/{A.out}", "w"), ensure_ascii=False, indent=1)
    for (d, p), v in sorted(res.items()):
        print(f"{d} {D(d):%a} {p} {v['tier']} | " + " | ".join(f"{c[0]}{c[1]}={','.join(c[3])}" for c in v["clues"]) + " || " + ", ".join(v["neutrals"]))
    print(len(res), "boards of", len(todo))
    if A.write:
        L = [f"\n# ===== {A.start} to {A.end}: assembled from clue_bank.py on {datetime.date.today()} =====\n"]
        for (d, p), v in sorted(res.items()):
            if (d, p) in PAST: continue
            L.append(f'board({d!r},{p!r},{v["tier"]!r},[\n' + "".join(f"  ({c[0]!r},{c[1]},{c[2]!r},{c[3]!r},\n   {c[4]!r}),\n" for c in v["clues"])
                     + "], hints={" + ",\n  ".join(f"{n!r}:{tuple(h)!r}" for n, h in v["hints"].items()) + f"}},\n  neutrals={v['neutrals']!r})\n")
        open(f"{ROOT}/daily_tools/boards_v2.py", "a").write("".join(L))
        print("added", len(L) - 1, "boards to boards_v2.py")
