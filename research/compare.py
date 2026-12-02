"""Compare niches collected with collect.py.

    python3 research/compare.py horror money business

For each niche: typical channel size, typical views per video, how small
channels (<100k subs) do, how often videos beat their own channel's median
by 3x, typical length, and the top outliers. Lifetime views, so older
videos look stronger; treat results as evidence, not a promise.
"""
import json
import os
import statistics as st
import sys

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def report(niche):
    rows = json.load(open(os.path.join(DATA, f"{niche}-videos.json")))
    meta = {m["channel"]: m for m in json.load(open(os.path.join(DATA, f"{niche}-channels.json")))}
    by = {}
    for r in rows:
        by.setdefault(r["channel"], []).append(r)
    meds = {c: st.median([x["views"] for x in v]) for c, v in by.items()}
    mult = [(x["views"] / meds[c] if meds[c] else 0, x) for c, v in by.items() for x in v]
    subs = [m["subs"] for m in meta.values() if m["subs"]]
    small = [c for c in by if meta[c]["subs"] and meta[c]["subs"] < 100000]
    lengths = [x["duration"] / 60 for x in rows if x.get("duration")]
    print(f"== {niche.upper()}: {len(by)} channels, {len(rows)} videos")
    if subs:
        print(f"   typical channel size: {st.median(subs):,.0f} subs")
    print(f"   typical views per video: {st.median(meds.values()):,.0f}")
    if small:
        print(f"   small channels (<100k): {len(small)}, typical views {st.median([meds[c] for c in small]):,.0f}")
    print(f"   videos beating their channel 3x+: {100 * sum(1 for m, _ in mult if m >= 3) / len(mult):.1f}%")
    if lengths:
        print(f"   typical length: {st.median(lengths):.1f} min")
    print("   top outliers:")
    for m, x in sorted(mult, key=lambda t: -t[0])[:8]:
        s = meta[x["channel"]]["subs"] or "?"
        print(f"     {m:6.1f}x {x['views']:>10,} views  subs={s}  {x['channel'][:20]} | {x['title'][:60]}")
    print()


if __name__ == "__main__":
    for n in sys.argv[1:] or ["horror", "money", "business"]:
        report(n)
