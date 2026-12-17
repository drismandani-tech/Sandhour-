# audio/

- `manifest.json` — catalogue of Suno songs (title, file, download date, Suno plan). Required for every song.
- `sfx-kit/` — SFX Kit by Wyzowl (CC0 1.0, https://github.com/wyzowl/sfx-kit, commit 92780e7).
- Song files are never committed. Upload them to the **draft** release `music-vault`.

Track entry format:

```json
{ "title": "Dunes of Amun", "file": "dunes-of-amun.mp3", "downloaded": "2026-12-17", "suno_plan": "Pro" }
```
