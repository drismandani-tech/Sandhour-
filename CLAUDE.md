# CLAUDE.md — Sandhour

Sandhour adalah channel musik ambient bertema peradaban kuno (Mesir, gurun Arab, dll).
**Bahasa Inggris (AS), target penonton Amerika Serikat.** Repo ini **public**.

## Awal setiap sesi

1. Salin `.claude/youtube/voice.md` ke `~/.claude/youtube/voice.md`
   (`mkdir -p ~/.claude/youtube && cp .claude/youtube/voice.md ~/.claude/youtube/voice.md`).
   Skill yt-* membaca file itu.
2. Pakai `/remotion-best-practices` setiap membuat atau mengubah komposisi Remotion.

## Skill & tools terpasang

- Remotion skills (`npx skills add remotion-dev/skills`) → `.claude/skills/remotion-*`
- youtube-agent-skill (MIT, Jake Schincariol): **hanya** yt-script, yt-package, yt-viral,
  yt-retention, yt-plan. yt-edit dan yt-shorts sengaja TIDAK dipasang.
- Earshot (`npx skills add Leonxlnx/earshot`) → `.claude/skills/earshot`, `.claude/skills/real-sound`.
  Di workflow: `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`.
- SFX Kit (Wyzowl, CC0) → `audio/sfx-kit/`.

## Secrets

- Pakai `${{ secrets.PIXABAY_API_KEY }}` dan `${{ secrets.COVERR_API_KEY }}` lewat `env:` di workflow.
- DILARANG menulis/print key di kode, log, commit, atau chat. Jangan pernah `echo` env berisi key.
- Jangan commit `.env`, token, atau key. Repo ini public.

## ATURAN UMUM

- **Footage**, urutan sumber: Pixabay → Coverr (maks 50 request/jam, wajib cache, HANYA footage
  asli, tolak yang berlabel AI) → NASA Images (tanpa logo NASA) → Wikimedia Commons →
  Internet Archive (dua terakhir hanya CC0 / Public Domain / CC-BY).
- **Suara**, urutan sumber: Pixabay → `audio/sfx-kit` → Earshot → Openverse (lisensi komersial saja).
- **Aset boleh**: Kenney, Quaternius, KayKit, Poly Haven, ambientCG, Open Peeps, Poly Pizza
  (CC0/CC-BY). **DILARANG**: NC, CC-BY-SA, Humaaans, materi berhak cipta, karakter milik orang lain.
- CC-BY dicatat di `CREDITS.md` + deskripsi video.
- File stok TIDAK di-commit (`.gitignore`); commit manifest saja (`footage/manifest.json`:
  sumber, ID, lisensi, URL).
- Safe zone Shorts: teks x 8–82%, y ≤ 76%; tokoh di atas garis 65%.
- Render via GitHub Actions (`--gl=swangle`). Render penuh → GitHub Release berisi video +
  `UPLOAD.txt` (judul, deskripsi, tag, kredit, catatan "Altered or synthetic content" bila perlu).
- Hindari konten template massal: tiap video harus beda naskah, visual, dan sudut cerita.
- Folder `karakter/` (kalau ada) masih DRAF: jangan dipakai di video, jangan diubah,
  jangan dihapus, kecuali diminta.

## KHUSUS REPO INGGRIS

- Semua teks layar, narasi, judul, deskripsi, tag: bahasa Inggris (AS).
- Topik dan contoh relevan untuk penonton AS.

## KHUSUS REPO SANDHOUR

- **Musik** dari Suno yang dibuat dan diunduh pemilik saat berlangganan Pro/Premier.
  Catat setiap lagu di `audio/manifest.json` (judul, file, tanggal unduh, paket Suno).
  Lagu tanpa catatan paket berbayar → JANGAN dipakai (`scripts/check_music_manifest.py` menolaknya).
- File lagu TIDAK di-commit. Simpan sebagai aset di GitHub Release **DRAFT** bertag `music-vault`
  (tidak terlihat publik); workflow mengunduhnya pakai `GITHUB_TOKEN`.
- **Video panjang (1–3 jam)**: render di Remotion hanya LOOP visual mulus 30–60 detik, lalu
  perpanjang dengan ffmpeg (`-stream_loop`) dan gabungkan lagu dengan crossfade
  (`scripts/build_long.py`). Jangan render berjam-jam di Remotion (batas job Actions 6 jam).
- **Visual**: gerakan lambat dan tenang (pasir, angin, cahaya obor, bintang, reruntuhan, oasis).
  Tanpa teks di tengah layar; judul cukup di awal beberapa detik. Ambience (angin, api, air)
  boleh ditambahkan pelan.
- Setiap video wajib punya adegan visual, daftar lagu, dan judul yang beda.
  Tulis tracklist + timestamp di deskripsi (`tracklist.txt` dibuat otomatis).
- **Shorts**: potongan 30–60 detik terbaik dari video panjang + teks ajakan ke video lengkap.

## Struktur

- `.github/workflows/render.yml` — render loop → perpanjang → Release + UPLOAD.txt
- `scripts/build_long.py` — crossfade lagu + loop visual + tracklist
- `scripts/check_music_manifest.py` — validasi lagu berbayar
- `audio/manifest.json`, `footage/manifest.json`, `CREDITS.md`
