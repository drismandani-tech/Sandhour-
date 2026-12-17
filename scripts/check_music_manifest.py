#!/usr/bin/env python3
"""Fail if any requested track is missing from audio/manifest.json or lacks a paid Suno plan."""
import json, sys

PAID = {"pro", "premier"}

def main(tracks):
    m = json.load(open("audio/manifest.json"))
    by_file = {t.get("file"): t for t in m.get("tracks", [])}
    bad = []
    for f in tracks:
        t = by_file.get(f)
        if not t:
            bad.append(f"{f}: not in audio/manifest.json")
        elif str(t.get("suno_plan", "")).strip().lower() not in PAID:
            bad.append(f"{f}: no paid Suno plan recorded (Pro/Premier)")
        elif not t.get("title") or not t.get("downloaded"):
            bad.append(f"{f}: missing title or download date")
    if bad:
        print("Music manifest check FAILED:\n  " + "\n  ".join(bad))
        sys.exit(1)
    print(f"Music manifest OK ({len(tracks)} tracks)")

if __name__ == "__main__":
    main(sys.argv[1:])
