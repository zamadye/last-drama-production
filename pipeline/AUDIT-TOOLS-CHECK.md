# AUDIT TOOLS CHECK — Sistem Verifikasi Produksi Last Drama

**Tanggal:** 2026-12-02 · **Pemicu:** perintah user sesudah pilot Babak 1 Revisi 3 yang rusak lolos QC dan terkirim ("semua tools check kamu perlu di audit").
**Metode:** empiris, bukan esai. Setiap check diuji pada dua file kontrol yang statusnya sudah pasti:

| Kontrol | File | Status terbukti |
|---|---|---|
| NEGATIF (rusak) | `~/workspace/oddchapter/kompetisi/revisi3/BABAK01-PILOT-BROKEN.mp4` (SHA-256 `3a9d72c7…`) | 3.120 frame & durasi format 130,256 dtk, TETAPI stream video hanya 66,666 dtk; pts runtuh sesudah ±50 dtk (frame 2000 ber-pts 50,033 < frame 1200 ber-pts 50,083); pemutar membekukan gambar sementara suara jalan. File inilah yang dinyatakan "lolos QC" dan dikirim ke user. |
| POSITIF (baik) | `~/workspace/oddchapter/kompetisi/revisi3/BABAK01-PILOT.mp4` (SHA-256 `593c833f…`) | Rakitan ulang re-encode: stream video 130,042 ≈ audio 130,048 ≈ format 130,069 dtk; pts linear (frame 2000 = 83,292; terakhir = 130,000). |

**Prinsip temuan utama:** hampir semua check lama membaca file seperti *decoder* (berurutan, mengabaikan timestamp) atau seperti *akuntan* (hash/ukuran metadata). Tidak satu pun membaca file seperti *pemutar* (per-stream, berbasis pts, seek di garis waktu). Cacat timestamp — kelas cacat yang benar-benar menimpa user — berada persis di titik buta bersama itu.

---

## 1. Inventaris check: yang dibuktikan, yang tidak bisa dilihat, hasil uji kontrol

| # | Check (sumber praktik) | Sebenarnya membuktikan | Buta terhadap | Uji pada file RUSAK |
|---|---|---|---|---|
| 1 | **ffprobe durasi format** (skill long-serial & 60s: "verify the master duration with ffprobe"; praktik Babak 1) | Durasi stream TERPANJANG dalam kontainer | Durasi stream video itu sendiri; semua cacat timestamp | **LOLOS — BUTA.** `duration=130.256000` padahal stream video 66,666 dtk. Durasi "130 detik" itu milik stream AUDIO. |
| 2 | **Hitung frame decode sekuensial** (praktik Babak 1: "3.120 frame terbaca persis, exit 0") | Semua frame dapat di-decode berurutan tanpa error fatal | pts/dts — decoder mengabaikan urutan waktu tampil. Peringatan `non monotonically increasing dts` dari muxer null MUNCUL saat uji ulang, tetapi pada hari produksi diklasifikasikan sebagai "artefak stream-copy, bukan error" dan diabaikan | **LOLOS — BUTA.** 3.120 frame terbaca; cacat hanya terlihat bila pts dibaca. |
| 3 | **SHA-256 + ukuran cocok metadata** (uploader `validate()`; skill: cek hash vs master) | File yang dikirim = file yang dimaksud, bit-per-bit | Segala cacat ISI. Hash file rusak cocok sempurna dengan hash file rusak — check ini memverifikasi identitas, bukan kesehatan | **LOLOS — BUTA menurut konstruksi.** `3a9d72c78493652d…` cocok dengan catatan produksinya sendiri. |
| 4 | **Whisper verifikasi dialog** (VAD-on + silang VAD-off + uji RMS halusinasi; venv `~/whisper-venv`, faster-whisper small) | ISI ucapan pada stream AUDIO: kelengkapan baris, urutan, dan (dengan uji RMS) membedakan ucapan nyata vs halusinasi frasa-stok ASR | Seluruh stream video: timestamp, freeze, sinkronisasi audio-video. Audio file rusak utuh 130 dtk, jadi whisper rakitan membaca **14/14 baris berurutan** pada file yang gambarnya beku | **LOLOS — BUTA untuk cacat video.** (Untuk cacat audio yang memang wilayahnya, check ini terbukti kuat: VAD-on pernah membuang baris nyata → tertangkap silang VAD-off; halusinasi "Terima kasih kerana menonton" terbukti palsu via RMS −29,1 dB vs ucapan nyata −19,6…−21,0 dB.) |
| 5 | **Seam MAD frame-0 vs frame-akhir** (Standar Rantai Terkunci, gerbang G1/G2, target kelas ±2/255) | Kesinambungan visual ANTAR KLIP pada titik sambungan, sebelum rakitan | Segala yang terjadi SAAT/SESUDAH perakitan. Check ini tidak pernah menyentuh file rakitan | **Tidak berlaku pada rakitan — BUTA secara cakupan.** Semua seam Babak 1 dinilai & dicatat, rakitannya tetap rusak. |
| 6 | **Crop 3× keterbacaan teks in-video** (aturan teks Revisi 3; praktik K06–K12) | Ejaan teks cerita pada frame-frame yang dicrop, per klip | Timestamp rakitan; frame di luar sampel crop; keterbacaan pada garis waktu pemutar | **Tidak berlaku pada rakitan — BUTA secara cakupan.** Teks terbaca persis di semua crop K09–K12 dari file yang sama yang kemudian beku di pemutar. |
| 7 | **Lip-sync visual (mulut penutur)** (§11 skill Shot Direction; praktik per klip: f60/f132 dll.) | Mulut yang bergerak = penutur yang benar, pada frame sampel per klip | File rakitan; sinkronisasi global audio↔video sesudah concat | **Tidak berlaku pada rakitan — BUTA secara cakupan.** |
| 8 | **LUFS / true peak** (skill Director & Post: target −14…−16 LUFS, ≤ −1 dBTP) | Kenyaringan & puncak AUDIO saja | Video sepenuhnya. Pada pilot Babak 1 tahap ini bahkan tidak dijalankan (dinyatakan bukan bagian pilot visual) | **LOLOS — BUTA.** Uji ulang pada file rusak: `input_i −20,36 / −19,45 LUFS, input_tp −0,46 / −2,41 dBTP` — angka audio normal dari file yang tidak bisa diputar gambarnya. |
| 9 | **Gerbang uploader Zernio `validate()`** (`upload_zernio_muse.py`) | Judul ≤100 char, deskripsi ≤5000, visibility valid, master ada, ukuran+SHA cocok metadata, thumbnail ≤2 MB, provenance Remotion terisi, belum pernah terbit (episode/SHA di `published.json`) | Kesehatan media: validate() tidak pernah membuka stream video. File rusak akan lolos SEMUA gerbang ini bila metadata-nya cocok | **LOLOS — BUTA.** (Kekuatan nyatanya: mencegah salah-file & duplikat terbit — insiden EP02. Itu gerbang identitas, bukan gerbang kesehatan.) |
| 10 | **`published.json` + read-back API Zernio** | Post tercatat & berstatus published di sisi Zernio; URL/ID bisa dibaca kembali | Apa yang sebenarnya diterima penonton. Zernio memproses file apa adanya; status "published" tidak berkata apa-apa tentang pts | **BUTA untuk kelas cacat ini** (tidak diuji kirim — dilarang menerbitkan; disimpulkan dari desain API: tidak ada pemeriksaan timestamp di alur presign→PUT→HEAD→POST). |
| 11 | **HEAD verify sesudah PUT** (uploader `head_ok`) | Objek ada di storage & merespons 200 | Isi objek. HEAD tidak membaca satu frame pun | **BUTA menurut konstruksi.** |
| 12 | **Upload Drive sebagai "backup terverifikasi"** | File tiba di Drive dengan ukuran sama; Drive men-transcode untuk pratinjau web-nya sendiri | Drive TIDAK melaporkan kesehatan timestamp; transcode Drive bisa menutupi ATAU meniru cacat. Link Drive file rusak (`1WS_CDbf…`) dibagikan sebagai "backup" tanpa satu pun pemeriksaan pemutaran | **BUTA sebagai verifikasi** — ia saluran distribusi, bukan check. |
| 13 | **Lampiran chat** | File terkirim sebagai lampiran pada saat itu | Pengiriman ulang nama-sama: klien chat menyajikan file dari CACHE di bawah nama yang sama. Terbukti 2026-12-02: master yang sudah diperbaiki dikirim ulang dengan nama `BABAK01-PILOT.mp4` yang sama dan user menerima versi rusak dari cache — Muse mengira perbaikan "tidak berubah", user mengira Muse mengirim ulang file rusak. Keduanya benar menurut buktinya masing-masing | **GAGAL pada kasus nyata** (lihat aturan pengiriman baru §4). |

**Ringkasan kejujuran:** dari 13 check, yang bisa melihat cacat timestamp/playability pada file rakitan: **nol**. Semua check per-klip (5–7) berhenti sebelum rakitan; semua check rakitan (1–3, 8) buta timestamp; semua gerbang kirim (9–13) memeriksa identitas & keberadaan, bukan kesehatan.

---

## 2. Hasil uji kontrol negatif (perintah dijalankan 2026-12-02, keluaran nyata)

```
RUSAK  ffprobe format duration      = 130.256000        -> LOLOS (buta)
RUSAK  ffprobe stream video durasi  = 66.666500         (audio 130.256)
RUSAK  ffprobe avg_frame_rate video = 18720000/400243   (=46,77; r_frame_rate 24/1)
RUSAK  decode count                 = 3120 frame        -> LOLOS (buta)
       (muxer null meneriakkan "non monotonically increasing dts" 496x —
        pada hari produksi peringatan ini diabaikan sebagai artefak)
RUSAK  pts frame 1200/2000/2800/akhir = 50.083 / 50.033 / 59.826 / 66.666  -> TIDAK MONOTON
RUSAK  SHA-256                      = 3a9d72c7… cocok metadata -> LOLOS (buta)
RUSAK  LUFS/TP                      = -20,36 LUFS / -0,46 dBTP -> angka normal (buta)
RUSAK  moov                         = SESUDAH mdat (ftyp/free/mdat) -> tidak faststart

BAIK   format=130.069 video=130.042 audio=130.048; pts 1200/2000/2800/akhir
       = 49.958 / 83.292 / 116.625 / 130.000 (linear); moov SEBELUM mdat.
```

Catatan tambahan dari uji: `avg_frame_rate` file rusak ikut berbohong (46,77) karena ia dihitung dari stream yang rusak; `r_frame_rate` (24/1) tetap jujur. Pemeriksa baru memakai `r_frame_rate` lebih dulu — pelajaran ini tertanam di kode.

---

## 3. Gerbang pengganti yang diperkeras: `tools/verify_video.py`

**File:** `~/workspace/oddchapter/tools/verify_video.py` (stdlib + ffprobe/ffmpeg via subprocess). Memverifikasi video sebagaimana PEMUTAR mengalaminya:

1. Stream video & audio ada.
2. Durasi per-stream konsisten: |video − audio| ≤ 0,5 dtk dan |video − format| ≤ 0,5 dtk.
3. pts video monoton (penurunan > 1 ms = gagal), pts frame terakhir ≈ durasi stream, tanpa lompatan pts > 3× interval frame.
4. Jumlah frame konsisten dengan durasi stream video × fps nominal (`r_frame_rate`) ±2%.
5. Probe seek ala pemutar pada 10%/50%/90% garis waktu format: frame harus bisa diekstrak dan saling berbeda (MAD abu-abu ≥ 1,0 antar pasangan berurutan) — ekor beku gagal di sini.
6. Faststart: box `moov` sebelum `mdat`.

**Keluaran kontrol (verbatim, sesudah penyetelan urutan fps):**

Kontrol NEGATIF — `BABAK01-PILOT-BROKEN.mp4`:
```
== verify_video: BABAK01-PILOT-BROKEN.mp4
[LOLOS] Stream video & audio ada — video=1 audio=1
[GAGAL] Durasi per-stream konsisten (±0,5 dtk) — format=130.256 video=66.666 audio=130.256
[GAGAL] pts monoton, pts terakhir ≈ durasi, tanpa lompatan liar — frame=3107 penurunan_pts=1 (pertama di frame 1195: 50.083->50.000) pts_terakhir=66.666 lompatan_maks=0.109
[GAGAL] Jumlah frame konsisten dengan durasi × fps (±2%) — nb_frames=3120 durasi_video=66.67 fps_nominal=24.00 harapan=1600 rasio_aktual=46.6fps
[GAGAL] Probe seek 10/50/90% — frame ada & bergerak — frame tidak dapat diekstrak pada [90]% garis waktu
[GAGAL] Faststart (moov sebelum mdat) — urutan box: ftyp/free/mdat
VERDICT: GAGAL (1/6 pemeriksaan)
exit=1
```

Kontrol POSITIF — `BABAK01-PILOT.mp4`:
```
== verify_video: BABAK01-PILOT.mp4
[LOLOS] Stream video & audio ada — video=1 audio=1
[LOLOS] Durasi per-stream konsisten (±0,5 dtk) — format=130.069 video=130.042 audio=130.048
[LOLOS] pts monoton, pts terakhir ≈ durasi, tanpa lompatan liar — frame=3120 penurunan_pts=0 pts_terakhir=130.000 lompatan_maks=0.042
[LOLOS] Jumlah frame konsisten dengan durasi × fps (±2%) — nb_frames=3121 durasi_video=130.04 fps_nominal=24.00 harapan=3121 rasio_aktual=24.0fps
[LOLOS] Probe seek 10/50/90% — frame ada & bergerak — MAD 10%~50%=58.07 MAD 50%~90%=19.28 (min 1.0)
[LOLOS] Faststart (moov sebelum mdat) — urutan box: ftyp/moov
VERDICT: LOLOS (6/6 pemeriksaan)
exit=0
```

**Aturan baru (mengikat):** tidak ada rakitan/master/belahan yang boleh ditunjukkan ke user, diunggah ke Drive, atau dikirim ke Zernio sebelum `verify_video.py` mengembalikan `VERDICT: LOLOS` (exit 0) atas file ITU persis (bukan file sumbernya, bukan versi sebelumnya). Keluaran verdict dicatat di catatan produksi episode. Peringatan muxer ffmpeg tentang dts/pts TIDAK BOLEH lagi diklasifikasikan sebagai "artefak" tanpa bukti — peringatan semacam itu = file gagal sampai terbukti sebaliknya oleh verify_video.py.

**Yang tetap berlaku (tidak digantikan):** whisper (isi audio), seam MAD + crop 3× + lip-sync visual (kualitas per klip), LUFS (mix audio), gerbang uploader (identitas & anti-duplikat). verify_video.py menutup satu-satunya lubang yang tidak tertutup siapa pun: kesehatan pemutaran file rakitan.

---

## 4. Audit pengiriman (delivery) & aturan baru

**Yang dibuktikan upload Drive:** file sampai, ukuran sama. **Yang tidak:** kesehatan timestamp, keterputaran di pemutar user, kesegaran versi di sisi penerima.
**Yang dibuktikan lampiran chat:** lampiran terkirim sekali itu. **Yang tidak:** bahwa pengiriman berikutnya dengan nama sama menyajikan byte yang sama — terbukti disajikan dari cache (kasus 2026-12-02, nama `BABAK01-PILOT.mp4`).

Aturan pengiriman baru (mengikat):
1. File yang diperbaiki/diganti WAJIB dikirim dengan **nama file baru** (mis. akhiran `-FIX` / nomor versi naik) — tidak pernah nama yang sama dengan versi rusak, baik di chat maupun Drive.
2. File rusak yang digantikan disimpan dengan nama eksplisit `-BROKEN` dan tidak pernah lagi menjadi tautan utama.
3. Setiap pengiriman media ke user menyebut: nama file, ukuran byte, dan 8 digit awal SHA-256 — supaya versi bisa dibedakan user tanpa membuka file.
4. `verify_video.py` dijalankan pada file FINAL yang akan dilampirkan/diunggah (sesudah belah/encode terakhir), bukan hanya pada master.

---

## 5. Batasan audit ini

- Uji whisper & LUFS pada file kontrol memakai bukti tercatat di `PRODUKSI-BABAK01.md` + pengukuran ulang LUFS hari ini; whisper tidak dijalankan ulang penuh (tidak mengubah vonis: wilayahnya audio, dan audio file rusak utuh).
- Gerbang Zernio dinilai dari kode `validate()` + desain alur API, tanpa pengiriman uji (menerbitkan dilarang).
- Cache chat disimpulkan dari kejadian nyata 2026-12-02 (nama sama → versi lama tersaji); mekanisme internal klien tidak bisa diinspeksi dari sini.
