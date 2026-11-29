"""Find the exact YouTube videos behind the app's video buttons.

The grammar pages have buttons such as "Easy German on this topic" or
"Explained in Arabic". Instead of sending the learner to a YouTube search,
the app plays a chosen video inside the app. This script runs the same
searches the app used to open and keeps the top results, so every button
has real videos to play. It also finds each linked channel's uploads list.

We store only video ids and titles; the videos play in YouTube's own
embedded player.

Run (needs network access to YouTube and `pip install yt-dlp`):
    python content/pipeline/videos.py            # add what is missing
    python content/pipeline/videos.py --refresh  # search everything again

Writes app/assets/content/videos.json:
    {"searches": {key: [{"id", "title", "channel"}...]},
     "channels": {"@EasyGerman": "UU..."}}
Keys match lib/features/video/video_picks.dart:
    "yt|<search_query>" for a YouTube search,
    "@Handle|<query>" for a search inside one channel.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
APP = os.path.join(ROOT, "app")
OUT = os.path.join(APP, "assets", "content", "videos.json")

LANG_EN = {"de": "German", "es": "Spanish", "nl": "Dutch"}
NATIVE = {
    "de": "Deutsch erklärt",
    "nl": "Nederlands uitleg",
    "es": "español explicación",
}
# The three flavours of YouTubeCard.searchUrl in grammar_view.dart.
FLAVOURS = ["grammar شرح بالعربي", "grammar explained"]
CHANNEL_NAMES = {"@EasyGerman": "Easy German", "@CyberGerman": "CyberGerman"}
KEEP = 4


def clean(topic: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[()]", " ", topic)).strip()


LANG_AR = {"de": "الألمانية", "es": "الإسبانية", "nl": "الهولندية"}
# What we actually search for each button: better words than the app's
# old search link, which is only the key.
LEARN = {
    "de": "Deutsch lernen Grammatik",
    "es": "aprender español gramática",
    "nl": "Nederlands leren grammatica",
}


def short(topic: str) -> str:
    """The topic up to its first ':' ';' or '.', e.g. 'Accusative'."""
    return re.split(r"[:;.]", topic)[0].strip()


def wanted() -> tuple[dict[str, dict], set[str]]:
    """Every search key the app can ask for, with the queries to try for it
    (best first), and every channel handle."""
    searches: dict[str, dict] = {}
    for path in sorted(glob.glob(os.path.join(APP, "assets/content/*/*.json"))):
        lang = os.path.basename(os.path.dirname(path))
        if lang not in LANG_EN:
            continue
        pack = json.load(open(path, encoding="utf-8"))
        for point in pack.get("grammar") or []:
            title = point["title"]
            topic = title.get("en") or next(iter(title.values()))
            ar = title.get("ar") or ""
            c, s = clean(topic), clean(short(topic))
            en = LANG_EN[lang]
            explained = f"{c} {en} grammar explained"
            tries = {
                "grammar شرح بالعربي": [
                    f"شرح {ar} اللغة {LANG_AR[lang]}",
                    f"{s} {en} شرح بالعربي",
                    f"تعلم اللغة {LANG_AR[lang]} {ar}",
                ],
                "grammar explained": [explained, f"{s} {en} grammar"],
                NATIVE[lang]: [f"{c} {LEARN[lang]}", f"{s} {LEARN[lang]}"],
            }
            for flavour, qs in tries.items():
                key = f"yt|{c} {en} {flavour}".strip()
                searches[key] = {"kind": "yt", "queries": qs, "backup": None}
            if lang == "de":
                for handle in CHANNEL_NAMES:
                    searches[f"{handle}|{c}"] = {
                        "kind": "channel",
                        "handle": handle,
                        "queries": list(dict.fromkeys([c, s])),
                        # Nothing on that channel: play the general pick.
                        "backup": f"yt|{c} {en} grammar explained",
                    }
    handles = set(CHANNEL_NAMES)
    for path in glob.glob(os.path.join(APP, "lib/**/*.dart"), recursive=True):
        text = open(path, encoding="utf-8").read()
        handles.update(re.findall(r"youtube\.com/(@[A-Za-z0-9_.-]+)", text))
    return searches, handles


def ytdlp(url: str, n: int) -> list[dict]:
    cmd = [
        sys.executable, "-m", "yt_dlp", "--flat-playlist", "--skip-download",
        "--no-warnings", "-I", f"1:{n}", "-J", url,
    ]
    for attempt in range(3):
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if r.returncode == 0 and r.stdout.strip():
            data = json.loads(r.stdout)
            return [e for e in data.get("entries") or [] if e]
        time.sleep(2 + attempt * 3)
    print(f"  failed: {url}: {r.stderr.strip()[:200]}", file=sys.stderr)
    return []


def pick(entries: list[dict], channel: str | None = None) -> list[dict]:
    out = []
    for e in entries:
        vid = e.get("id") or ""
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
            continue  # a channel or playlist result, not a video
        name = e.get("channel") or e.get("uploader") or ""
        if channel and CHANNEL_NAMES[channel].lower() not in name.lower():
            continue
        out.append({"id": vid, "title": e.get("title") or "", "channel": name})
        if len(out) == KEEP:
            break
    return out


def search(spec: dict) -> list[dict]:
    from urllib.parse import quote_plus

    for q in spec["queries"]:
        if not q.strip():
            continue
        if spec["kind"] == "yt":
            found = pick(ytdlp(f"ytsearch{KEEP + 4}:{q}", KEEP + 4))
        else:
            handle = spec["handle"]
            found = pick(
                ytdlp(
                    f"https://www.youtube.com/{handle}/search?query={quote_plus(q)}",
                    KEEP + 4,
                ),
                handle,
            ) or pick(ytdlp(f"ytsearch15:{CHANNEL_NAMES[handle]} {q}", 15), handle)
        if found:
            return found
    return []


def uploads(handle: str) -> str | None:
    cmd = [
        sys.executable, "-m", "yt_dlp", "--flat-playlist", "--skip-download",
        "--no-warnings", "-I", "1", "--print", "playlist_channel_id",
        f"https://www.youtube.com/{handle}/videos",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    cid = (r.stdout.strip().splitlines() or [""])[0]
    if cid.startswith("UC"):
        return "UU" + cid[2:]
    print(f"  no channel id for {handle}: {r.stderr.strip()[:200]}", file=sys.stderr)
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="only N searches (testing)")
    args = ap.parse_args()

    old = {"searches": {}, "channels": {}}
    if os.path.exists(OUT) and not args.refresh:
        old = json.load(open(OUT, encoding="utf-8"))
    searches, handles = wanted()
    todo = [k for k in searches if not old["searches"].get(k)]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(searches)} searches, {len(todo)} to run; {len(handles)} channels")

    results = dict(old["searches"])
    with ThreadPoolExecutor(max_workers=4) as pool:
        for i, (k, found) in enumerate(
            zip(todo, pool.map(lambda k: search(searches[k]), todo)), 1
        ):
            results[k] = found
            if i % 25 == 0:
                print(f"  {i}/{len(todo)}")

    channels = dict(old.get("channels") or {})
    for h in sorted(handles):
        if not channels.get(h):
            if u := uploads(h):
                channels[h] = u

    for k, spec in searches.items():
        if not results.get(k) and spec["backup"]:
            results[k] = results.get(spec["backup"]) or []
    data = {
        "searches": {k: results[k] for k in sorted(searches) if results.get(k)},
        "channels": dict(sorted(channels.items())),
    }
    missing = [k for k in searches if not data["searches"].get(k)]
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"wrote {OUT}: {len(data['searches'])} searches, "
          f"{len(channels)} channels, {len(missing)} with no video")
    for k in missing[:20]:
        print("  none:", k)


if __name__ == "__main__":
    main()
