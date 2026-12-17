#!/usr/bin/env python3
"""Build a 1–3 h Sandhour video without rendering hours in Remotion.

1. Chain the songs with acrossfade (crossfade seconds = --xfade).
2. Loop the short seamless Remotion visual (-stream_loop) to the music length.
3. Write tracklist.txt with YouTube timestamps (for the description / UPLOAD.txt).

Usage: build_long.py --loop out/loop.mp4 --out out/long.mp4 --xfade 6 music/a.mp3 music/b.mp3 ...
"""
import argparse, json, subprocess, sys

def duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "json", path])
    return float(json.loads(out)["format"]["duration"])

def ts(sec):
    sec = int(sec)
    h, r = divmod(sec, 3600); m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--loop", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--xfade", type=float, default=6.0)
    ap.add_argument("songs", nargs="+")
    a = ap.parse_args()

    m = json.load(open("audio/manifest.json"))
    titles = {t["file"]: t["title"] for t in m.get("tracks", [])}

    # 1) crossfaded music bed
    inputs, start, lines = [], 0.0, []
    for i, s in enumerate(a.songs):
        inputs += ["-i", s]
        name = s.split("/")[-1]
        lines.append(f"{ts(start)} {titles.get(name, name)}")
        start += duration(s) - (a.xfade if i < len(a.songs) - 1 else 0)
    if len(a.songs) == 1:
        filt = "[0:a]anull[aout]"
    else:
        filt, prev = [], "[0:a]"
        for i in range(1, len(a.songs)):
            lab = "[aout]" if i == len(a.songs) - 1 else f"[a{i}]"
            filt.append(f"{prev}[{i}:a]acrossfade=d={a.xfade}:c1=tri:c2=tri{lab}")
            prev = lab
        filt = ";".join(filt)
    subprocess.check_call(["ffmpeg", "-y", *inputs, "-filter_complex", filt, "-map", "[aout]",
                           "-c:a", "aac", "-b:a", "320k", "music_bed.m4a"])

    # 2) loop visual to music length, no re-encode of video
    total = duration("music_bed.m4a")
    subprocess.check_call(["ffmpeg", "-y", "-stream_loop", "-1", "-i", a.loop, "-i", "music_bed.m4a",
                           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy",
                           "-t", f"{total:.3f}", "-movflags", "+faststart", a.out])

    # 3) tracklist
    open("tracklist.txt", "w").write("\n".join(lines) + "\n")
    print(f"Built {a.out} ({ts(total)}), {len(a.songs)} tracks")

if __name__ == "__main__":
    sys.exit(main())
