"""Collect public YouTube data for one niche (free, no API key, no login).

    pip install yt-dlp
    python3 research/collect.py money "uk money saving tips|personal finance uk|isa explained uk"

Searches each query, takes up to 30 channels, reads each channel's last 15
long-form uploads (title, views, length) and writes
research/data/<niche>-videos.json and research/data/<niche>-channels.json.
Public listings only; never logs in.
"""
import json
import os
import subprocess
import sys

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
YT = [sys.executable, "-m", "yt_dlp", "--flat-playlist", "-J", "--no-warnings"]


def run(args, timeout=120):
    try:
        out = subprocess.run(YT + args, capture_output=True, text=True, timeout=timeout).stdout
        return json.loads(out) if out.strip() else {}
    except (subprocess.TimeoutExpired, json.JSONDecodeError):
        return {}


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    niche, queries = sys.argv[1], [q.strip() for q in sys.argv[2].split("|") if q.strip()]
    channels = {}
    for q in queries:
        for e in run([f"ytsearch25:{q}"]).get("entries") or []:
            cid = e.get("channel_id")
            if cid and cid not in channels:
                channels[cid] = e.get("channel")
    rows, meta = [], []
    for cid, name in list(channels.items())[:30]:
        d = run(["--playlist-end", "15", f"https://www.youtube.com/channel/{cid}/videos"])
        ents = [e for e in (d.get("entries") or []) if e.get("view_count") is not None]
        if not ents:
            continue
        meta.append({"channel": name, "subs": d.get("channel_follower_count"), "videos_seen": len(ents)})
        rows += [{"channel": name, "title": e.get("title"), "views": e.get("view_count"),
                  "url": e.get("url"), "duration": e.get("duration")} for e in ents]
    os.makedirs(OUT_DIR, exist_ok=True)
    json.dump(rows, open(os.path.join(OUT_DIR, f"{niche}-videos.json"), "w"), indent=1)
    json.dump(meta, open(os.path.join(OUT_DIR, f"{niche}-channels.json"), "w"), indent=1)
    print(f"{niche}: {len(meta)} channels, {len(rows)} videos")


if __name__ == "__main__":
    main()
