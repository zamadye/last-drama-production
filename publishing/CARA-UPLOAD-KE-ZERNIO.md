# Cara Upload ke Zernio — Jalur Muse (Dokumen Tunggal)

Ditulis 2026-12-02. Dokumen ini berdiri sendiri: satu-satunya rujukan yang dibutuhkan
untuk memahami dan menjalankan upload Last Drama lewat Zernio versi Muse.
Sumber kebenaran: script `~/workspace/oddchapter/tools/upload_zernio_muse.py` —
bila ada doc lama yang berbeda dari script, script yang menang (lihat catatan
"Koreksi atas doc lama" di akhir).

Ini BUKAN jalur GitHub Actions. Uploader berjalan langsung dari mesin Muse,
Python stdlib murni (tanpa pip install), dan menerbitkan ke akun-akun yang
terhubung di dashboard Zernio.

---

## 1. Gambaran singkat

Satu pengiriman = satu file request JSON + satu perintah. Uploader memvalidasi
semuanya secara lokal dulu (dry-run adalah default), baru menyentuh API Zernio.

```
Master MP4 + thumbnail JPG (lokal, di ~/workspace/oddchapter/...)
  → request JSON di ~/workspace/oddchapter/queue/<NAMA>.json
  → python3 tools/upload_zernio_muse.py --request queue/<NAMA>.json          (DRY-RUN)
  → python3 tools/upload_zernio_muse.py --request queue/<NAMA>.json --send   (KIRIM)
      1. GERBANG lokal: judul/deskripsi/visibility, master ada,
         ukuran + SHA-256 cocok metadata, thumbnail ≤2 MB,
         belum pernah terbit (published.json), provenance master
      2. GET  /accounts            verifikasi koneksi akun
      3. POST /media/presign       {filename, contentType, size} → {uploadUrl, publicUrl}
      4. PUT  <uploadUrl>          file mentah via curl --http1.1, TANPA Authorization (presigned)
      5. HEAD <publicUrl>          verifikasi upload tidak gagal diam-diam
      6. POST /posts               header Idempotency-Key = sha256(sha_master + "|" + judul)
  → Zernio menerbitkan ke akun terhubung (YouTube / TikTok / Facebook Page)
  → hasil dicatat ke ~/workspace/oddchapter/published.json
```

Ada satu mode khusus: **mode Drive langsung**. Bila request hanya memuat
`drive_file_id`/`drive_url` tanpa file lokal, file TIDAK diunduh — link share
Drive diteruskan langsung sebagai URL media dan Zernio menyalinnya ke
storage-nya sendiri saat post dibuat. Konsekuensinya: gerbang SHA-256/ukuran
dilewati, dengan peringatan tertulis dari uploader.

---

## 2. Prasyarat

### Kredensial — hanya lewat secure flow

- API key Zernio **tidak pernah** ditulis di file, chat, argumen perintah, atau
  log. User memasukkannya lewat secure flow ke koneksi terdaftar `custom.zernio`.
- Saat berjalan, uploader mengambil kredensial dari salah satu dari dua jalur:
  env `ZERNIO_API_KEY` (fallback `ZERNIO_KEY`) sebagai header `Bearer`, ATAU
  surrogate koneksi `custom.zernio` (host terdaftar: `zernio.com`,
  `media.zernio.com`). Nilai kredensial tidak pernah dicetak oleh script.
- Pelajaran 2026-11-25: dua key salah masuk lebih dulu — key pertama menunjuk
  akun yang ter-pause billing (HTTP 402), key kedua menunjuk akun orang lain.
  Karena itu akun yang benar **selalu diverifikasi lewat `GET /accounts`**
  sebelum kirim pertama dengan key baru:

```bash
python3 ~/workspace/oddchapter/tools/upload_zernio_muse.py --check-accounts
# atau helper read-only:
python3 ~/workspace/custom-connectors/custom.zernio/bin/zernio_api.py accounts
```

### Akun yang aktif saat ini

Sumber kebenaran: `~/workspace/oddchapter/zernio-account.json` (data non-rahasia).

| Platform | Akun | ID akun Zernio | Status |
|---|---|---|---|
| YouTube | **Last Drama** — @lastdrama-id, channel `UCsAOGcYHy7yO4WyOQSnNslA` | `6b06515792a922d567bca77b` | Aktif; izin `youtube.upload` OK |
| TikTok | **last drama** — @last_dramai | `6b06a136798a52380097232d` | Aktif; izin `video.publish`, `video.upload` |
| Facebook | Page **last drama** — page `1478292595370221` | `6b06e964f197de51405f90ad` | **TERPUTUS** — isActive=false (terakhir terverifikasi 2026-11-29; password Page berubah). Hanya user yang bisa reconnect di dashboard Zernio |

ID akun YouTube di request bisa datang dari tiga tempat, urutannya: env
`ZERNIO_YOUTUBE_ACCOUNT_ID` → field `youtube_account_id` di request →
`zernio-account.json`. Bila ketiganya kosong, `--send` berhenti sebelum memanggil
Zernio.

### Aturan distribusi (keputusan user 2026-11-29)

- **Video penuh hanya ke YouTube.**
- **Facebook & TikTok hanya menerima potongan pendek vertikal** (Shorts funnel).
- Selama Facebook terputus, tidak ada request FB yang disiapkan.

---

## 3. Anatomi request JSON

Satu file per pengiriman, disimpan di `~/workspace/oddchapter/queue/`.
Templat kosong: `queue/example.request.json`. Field-fieldnya:

### Field tingkat atas

| Field | Wajib? | Fungsi |
|---|---|---|
| `episode` | Ya (praktiknya) | Kode unik pengiriman (mis. `LONG-EP5`, `EP4-SHORT-A-ZOOM`). Dipakai gerbang duplikat dan dicatat ke ledger |
| `master_file` | Salah satu ini | Path file video lokal. Relatif terhadap `--media-dir` (default `~/workspace/oddchapter/media`), boleh juga absolut atau memakai `../` |
| `drive_file_id` / `drive_url` | Salah satu ini | Alternatif `master_file`: mode Drive langsung (lihat §1) |
| `expected_size` | Dianjurkan | Ukuran master dalam byte; gerbang menolak bila tidak cocok persis |
| `sha256` | Dianjurkan | SHA-256 master final; gerbang menolak bila tidak cocok. Juga bahan Idempotency-Key |
| `thumbnail_file` | Dianjurkan | Path JPG thumbnail kustom (gerbang: ada dan ≤2 MB — lihat §4) |
| `remotion_provenance` atau `provenance` | Untuk master baru | Gerbang provenance: master baru harus punya salah satu field ini; master lama ditandai `legacy: true`, atau gerbang dilewati sadar dengan `--allow-legacy` |
| `scheduled_for` | Tidak | `null` = terbit sekarang (`publishNow: true`). Bila diisi timestamp ISO → post terjadwal, disertai field `timezone` |
| `timezone` | Ikut jadwal | Zona waktu jadwal; standar produksi channel ini `Asia/Kuching` |
| `youtube_account_id` | Tidak | Override ID akun YouTube (lihat urutan di §2) |
| `tiktok_account_id` | Untuk kirim TikTok | Mengaktifkan entri TikTok dalam payload (sendiri atau bersama YouTube) |
| `facebook_account_id` | Untuk kirim FB saja | Mengaktifkan varian Facebook-only (Page harus sudah reconnect) |
| `tags` | Tidak | Alternatif lokasi tags (yang utama di dalam blok `youtube`) |

### Blok `youtube`

| Field | Fungsi di payload |
|---|---|
| `title` | Judul video. Gerbang: wajib ada, ≤100 karakter |
| `description` | Deskripsi. Gerbang: ≤5000 karakter. Menjadi `content` tingkat atas payload |
| `tags` | Array tag, dikirim di tingkat atas payload |
| `category_id` | Menjadi `categoryId` (string). Default script bila kosong: `"22"`; produksi Last Drama memakai `"1"` |
| `visibility` | `public` / `private` / `unlisted` (gerbang menolak nilai lain) |
| `made_for_kids` | Menjadi `madeForKids` (default false) |
| `contains_synthetic_media` | Menjadi `containsSyntheticMedia` — untuk konten AI channel ini: `true` |
| `first_comment` | Menjadi `firstComment`: terkirim otomatis sebagai komentar pertama saat post dibuat |
| `playlist_id` | Menjadi `playlistId` (atau dari env `ZERNIO_PLAYLIST_ID`) |

### Blok `tiktok` (bila `tiktok_account_id` ada)

| Field | Fungsi |
|---|---|
| `caption` | Caption TikTok — dikirim sebagai `customContent` entri TikTok (payload tingkat atas tetap berisi deskripsi YouTube) |
| `video_made_with_ai` | Label konten AI TikTok; default script `true` — untuk channel ini selalu `true` |

Uploader melengkapi sendiri `tiktokSettings` yang wajib menurut API Zernio:
`privacy_level` (default `PUBLIC_TO_EVERYONE`), `allow_comment` (default true),
`allow_duet` (default false), `allow_stitch` (default false),
`content_preview_confirmed: true`, `express_consent_given: true`,
`video_made_with_ai` dari blok di atas.

### Blok `facebook` (varian FB saja)

`caption` menjadi `content` post; `page_id` opsional menjadi `pageId`;
`first_comment` opsional menjadi `firstComment`. Varian ini aktif hanya bila
request memuat `facebook_account_id` TANPA blok `youtube`.

### Contoh nyata (dipadatkan dari `queue/LONG-EP5.json` — EP05 terbit 2026-12-02)

```json
{
  "episode": "LONG-EP5",
  "master_file": "../long-drama/ep5/EP5-ASIS-FULL.mp4",
  "expected_size": 74129301,
  "sha256": "0968170eb08310a28fc9404403af465cf6d8726466313cd803a3287ec28659cb",
  "thumbnail_file": "../long-drama/ep5/EP5-ASIS-THUMB.jpg",
  "provenance": "AI-generated EP05 'Dititipkan ke Panti' … published AS-IS per explicit user order 2026-12-02 … (teks lengkap di file aslinya)",
  "scheduled_for": null,
  "timezone": "Asia/Kuching",
  "youtube_account_id": "6b06515792a922d567bca77b",
  "youtube": {
    "title": "DITITIPKAN KE PANTI! Ibu Pergi Tanpa Melawan",
    "description": "Vania mendaftarkan Bu Lastri ke Panti Wulan Asri. … BERSAMBUNG — Bagian 1 …",
    "tags": ["ibu dititipkan ke panti", "menantu dan mertua", "drama keluarga indonesia", "…"],
    "category_id": "1",
    "visibility": "public",
    "made_for_kids": false,
    "contains_synthetic_media": true,
    "first_comment": "Formulir itu sudah ditandatangani — termasuk klausul 'tak usah dikabari'. …"
  }
}
```

Perhatikan: request ini lolos gerbang provenance dengan field `provenance`
teks bebas (bukan `remotion_provenance`) — script menerima salah satu dari
keduanya.

---

## 4. Langkah demi langkah persis

```bash
cd ~/workspace/oddchapter
python3 tools/upload_zernio_muse.py --request queue/<NAMA>.json            # 1. dry-run
python3 tools/upload_zernio_muse.py --request queue/<NAMA>.json --send     # 2. kirim
```

Flag lain: `--media-dir <folder>` (default `~/workspace/oddchapter/media`),
`--force`, `--allow-legacy`, `--check-accounts`.

### Langkah 1 — Dry-run (default, tanpa `--send` TIDAK ada yang terkirim)

Uploader menjalankan fungsi `validate()` dan mencetak payload persis yang akan
dikirim, plus Idempotency-Key-nya. Tidak ada satu panggilan API pun di tahap
ini. Gerbang yang diperiksa (semua harus lolos; satu gagal = berhenti):

1. **Judul** ada dan ≤100 karakter; **deskripsi** ≤5000 karakter;
   **visibility** ∈ {public, private, unlisted}.
2. **Master ada** di path yang ditulis request.
3. **Ukuran cocok**: `expected_size` sama byte-per-byte dengan file di disk.
4. **SHA-256 cocok**: hash file di disk sama dengan field `sha256` di request.
   Inilah gerbang yang mencegah file salah terkirim (lihat §7).
5. **Thumbnail**: bila ditulis, harus ada dan **≤2 MB** (aturan repo ini;
   batas Zernio sendiri 10 MB menurut docstring script). Bukan JPG hanya
   memicu *peringatan* (PNG pernah bermasalah di Zernio), bukan penolakan.
   Tanpa thumbnail kustom juga hanya peringatan.
6. **Provenance**: master baru wajib `remotion_provenance` atau `provenance`;
   pengecualian hanya `legacy: true` di request atau flag `--allow-legacy`.
7. **Gerbang duplikat**: `episode` yang sama ATAU SHA-256 yang sama sudah ada
   di `published.json` → ditolak.

Mode Drive langsung melewati gerbang 3–4 dengan peringatan tertulis (hash dan
ukuran tidak bisa diverifikasi dari link).

### Langkah 2 — `--send`

Urutan persis di dalam script (dicetak sebagai [1/4]–[4/4]):

1. Cek kredensial ada dan ID akun YouTube diketahui; berhenti bila tidak.
2. **[1/4] `GET /accounts`** — verifikasi koneksi hidup.
3. **[2/4] Upload master**: `POST /media/presign` dengan
   `{filename, contentType, size}` (contentType ditebak dari ekstensi; ekstensi
   tak dikenal ditolak) → `PUT` file ke `uploadUrl` → `HEAD publicUrl` harus
   200, kalau tidak upload dianggap gagal dan presign diulang dari awal.
   (Mode Drive: langkah ini dilewati, link diteruskan.)
4. **[3/4] Upload thumbnail** dengan pola presign → PUT → HEAD yang sama
   (dilewati bila tanpa thumbnail kustom).
5. **[4/4] `POST /posts`** dengan payload per §3 dan header
   **`Idempotency-Key: sha256(sha_master + "|" + judul)`** (untuk mode Drive,
   bahan hash-nya adalah link Drive). Kunci ini deterministik: master + judul
   yang sama selalu menghasilkan kunci yang sama, sehingga pengiriman ulang
   yang tidak disengaja dikenali sebagai pengiriman yang sama.
6. Respons post ditambahkan sebagai entri baru ke `published.json`:
   `{episode, title, sha256, zernio_post_id, status, platforms}`.

### PUT memakai curl `--http1.1` — alasan teknisnya

PUT satu-kali-tulis bawaan Python (urllib) pernah gagal di storage presigned
(R2) dengan `ssl.SSLEOFError` setelah ±10 menit. Karena itu script memanggil
`curl` dengan:

- `--http1.1` dan `--data-binary @<file>` — streaming dari disk, tidak memuat
  file ke RAM;
- header `Content-Type` sama persis dengan yang diminta presign, dan header
  `Expect:` dikosongkan — curl mengirim `Expect: 100-continue` untuk body
  besar, dan header itu tidak ikut ditandatangani di URL presigned (pernah
  menyebabkan PUT ditolak 403; diperbaiki 2026-11-25);
- **tanpa header Authorization** — memang sifat URL presigned;
- `--retry 3 --retry-all-errors --retry-delay 5`, `--connect-timeout 30`,
  `--max-time 1800`;
- body respons disimpan dan dicetak bila gagal — isi XML error
  (`SignatureDoesNotMatch` vs `AccessDenied`) adalah satu-satunya cara
  membedakan penyebab 403. URL presigned sendiri tidak pernah dicetak
  (mengandung signature).

### `--force` — dan kapan TIDAK boleh dipakai

`--force` hanya mematikan gerbang duplikat (butir 7 di atas). Ia **tidak**
melewati gerbang lain. Pakai hanya bila duplikat itu memang disengaja dan
disetujui user — contoh sah: menerbitkan versi perbaikan resmi yang SHA-nya
kebetulan sama, atau mengirim ulang episode yang entri ledger-nya memang
dimaksudkan ganda. Jangan pernah memakai `--force` untuk "mengakali" penolakan
yang belum dipahami: penolakan duplikat hampir selalu berarti file itu sudah
pernah terbit.

---

## 5. Verifikasi sesudah kirim

Kirim tidak dianggap selesai dari respons POST saja. Urutan verifikasinya:

1. **Ledger**: entri baru ada di `~/workspace/oddchapter/published.json`
   (uploader menulisnya otomatis sesudah POST berhasil).
2. **Read-back API read-only**:
   `python3 ~/workspace/custom-connectors/custom.zernio/bin/zernio_api.py posts`
   — cocokkan ID post, platform, dan status dengan respons saat kirim
   (output helper diawali baris `HTTP 200` sebelum JSON). Status bisa mulai
   sebagai `publishing` dan berubah menjadi `published`; tunggu dan baca ulang,
   jangan membuat post kedua.
3. **URL hasil** dibuka/dilaporkan ke user dengan link.

### Bukti ujung-ke-ujung: EP05 (2026-12-02)

- Request: `queue/LONG-EP5.json` (contoh di §3) — dry-run lolos semua gerbang,
  lalu `--send`.
- Master: `EP5-ASIS-FULL.mp4`, 74.129.301 byte,
  SHA-256 `0968170e…5987ec28659cb` (persis seperti di request).
- Hasil: Zernio post id **`6b0f67ad9bf350607ea782ba`**, status **published**,
  tercatat di `published.json`, terkonfirmasi lewat read-back API.
- Video: **https://www.youtube.com/watch?v=O0CecK6_Xrc** —
  "DITITIPKAN KE PANTI! Ibu Pergi Tanpa Melawan", YouTube saja, sesuai aturan
  distribusi.

Ledger saat dokumen ini ditulis berisi 31 entri — dari BEKAL-01 (2026-11-25)
sampai EP05 — semuanya lewat alur yang sama.

---

## 6. Alur Shorts (potongan funnel)

Mekanisme upload-nya **sama persis** (request JSON + uploader yang sama);
yang berbeda adalah file dan isi request-nya:

- **File**: potongan vertikal 1080×1920 **zoom penuh** (frame 16:9 diskalakan
  mengisi 9:16, tanpa latar blur), subtitle besar dirender via Remotion,
  dipotong berhenti **sebelum payoff**. File ini yang menjadi `master_file`
  request Short — dengan `expected_size` + `sha256` milik file vertikal itu
  sendiri, bukan master panjangnya.
- **Satu request per Short**, varian **YouTube + TikTok sekaligus**: blok
  `youtube` + `tiktok_account_id` dalam satu `POST /posts`. Judul YouTube
  Short memakai pola `<kalimat hook> | EPxx Last Drama`.
- **CTA** "FULL STORY CEK YOUTUBE INI" + URL video penuh masuk ke caption
  TikTok (`tiktok.caption` → `customContent`) dan ke komentar pertama.
  `video_made_with_ai: true` selalu terpasang untuk TikTok.
- **Komentar pertama** YouTube dikirim otomatis lewat `first_comment`
  (mengarahkan ke video penuh).
- **Yang tetap manual**: menyetel **Related Video** Short → video panjang dan
  **pin komentar pertama** hanya bisa dilakukan user di YouTube Studio —
  Zernio/API tidak menyediakan keduanya. Keduanya selalu dicatat sebagai
  langkah manual di paket rilis.
- Contoh nyata di ledger: `EP4-SHORT-A-ZOOM` s.d. `EP4-SHORT-D-ZOOM`
  (empat Short EP04, terbit 2026-11-30, YouTube Shorts + TikTok dari file
  vertikal yang sama).

Catatan Facebook: potongan FB memakai varian Facebook-only (§3) dan request
terpisah — dan hanya disiapkan bila Page sudah reconnect (saat ini terputus).

---

## 7. Batasan & kegagalan yang dikenal

| Hal | Kenyataannya |
|---|---|
| Unpublish TikTok | **Zernio tidak bisa** menarik/menghapus post TikTok yang sudah live. File salah yang terlanjur terbit hanya bisa digantikan post baru |
| Related Video & pin komentar | Tidak bisa via Zernio/API — manual oleh user di YouTube Studio |
| HTTP 402 | Akun Zernio ter-pause billing. Berhenti; itu wilayah user (Muse tidak membayar) |
| HTTP 401/403 | Cek dulu jalur request (surrogate/host terdaftar/Bearer). Bila request terbukti benar dan tetap ditolak → key salah/kedaluwarsa: user memasukkan key baru lewat secure flow, lalu verifikasi `GET /accounts`. Jangan mengulang kirim membabi buta. Riwayat: key kedua pada 2026-11-25 menunjuk akun orang lain (RameFrame) — gejalanya mirip 403 di PUT presigned |
| Facebook isActive=false | Page terputus (password berubah). Cek status akun sebelum menyiapkan potongan FB apa pun; reconnect hanya oleh user di dashboard Zernio |
| Kirim gagal/timeout di tengah | **Jangan langsung kirim ulang.** Baca state dulu (`zernio_api.py posts` + `published.json`) — kirim pertama mungkin sebenarnya berhasil. Idempotency-Key membuat POST ulang untuk master+judul yang sama aman dikenali sebagai pengiriman yang sama |
| Status `publishing` berkepanjangan | Tunggu dan verifikasi ulang lewat read-back; jangan buat post kedua |
| Thumbnail PNG | Rawan error di Zernio — selalu JPG ≤2 MB |
| Helper `zernio_api.py` | Read-only (`accounts`, `profiles`, `posts`). Semua penulisan hanya lewat uploader |

---

## 8. Aturan keras

1. **Muse tidak pernah membayar Zernio** — billing, langganan, dan reconnect
   akun adalah urusan user.
2. **Tidak menerbitkan apa pun yang belum dilihat user.** Yang dikirim adalah
   paket rilis (master + judul + thumbnail) yang sudah dilihat dan disetujui
   user; `--send` tidak pernah jalan atas inisiatif sendiri.
3. **Satu file salah kirim ke TikTok tidak bisa ditarik.** Karena itu sebelum
   `--send` SHA-256 di request wajib cocok dengan master final yang sudah
   dilihat user (gerbang §4 butir 4). Pelajarannya insiden 2026-11-29: potongan
   EP02 sempat terbit di TikTok dari file pra-V4 yang salah; user yang
   menangkapnya, dan perbaikannya adalah post baru, bukan penarikan.
4. **Default selalu dry-run.** Tanpa flag `--send`, tidak ada satu byte pun
   yang meninggalkan mesin.
5. **Kredensial tidak pernah dicetak** — tidak di doc ini, tidak di log,
   tidak di chat. ID akun di §2 adalah data non-rahasia dari
   `zernio-account.json`.

---

## Koreksi atas doc lama

Script (`upload_zernio_muse.py`) adalah kebenaran utama; hal-hal berikut di
doc/konektor lama sudah tidak akurat dan doc ini memperbaikinya:

1. **CONNECTOR.md** (`~/workspace/custom-connectors/custom.zernio/CONNECTOR.md`)
   masih menyebut ID akun YouTube lama `6ae9fd7d6035f96af3cefd8c` — itu set akun
   SEBELUM key yang benar masuk. Yang berlaku: `6b06515792a922d567bca77b`
   (Last Drama, @lastdrama-id) dari `zernio-account.json`.
2. **CONNECTOR.md** juga menyatakan uploader "belum teruji ke API live" —
   basi: sejak terbitan pertama 2026-11-25, alur ini sudah menerbitkan 31 post
   tercatat di `published.json` (BEKAL-01/02/03, EP01–EP05, Shorts EP04,
   Geng Sebelah Part 1, dst.).
3. **02-WORKFLOW-UPLOAD.md** menulis master baru "wajib punya
   `remotion_provenance`" — script sebenarnya menerima `remotion_provenance`
   **atau** `provenance` teks bebas (bukti: `LONG-EP5.json` lolos gerbang
   hanya dengan `provenance`).
4. **02-WORKFLOW-UPLOAD.md / README.md** menyebut retry Idempotency-Key aman
   "dalam 24 jam" — jendela 24 jam itu tidak tertulis di script mana pun;
   yang dijamin script hanyalah kuncinya deterministik dari
   SHA master + judul. Perlakukan angka 24 jam sebagai perilaku sisi Zernio
   menurut doc lama, bukan fakta terverifikasi dari kode.
5. **queue/example.request.json** memakai `"timezone": "Asia/Jakarta"` —
   standar produksi channel ini adalah `Asia/Kuching`; samakan sebelum
   memakai templat itu untuk jadwal apa pun. (Field lain di templat memang
   placeholder — `expected_size: 0` dan `sha256: ""` akan gagal gerbang bila
   dipakai mentah.)
