# AGENTS.md — Protokol Operasi Multi-Agen Last Drama Production

Repo ini adalah sistem produksi lengkap channel **Last Drama**: skill, pipeline, naskah, kunci master, desain shot, log produksi, dan alat terbit. Tujuannya: agen mana pun (sendiri atau paralel) bisa mengambil alih produksi dari titik mana pun **hanya dengan membaca repo ini**, tanpa konteks percakapan sebelumnya.

## Urutan baca wajib sebelum bekerja

1. `pipeline/PIPELINE.md` — standar produksi terkunci (rantai klip, gerbang, QC, rakitan).
2. `pipeline/CAPTION-THUMBNAIL.md` — gerbang kemasan rilis (judul/thumbnail wajib lolos lint).
3. Skill yang relevan di `skills/` sesuai tahap pekerjaan (lihat Lapisan Skill).
4. Dokumen produksi episode terkait di `productions/` — terutama **log produksi segmen** (`PRODUKSI-SEG*.md`): di situlah titik resume persis, prompt tersimpan, dan cacat tercatat berada. Jangan pernah mengarang ulang prompt yang sudah tersimpan di log.

## Lapisan skill (semuanya di `skills/`)

- **Penulisan naskah**: `sw-*` (27 skill screenwriting: struktur, tokoh, dialog, engine serial), `chekhov-dramaturgy`, `ozu-screenplay-style`, `succession-series-writing`. Naskah WAJIB disusun menjalankan kerangka skill ini — bukan sekadar format pipeline. (Pelajaran terkunci: naskah yang ditulis tanpa skill terasa tipis dan ditolak user.)
- **Penyutradaraan & previs**: `cinematic-director`.
- **Desain shot & angle kamera**: `cinematic-shot-direction` — analisis beat SEBELUM membagi shot; §19 desain shot lengkap (27 field) ditulis SEBELUM generate; §11 kunci penutur & lip-sync; §15 klip lanjutan mewarisi keadaan akhir aktual klip sebelumnya; §21 kriteria tolak shot.
- **Sutradara & pascaproduksi**: `last-drama-director-post` — transisi, musik (registry MUS-01…MUS-08), mixing −14…−16 LUFS / true peak ≤ −1 dBTP, laporan final format §22.
- **Format khusus**: `ai_anime_drama_60s` (drama 60 detik), `ai_anime_drama_long_serial` (episode panjang).
- **YouTube**: `yt-*` (audit, package/lint judul-thumbnail, script/hookscore, retention, shorts, viral) dan skill riset TubeLab (`niche-*`, `reverse-engineer-*`, `title-formulas`, `thumbnail-concepts`, dll. — memerlukan koneksi TubeLab MCP berbayar; tanpa koneksi, file-nya referensi saja).

## Standar rantai klip — pemotongan frame masuk/keluar yang mulus (INTI SISTEM)

Potongan antar klip TIDAK BOLEH terlihat terpotong. Standar terkunci (terbukti di EP04, ditetapkan user sebagai standar semua produksi berikutnya):

1. **Jangkar frame-awal**: frame terakhir klip N diekstrak PNG resolusi penuh dan diberikan sebagai start-frame image-to-video untuk klip N+1, dikombinasikan `resume_from_snapshot_id` selama snapshot masih hidup. Frame terakhir N dan frame pertama N+1 harus pose/keadaan SAMA PERSIS — gerakan yang dimulai di satu klip diselesaikan di klip berikutnya (state transfer).
2. **Gerbang dinilai DULU, diukur piksel**: (a) angle/posisi kamera klip berikutnya MELANJUTKAN posisi akhir klip sebelumnya — tidak salah tempat, tidak reframe liar di dalam klip; (b) set/lokasi IDENTIK antar klip yang tersambung (ruangan & tata letak tidak berubah). Target kelas diff ±2/255, skala tokoh ≤±5%. Diff lebih tinggi hanya lolos dengan verifikasi visual frame-0 penuh, dan selalu dicatat terbuka.
3. **Blocking menyesuaikan model**: baris dialog selalu jatuh di detik 0–2, jadi penutur diatur menoleh ke profil dalam detik pertama / lawan bicara masuk lebih awal, supaya mulut penutur TERLIHAT saat berucap.
4. **Rakitan potongan lurus (straight cut)**, tanpa dissolve; trim hanya di titik pose terbaik (+ trim ekor fade generator yang terdokumentasi). Fade pada klip JANGKAR tidak boleh di-trim — tolak.
5. Di dalam satu segmen klip antre ketat berurutan; ANTAR segmen boleh paralel dari kunci master + naskah yang sama. Segmen baru selalu dibuka 1–2 klip jangkar yang diverifikasi cocok kunci master sebelum sisa klip dirantai.
6. Klip yang berpindah sub-lokasi/waktu memakai SCENECUT berlabel + jangkar gambar segar yang keadaan frame-0-nya cocok dengan keadaan awal shot (jangan pernah memakai gambar referensi dari ruangan/waktu berbeda). Jangkar text-only DILARANG — terbukti menciptakan ulang dunia tiap potongan (Api & Es Seg1 V2: wajah/busana/set bergeser).

## QC per klip (tidak bisa ditawar)

- **Whisper** (model small, word-timestamps, VAD aktif) memeriksa ISI dialog — bukan mulut siapa yang bergerak.
- **Cek visual mulut penutur** per klip: prompt menyebut penutur eksplisit ("only X's mouth moves while speaking; the other characters keep their mouths closed and still"), utamakan framing penutur tunggal/profil saat dialog.
- Tolak tanpa negosiasi: restage total, subtitle bawaan generator, vokalisasi di luar naskah, api/efek muncul di luar desain.
- **Aturan teks (Revisi 3, MENGIKAT — membalik aturan lama)**: semua teks dalam dunia video (plakat, foto chef + keterangannya termasuk angkatan kedua/ketiga/dst, spanduk, papan stan, sulaman celemek, formulir) HARUS dihasilkan di dalam video AI dan terbaca BENAR — teks salah/garbling = klip ditolak & di-roll ulang dalam batas cap; verifikasi tiap permukaan dengan crop 3× dan catat kata persisnya. Satu-satunya teks pascaproduksi yang boleh hanya SUBTITLE. (Aturan lama "teks layar ditambah di editing" sudah VOID untuk produksi ini; lihat `pipeline/PIPELINE.md` Addendum 2026-12-02 dan `productions/revisi3/`.)
- Cacat dicatat TERBUKA di log produksi. Dilarang mengklaim lolos QC yang tidak terbukti.

## Ritme batch & batas sesi

- Satu batch = satu segmen (6 klip). Laporan ke user setiap batch selesai; tidak ada check-in di tengah batch.
- Satu sesi agen ≈ maksimal 6 panggilan generate sukses; berhenti bersih saat batas tercapai dan tulis **titik resume verbatim** di log segmen (prompt persis + nomor try berikutnya).
- Generator punya anggaran video 24 jam bergulir: penolakan **429 `video_daily_budget_exhausted`** = berhenti, JANGAN retry melawan batas (probe yang ditolak tidak memakan kuota).
- Maksimal 3 percobaan per klip per sesi; prompt yang gagal sistematis diperkeras SEKALI secara terarah (hardened rewrite), bukan di-roll ulang apa adanya — kecuali kegagalan terdiagnosis sebagai variansi roll, yang wajib dicatat eksplisit.
- **Batas keras roll (2026-11-30)**: total generate per klip di SEMUA sesi maksimal **6 roll**; lewat itu strategi WAJIB ganti (SCENECUT berlabel atau elipsis), bukan roll ulang di sesi berikutnya.

## Rakitan master

- Audio tiap klip dinormalkan WAV 48 kHz stereo durasi persis klip sebelum concat (samplerate klip generator heterogen).
- Rakitan SELALU concat **re-encode penuh** — JANGAN stream-copy (stream-copy pernah menghasilkan rakitan dengan timestamp video runtuh sesudah ±50 dtk; lolos QC lama, beku di pemutar user).
- **Gerbang verifikasi rakitan (WAJIB, 2026-12-02)**: `tools/verify_video.py` HARUS exit 0 sebelum file apa pun ditunjukkan/diunggah/dikirim. Peringatan dts/pts dari ffmpeg TIDAK BOLEH disebut "artefak" — itu cacat. Pengiriman perbaikan memakai nama file BARU + sebut ukuran & 8 digit SHA-256 (lampiran chat menyajikan file lama dari cache bila namanya sama).
- Musik selalu ada; **ducking dua tingkat**: bed lebih tinggi saat tanpa dialog, turun saat dialog masuk tetapi tetap terdengar. Target −14…−16 LUFS, true peak ≤ −1 dBTP.
- Verifikasi whisper rakitan: semua baris hadir & urut; variansi ASR dilaporkan terbuka dengan titik cek waktu untuk user.

## Penerbitan (folder `publishing/`)

- Uploader: `publishing/upload_zernio_muse.py` (dry-run default; `--send` untuk kirim). Dokumen setup/workflow/troubleshooting: `publishing/README.md`, `01-SETUP.md`, `02-WORKFLOW-UPLOAD.md`, `03-OPERASI-TROUBLESHOOTING.md`.
- Distribusi: video penuh HANYA YouTube; TikTok & Facebook hanya potongan vertikal pendek (zoom penuh 9:16 + subtitle besar Remotion, CTA "FULL STORY CEK YOUTUBE INI"). Related Video Shorts & pin komentar = manual di YouTube Studio oleh user.
- File state lokal (tidak ada di repo): `zernio-account.json` (ID akun) dan `published.json` (ledger) hidup di mesin produksi, bukan di GitHub.

## Batas keras (tidak dilonggarkan oleh siapa pun)

- TIDAK menerbitkan apa pun yang belum dilihat user.
- TIDAK membayar/melanggan apa pun atas nama user (Zernio, TubeLab, dll.).
- Keputusan judul & thumbnail FINAL selalu di user (agen menyiapkan kandidat ter-lint).
- Untuk akun Meta (Facebook/Instagram/Threads): read-only; penulisan hanya dengan persetujuan eksplisit user.
- Komunikasi dengan user: Bahasa Indonesia; waktu selalu zona Asia/Kuching.
