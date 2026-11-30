# PAKET RILIS EP04 — "Ibu Pergi Jam 5 Pagi" (Serial Ibu Pembantu)

**Status: VIDEO PENUH SUDAH TERBIT di YouTube (2026-11-30 06:26 Kuching) — lihat bagian "Hasil penerbitan" di bawah.**
Short A/Short B BELUM dikirim (menunggu sisipan URL EP04 ke caption TikTok + konfirmasi user). Facebook tidak disentuh (akun Zernio masih terputus).
Disiapkan 2026-11-30 (Kuching).

## Hasil penerbitan video penuh (perintah user "post sekarang", 2026-11-30 06:24 Kuching)

- **Judul final (keputusan user): "SEISI RUMAH PANIK!"** — `queue/LONG-EP4.json` diperbarui (judul saja yang berubah; deskripsi + firstComment tetap seperti yang disiapkan). Thumbnail: **EP4-THUMB.jpg** (utama, teks IBU/PERGI/TANPA PAMIT). publishNow, YouTube SAJA.
- Dry-run ulang setelah perubahan judul: **LOLOS semua gerbang** (ukuran + SHA-256 master cocok, thumbnail ≤2 MB, provenance terisi, belum ada di published.json). Idempotency-Key baru: `3d20ff27a6e6022b7a5e2400cca69fb8a14d458fc706c6ac4c9ff6e3453781a1`.
- `--send` dijalankan SATU KALI → HTTP 201 "Post published successfully". **Zernio post id: `6b0ca677027d68fdc5385d8d`**, status **published**, akun YouTube Last Drama (@lastdrama-id, `6b06515792a922d567bca77b`), publishedAt 2026-11-29T22:26:23Z = **2026-11-30 06:26 Kuching**, publishAttempts 1.
- **URL YouTube: https://www.youtube.com/watch?v=h85-_F5EFeE** (platformPostId `h85-_F5EFeE`). Diverifikasi ulang lewat API Zernio baca-saja (GET /posts): post yang sama, status published, judul "SEISI RUMAH PANIK!".
- Tercatat di `published.json` oleh uploader (episode LONG-EP4, SHA-256 master `7a544088…`, status published).

## Isi paket

| Berkas | Isi | Detail |
|---|---|---|
| `ep4/EP4-FULL.mp4` | Master episode (sudah ada dari tahap perakitan) | 719,21 dtk (11:59,2), 1280×720, 182.968.282 byte, SHA-256 `7a544088e12b1c2d157a2202b07397ce23137f8ed8f79daea1e11fec8d7f7fc0`, −15,87 LUFS / −1,07 dBTP, whisper 101/101. Backup Drive: https://drive.google.com/file/d/1_5S9xYFGus7D10vEljf8uv44a3GWeaWI/view?usp=drivesdk |
| `ep4/EP4-THUMB.jpg` | **Thumbnail utama** — frame Seg1K4 dari master (t=38,0: Bimo membeku memegang surat terbuka, Vania tertunduk di ambang dapur, meja makan + kursi-kursi kosong di belakang) | 1280×720 JPG, 150.519 byte. Teks 3 baris persis "IBU / PERGI / TANPA PAMIT" — putih, putih, **kuning**; bilah aksen merah; gaya identik EP01–EP03 |
| `ep4/EP4-THUMB-ALT.jpg` | **Thumbnail cadangan** — frame kalimat penutup Seg12K5 (`work/KEYLINE-Seg12K5.jpg`: wajah Bu Lastri di koridor unit donor) | 1280×720 JPG, 188.271 byte. Teks sama. Gradasi gelap di sisi kiri untuk keterbacaan. **User yang memilih utama vs cadangan** |
| `ep4/EP4-CAPTION-FB.txt` | Caption FB (judul kerja + tepat satu paragraf pola terkunci) + draf deskripsi YouTube + draf komentar pertama untuk dipin | Isi sama dengan yang dipakai di `queue/LONG-EP4.json` |
| `ep4/shorts/EP4-SHORT-A.mp4` | **Funnel utama** — Segmen 1 master 0,00–59,90 dtk: teriakan Vania → dapur kosong → surat satu baris → Nara menunjuk jadwal kulkas; berhenti pada tatapan Bimo–Vania dengan kata "donor" menggantung, **sebelum** penemuan rumah sakit | 1080×1920 blurred-fill, 59,92 dtk, 22.805.805 byte, SHA-256 `c9fdeeede08ccc6f8d7304732cac558a8df5fe57e91832d24ed196c3bce70905`, decode bersih. Judul di video: "IBU PERGI / JAM 5 PAGI"; CTA "LANJUTANNYA DI VIDEO TERKAIT". Frame 3/35/58 dtk dicek visual — caption terbakar master terbaca jelas di pita tengah |
| `ep4/shorts/EP4-SHORT-B.mp4` | **Potongan kalimat kunci** — master 334,50–351,50: baris jembatan Seg6K4 "Kamu nggak pernah tanya, Nak." → hening → kalimat kunci Seg6K5 utuh (341,41–349,59) → tatapan tertahan Lastri | 1080×1920 blurred-fill, 17,00 dtk, 5.946.483 byte, SHA-256 `399e775627bfd8d13ed7e374707c29090b137ff6cec45a4aacd9bd19f88c83de`, decode bersih. Judul di video: "MERAWAT / DI RUMAH / = KEWAJIBAN?" (tiga baris — versi dua baris terpotong tepi frame, sudah diperbaiki & diverifikasi ulang; salah ketik "MERAAWAT" pada render sebelumnya sudah dikoreksi 2026-11-30 dengan render ulang dari master memakai rantai filter yang sama persis — resep di `work_build/paket_rilis/fc_final.txt`, frame cek `chk_B10v3.jpg` — dan diverifikasi ulang: geometri teks baris 2/3/CTA identik ≤2 px dengan versi sebelumnya, baris 1 lebih sempit tepat selebar satu huruf "A") |
| `queue/LONG-EP4.json` | Request upload video penuh — **YouTube saja** (aturan distribusi user: video penuh hanya YouTube) | Judul kerja + EP4-THUMB.jpg + deskripsi + firstComment |
| `queue/EP4-SHORT-A.json` | Request upload Short A — **YouTube Shorts + TikTok sekaligus** (satu post, dua platform) | tiktokSettings lengkap + `video_made_with_ai=true` + customContent caption TikTok |

## Hasil dry-run uploader (TANPA --send; tidak ada byte terkirim)

1. **LONG-EP4 (video penuh → YouTube): LOLOS semua gerbang** — ukuran + SHA-256 master cocok, thumbnail ada & ≤2 MB, provenance terisi, episode belum ada di published.json. Payload pratinjau: 1 platform (youtube, akun Last Drama `6b06515792a922d567bca77b`), judul = judul kerja (80 karakter), visibility public, categoryId 1, containsSyntheticMedia true, firstComment terpasang. Idempotency-Key `c34e9888f3046648d73aa26000e121ff5ae30814b8fddf30ebdc7d1636bb07c3`. Catatan: `scheduled_for` masih null → pratinjau berbentuk publishNow; jadwal tayang adalah keputusan user saat pengiriman nanti.
2. **EP4-SHORT-A (Shorts + TikTok): LOLOS semua gerbang** — satu-satunya peringatan: "tanpa thumbnail kustom" (wajar untuk Shorts; pola sama dengan EP03). Payload pratinjau memuat 2 platform: youtube + tiktok (`6b06a136798a52380097232d`, @last_dramai) dengan tiktokSettings lengkap (PUBLIC_TO_EVERYONE, allow_comment true, duet/stitch false, content_preview_confirmed + express_consent_given true, **video_made_with_ai true**) dan customContent = caption TikTok. Idempotency-Key `f2fb2d8ac001105dac98294e1254bb72d3e4a082ecc0f46ccef6cd15fcf9122b`.

Short B belum dibuatkan request JSON — berkas videonya siap; request dapat mengikuti pola EP4-SHORT-A bila user memutuskan merilisnya.

## Yang masih jadi keputusan / langkah user

1. **Lihat master EP4-FULL.mp4** — belum ada QC visual frame-per-frame atas master oleh user (lihat keterbatasan §7 BUILD-EP4.md; satu titik periksa: Seg3K4 di master 03:14–03:17).
2. **Judul final** — judul kerja dari riset ("PAGI INI IBU PERGI TANPA PAMIT, HANYA TINGGALKAN SURAT SATU BARIS DI MEJA MAKAN") belum terkunci user; di EP02/EP03 user menulis judul finalnya sendiri. Bila judul berubah, sesuaikan `queue/LONG-EP4.json` + caption FB sebelum kirim.
3. **Pilih thumbnail**: EP4-THUMB.jpg (utama, surat) atau EP4-THUMB-ALT.jpg (wajah Lastri). Bila ALT dipilih, ganti `thumbnail_file` di LONG-EP4.json.
4. **Jadwal tayang** video penuh (EP03 tayang Minggu 08:00 Kuching — pola yang sama tersedia).

## Langkah manual setelah tayang (hanya bisa dilakukan user)

1. **YouTube Studio → Short A (dan Short B bila dirilis): setel "Related Video" → video panjang EP04.** Ini satu-satunya tautan yang bisa diklik di Shorts dan tidak bisa diatur via Zernio/API.
2. **Pin komentar pertama** di video panjang EP04 (komentar dikirim otomatis lewat firstComment uploader; pin-nya manual di YouTube). Drafnya ada di EP4-CAPTION-FB.txt.
3. **Sisipkan URL YouTube EP04 ke caption TikTok** di `queue/EP4-SHORT-A.json` sebelum Short A dikirim (pola EP03: potongan dikirim SETELAH video panjang live supaya funnel mengarah ke video yang sudah ada).
4. Facebook: caption FB sudah siap sebagai teks; distribusi potongan ke FB Page menunggu user menyambungkan ulang akun FB di dashboard Zernio (terakhir terverifikasi isActive FALSE).

## RILIS SHORTS FORMAT ZOOM (Remotion) — 2026-11-30

PERUBAHAN FORMAT (arahan user 2026-11-30 06:44, menggantikan format blurred-fill sepenuhnya SEBELUM ada Short yang terkirim — TIDAK ADA Short blurred-fill yang terlanjur terkirim; saat arahan tiba belum ada satu pun Short EP04 yang dikirim): keempat Shorts diterbitkan dalam format BARU — vertikal 1080×1920, video DI-ZOOM PENUH scale-to-fill (TANPA latar blur), jendela crop dipilih per potongan agar penutur di tengah, subtitle BESAR Bahasa Indonesia dirender via komposisi Remotion (teks dari transkrip terverifikasi, timing dari whisper word-timestamps atas potongannya), judul di atas, CTA akhir "FULL STORY / CEK YOUTUBE INI" (arahan user 2026-11-30 06:47, menggantikan "LANJUTANNYA DI VIDEO TERKAIT"). Caption TikTok memuat baris CTA yang sama + URL EP04 https://www.youtube.com/watch?v=h85-_F5EFeE; deskripsi YouTube juga memuat URL EP04. Berkas blurred-fill lama di `ep4/shorts/` TETAP disimpan sebagai arsip dan TIDAK dikirim. Proyek Remotion: `ep4/work_build/shorts-remotion/` (props per Short: props-A/B/C/D.json); potongan sumber + hasil whisper: `ep4/work_build/shorts-zoom/`; frame bukti crop: `ep4/work_build/shorts-zoom/chk-*.png` + `proof-B-*.png`. Catatan jujur format: sisa fragmen caption terbakar master kadang mengintip tipis di tepi paling bawah frame (konsekuensi format zoom yang memang dimaksudkan arahan — caption master tidak lagi diandalkan).

| Short | Berkas (zoom) | Isi | Hasil terbit (YouTube Shorts + TikTok, satu post Zernio) |
|---|---|---|---|
| B | `ep4/shorts-zoom/EP4-SHORT-B.mp4` — 17,00 dtk, 9.380.343 byte, SHA-256 `6c8a2857b37250c9d302429f28cab04cebd5ed76d643b86645c98063f344a0ae` | Kalimat kunci Seg6K5 + jembatan Seg6K4; fokus crop Bu Lastri; request `queue/EP4-SHORT-B-ZOOM.json`, dry-run lolos | **TERBIT 2026-11-30 07:06 Kuching** — post `6b0cb0096d4e41d66556e58f`: YouTube https://www.youtube.com/watch?v=pvMIbphVNwU · TikTok https://www.tiktok.com/@last_dramai/video/7713733779256282388 (keduanya status published, terverifikasi API baca-saja) |
| C | `ep4/shorts-zoom/EP4-SHORT-C.mp4` — 13,93 dtk, 7.528.584 byte, SHA-256 `a42de513df71d8519eee8f33952cd4df426696e2c0df3a9aaefdea1730a1ad19` | Kalimat penutup Seg12K5 (master 694,80–708,70) + baris Bimo Seg12K4; fokus Bimo → Lastri beralih di potongan adegan; request `queue/EP4-SHORT-C-ZOOM.json`, dry-run lolos | **TERBIT 2026-11-30 07:07 Kuching** — post `6b0cb01b6eac3eb09d32fa3d`: YouTube https://www.youtube.com/watch?v=Tm1XC43WnkM · TikTok https://www.tiktok.com/@last_dramai/video/7713733332017630516 (keduanya published, terverifikasi API) |
| D | `ep4/shorts-zoom/EP4-SHORT-D.mp4` — 10,07 dtk, 5.668.599 byte, SHA-256 `fa570db899d46fc9d990d621dd0ce7007c46a36c18583792320f550de09dfd28` | Momen gema Seg8K4 (master 450,40–460,45): pasien "Terima kasih, Nak." + jeda beku + jawaban Vania; fokus berpan pasien → Vania selama jeda; request `queue/EP4-SHORT-D-ZOOM.json`, dry-run lolos | **TERBIT 2026-11-30 07:07 Kuching** — post `6b0cb02a641a2a1b3ac2162a`: YouTube https://www.youtube.com/watch?v=_ohzwChCWZA · TikTok https://www.tiktok.com/@last_dramai/video/7713733900073291014 (keduanya published, terverifikasi API) |
| A | `ep4/shorts-zoom/EP4-SHORT-A.mp4` — 59,93 dtk, 31.147.677 byte, SHA-256 `9bcf4f8a37f9cd66a8680d9d9a5e8b2ec5b65175deebe8f8072f5c67fea891cf` | Funnel Segmen 1 (master 0,00–59,90); fokus per klip mengikuti penutur (K1 Vania dengan pan masuk 80%→57%, K2 punggung Vania, K3 Vania, K4 Bimo+surat, K5 Bimo+telepon, K6 Nara+jadwal kulkas); request `queue/EP4-SHORT-A-ZOOM.json`, dry-run lolos | **TERBIT 2026-11-30 07:24 Kuching** — post `6b0cb4176fd85444daa10886`: YouTube https://www.youtube.com/watch?v=fh-Wt7uq5uo · TikTok https://www.tiktok.com/@last_dramai/video/7713737681406053633 (keduanya published, terverifikasi API baca-saja). Render pertama ditolak QC internal (fokus K1 statis 97% membuat Vania keluar frame — ia bergerak dari tepi kanan ke tengah frame) → render ulang dengan pan fokus K1, frame hasil render ulang dicek visual (Vania memenuhi frame di dtk 4 & 7) sebelum dikirim. |

Langkah manual user yang bertambah: setel "Related Video" untuk keempat Shorts ini (B, C, D, A) → video panjang EP04 https://www.youtube.com/watch?v=h85-_F5EFeE di YouTube Studio.
