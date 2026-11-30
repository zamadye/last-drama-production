# 02 — Workflow Upload: Request, Gerbang, Kirim

## Perintah

```bash
cd ~/workspace/oddchapter
python3 tools/upload_zernio_muse.py --request queue/<EPISODE>.json            # DRY-RUN (default, tidak mengirim apa pun)
python3 tools/upload_zernio_muse.py --request queue/<EPISODE>.json --send     # KIRIM beneran
python3 tools/upload_zernio_muse.py --request queue/<EPISODE>.json --send --force        # abaikan gerbang duplikat
python3 tools/upload_zernio_muse.py --request queue/<EPISODE>.json --send --allow-legacy # lewati gerbang provenance (sadar penuh)
python3 tools/upload_zernio_muse.py --check-accounts                          # cek akun saja
```

Flag lain: `--media-dir` (default `~/workspace/oddchapter/media`; path master di request boleh absolut).

## Format request JSON

Satu file per pengiriman, di `~/workspace/oddchapter/queue/`. Templat: `queue/example.request.json`. Bentuk yang dipakai produksi Last Drama:

```json
{
  "episode": "EP4",
  "master_file": "long-drama/ep4/EP4-FULL.mp4",
  "expected_size": 182968282,
  "sha256": "<sha256 master final>",
  "thumbnail_file": "long-drama/ep4/EP4-THUMB.jpg",
  "remotion_provenance": { "renderer": "@remotion/renderer", "composition": "...", "render_manifest": "..." },
  "scheduled_for": null,
  "timezone": "Asia/Kuching",
  "youtube": {
    "title": "SEISI RUMAH PANIK!",
    "description": "...",
    "tags": ["..."],
    "category_id": "22",
    "visibility": "public",
    "made_for_kids": false,
    "contains_synthetic_media": true,
    "first_comment": "..."
  },
  "tiktok_account_id": "6b06a136798a52380097232d",
  "tiktok": { "caption": "...", "video_made_with_ai": true }
}
```

- `scheduled_for: null` + tanpa jadwal = `publishNow: true`. Bila diisi (ISO) → post terjadwal dengan `timezone` request.
- **Mode Drive langsung** (khas Muse): bila request hanya punya `drive_file_id`/`drive_url` tanpa file lokal, file TIDAK diunduh — link Drive diteruskan sebagai `mediaItems[].url` dan Zernio menyalinnya ke storage-nya sendiri. Konsekuensi: gerbang SHA-256/ukuran dilewati dengan peringatan tertulis.

## Gerbang validasi (fungsi `validate()` — semua harus lolos sebelum kirim)

1. Judul ada dan ≤100 karakter; deskripsi ≤5000 karakter; visibility ∈ {public, private, unlisted}.
2. Master ada; `expected_size` cocok byte-per-byte; **SHA-256 cocok dengan metadata**.
3. Thumbnail ada, **≤2 MB** (aturan repo ini; batas Zernio sendiri 10 MB), format JPG (PNG pernah bermasalah di Zernio — ada peringatan otomatis).
4. **Gerbang duplikat**: episode atau SHA-256 yang sama sudah ada di `published.json` → ditolak (bypass hanya dengan `--force` yang disengaja).
5. **Gerbang provenance**: master baru wajib punya `remotion_provenance`; master lama ditandai `legacy: true` atau dilewati sadar dengan `--allow-legacy`.

## Urutan kirim (saat `--send`)

1. `GET /accounts` — pastikan akun tujuan ada & aktif.
2. `POST /media/presign` `{filename, contentType, size}` → `{uploadUrl, publicUrl}` untuk MP4, lalu untuk thumbnail.
3. `PUT <uploadUrl>` — streaming via `curl --http1.1` (diperbaiki 2026-11-24 malam), Content-Type sama persis, **tanpa header Authorization** (sifat presigned URL; host storage tidak di-hardcode).
4. `HEAD <publicUrl>` — memastikan upload tidak gagal diam-diam.
5. `POST /posts` dengan header **`Idempotency-Key: sha256(sha_master + "|" + judul)`** — retry dalam 24 jam menghasilkan post yang sama, anti-duplikat di sisi server.
6. Respons post (ID + status per platform) dicatat ke `published.json`.

## Varian payload per platform (fungsi `build_payload()`)

| Varian | Syarat di request | Isi |
|---|---|---|
| **YouTube saja** | blok `youtube`, tanpa `tiktok_account_id` | `platforms=[youtube]`; `platformSpecificData`: title, visibility, categoryId (default "22"), madeForKids, containsSyntheticMedia, playlistId (bila ada), firstComment (bila ada — terkirim otomatis sebagai komentar pertama); `mediaItems[0].thumbnail` = publicUrl thumbnail; `tags` di top-level; `content` = deskripsi |
| **YouTube + TikTok sekaligus** | blok `youtube` + `tiktok_account_id` | Satu POST, dua entri platforms. TikTok wajib `tiktokSettings` lengkap: privacy_level `PUBLIC_TO_EVERYONE`, allow_comment true, allow_duet false, allow_stitch false, content_preview_confirmed true, express_consent_given true, `video_made_with_ai` (default true); caption TikTok masuk sebagai `customContent` entri TikTok |
| **TikTok saja** | `tiktok_account_id` tanpa blok `youtube`/`facebook_account_id` | Payload satu platform, pola sama seperti di atas (dipakai untuk potongan Shorts) |
| **Facebook saja** | `facebook_account_id` tanpa blok `youtube` | Feed post Page: `content` = caption FB, satu mediaItem video, `pageId` opsional, firstComment opsional |

## Pola pakai di produksi Last Drama

- **Video penuh**: varian YouTube saja (aturan distribusi user 2026-11-29).
- **Shorts funnel**: satu request per Short, varian YouTube + TikTok sekaligus dari file vertikal yang sama (contoh: `queue/EP4-SHORT-A-ZOOM.json` dst.).
- **Potongan FB**: request terpisah varian Facebook saja, hanya bila Page sudah reconnect.
- Setelah terbit, langkah manual user di YouTube Studio (Related Video untuk Shorts, pin komentar pertama) TIDAK bisa dilakukan via API/Zernio — selalu dicatat di paket rilis sebagai daftar manual.
