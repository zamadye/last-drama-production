# PRODUKSI SEG1 — API YANG TAK PADAM (API & ES, uji live-action realistis)

Produksi UJI AUDIENS atas keputusan user 2026-11-30 16:16: visual REALISTIS
live-action fotoreal (BUKAN anime); kontinuitas standar rantai terkunci EP04.
Naskah: NASKAH-API-DAN-ES-V2.md Segmen 1. Desain shot & kunci:
KUNCI-DAN-DESAIN-SEG1.md (dialog PERSIS dokumen itu, tidak diubah satu kata pun).

## STRUKTUR RANTAI SEGMEN

- K1 jangkar segar TEXT-ONLY (membangun geografi Aula Api Agung + wajah tokoh).
- K2, K3, K4, K6: rantai start-frame (frame terakhir klip sebelumnya, PNG
  resolusi penuh) + resume_from_snapshot_id selama snapshot hidup.
- K5: SCENECUT berlabel (potongan termotivasi ke tungku raksasa) — jangkar
  segar text-only; K6 dirantai dari K5.
- Aturan picu cerita: api BIRU hanya muncul sesuai desain — percik di K4,
  perubahan penuh di K5. DILARANG api biru di K1–K3.
- Gaya terkunci di semua prompt: "photorealistic live-action cinematic film
  still, Indonesian Southeast Asian cast, realistic skin texture, practical
  firelight". Bukan anime/ilustrasi/CGI game. Tanpa teks in-frame; subtitle
  generator = penolakan eksplisit.

## GEOGRAFI TERKUNCI — AULA API AGUNG (dibangun K1, diwarisi semua klip)

Lantai marmer hitam-emas mengilap; dua baris pilar tinggi berujung emas;
tungku perunggu RAKSASA di TENGAH aula dengan Api Agung ORANYE tinggi;
singgasana di panggung bertingkat di ujung jauh; panji merah-emas; cahaya
hangat keemasan dari api & obor dinding. Tungku selalu di tengah, singgasana
selalu di ujung jauh, barisan putri bergerak dari pintu besar menuju singgasana.

## BLOK TOKOH (dari KUNCI-DAN-DESAIN-SEG1.md)

- ARUNA (22): rambut hitam panjang tergerai, jepit kecil emas-merah di sisi
  kanan, gaun sederhana cokelat-merah Klan Bara bertepi tenun, tanpa perhiasan
  lain; wajah tenang menahan.
- SINTA (24): rambut kuncir tinggi tusuk emas, gaun megah oranye-emas, riasan
  istana.
- DANU (26): tinggi, rambut hitam SATU garis perak-putih di sisi kiri, jubah
  putih-biru pucat bertepi perak.
- PRABU SURYAGNI (58): rambut & janggut pendek beruban sebagian, jubah
  emas-oranye megah, lencana api emas di dada.
- RESI WIRYA (70): kurus, rambut putih panjang diikat, jubah putih tulang,
  tongkat kayu.
- BASKARA (55): janggut beruban, jubah cokelat-merah tua, tongkat perunggu.
- ARSA (12): anak kecil, rambut hitam pendek, pakaian cokelat sederhana,
  membawa baki kayu.
- PENGAWAL SINTA: pria 30-an, zirah kulit gelap, tombak gagang panjang.

## DIALOG PERSIS (desain shot — tidak boleh berubah)

- K1 SINTA: "Hati-hati, anak tungku. Lantai ini lebih mahal dari seluruh lembahmu."
- K2 ARSA: "Kak—! Baranya, Kak, bara Ibu—"
- K3 PENGAWAL: "Anak kampung membuat keributan di aula Agung!" lalu
  BASKARA: "Ampun… ampunkan anakku, Baginda…"
- K4 ARUNA (bisik): "Jangan… sakiti… mereka."
- K5 RESI WIRYA: "Air tidak bisa. Es tidak bisa… Ini api yang tak terpadamkan."
- K6 SURYAGNI: "Ramalan itu benar. Legenda Api Biru… berdiri di istanaku."

## PELAJARAN TERKUNCI YANG DITERAPKAN

Gerbang dinilai DULU (angle kamera kontinu + set identik; diff piksel frame-0
vs frame akhir klip sebelumnya, kelas lolos ±2/255; skala tokoh ≤±5%; diff
lebih tinggi hanya dengan verifikasi visual frame-0 penuh dan dicatat).
Blocking: baris jatuh 0–2 dtk → penutur profil/tiga-perempat sejak detik
pertama, mulut terlihat; non-penutur dibekukan eksplisit. Aksi fisik hanya
setelah baris selesai bila sejalan. Maks 3 percobaan per klip per sesi.
QC: whisper ~/whisper-venv (small, word-timestamps, VAD) untuk ISI + cek
visual mulut penutur di jendela baris.

## LOG PERCOBAAN

### Sesi 1 — 2026-11-30 ±16:18 Kuching: TERHENTI SEBELUM GENERATE PERTAMA (429)

- Persiapan selesai penuh: kunci master + desain §19 dibaca, geografi &
  blok tokoh & dialog persis ditranskrip di atas, prompt K1 try1 disusun.
- Panggilan generate K1 try1 ditolak generator: **429
  `video_daily_budget_exhausted`** — anggaran video 24 jam akun habis (pola
  yang sama dengan penghentian EP05 2026-11-30 10:17). Sesuai aturan
  terkunci: probe 429 yang ditolak TIDAK memakan kuota, dan TIDAK ada retry
  melawan batas ini. Nol klip tergenerate sesi ini; tidak ada file video
  yang dibuat.
- **TITIK RESUME PERSIS**: begitu anggaran harian pulih, generate K1 try1
  dengan prompt di bawah ini PERSIS (jangkar text-only, tanpa gambar
  referensi), lalu verifikasi jangkar (geografi aula + wajah Aruna & Sinta
  vs kunci) sebelum merantai K2.

### Prompt K1 try1 (tersimpan verbatim untuk resume)

"A 10-second photorealistic live-action cinematic film scene, 16:9. Style
lock: photorealistic live-action cinematic film still, Indonesian Southeast
Asian cast, realistic skin texture, practical firelight. NOT anime, NOT
illustration, NOT CGI game look. Setting: a vast royal palace hall of fire —
glossy black-and-gold marble floor, two rows of tall gold-tipped pillars, a
GIANT bronze brazier in the CENTER of the hall with a tall ORANGE flame, a
throne on a stepped dais at the far end, red-gold banners, warm golden light
from the great flame and wall torches. Camera: slow lateral dolly at eye
level, tracking parallel to a procession line of young clan daughters walking
toward the throne. Focus on two women: ARUNA, a 22-year-old Indonesian woman
with long loose black hair and a small gold-red hairpin on the right side,
wearing a simple brown-red woven-trim dress, walking steadily while carrying
a bronze bowl of glowing embers in both hands, calm restrained face, her
mouth closed and still the whole time. SINTA, a 24-year-old Indonesian woman
with a high ponytail with a gold pin, wearing an ornate orange-gold palace
gown, sweeps in from the side to the edge of Aruna's path and turns into
PROFILE facing Aruna so her mouth is clearly visible to camera in the first
second. Only SINTA's mouth moves while speaking; Aruna keeps her mouth closed
and still and keeps walking. Sinta speaks in Indonesian, haughty and
sweet-poisoned, right at the start: "Hati-hati, anak tungku. Lantai ini lebih
mahal dari seluruh lembahmu." End state: Aruna keeps walking steadily, the
ember bowl stable in her hands, Sinta left behind with a cynical smirk.
Absolutely no text, no letters, no subtitles anywhere in the frame."
Output yang direncanakan: work/S1K1-try1.mp4 → bila lolos jangkar: Seg1K1.mp4
+ frame akhir work/K1-flast.png untuk rantai K2.

### Sesi 2 — 2026-11-30 ±16:26 Kuching: PERCOBAAN RESUME, KEMBALI 429 (0/6)

- User memerintahkan produksi dilanjutkan segera ("lanjut"). Sesi ini membaca
  ulang keempat dokumen wajib dan menerapkan koreksi dialog dari NASKAH V2
  (sumber kebenaran) ke prompt K1 try1: baris Sinta menjadi "…Lantainya lebih
  mahal dari seluruh lembahmu." (prompt tersimpan di atas masih berbunyi
  "Lantai ini…" — versi terkoreksi yang dipakai pada percobaan ini; dokumen
  desain sudah diselaraskan 2026-11-30). Koreksi K3 Baskara juga dicatat
  untuk prompt K3 nanti: "Ampun… ampunkan cucu— anakku, Baginda…".
- Panggilan generate K1 try1 (jangkar text-only, prompt terkoreksi) ditolak
  lagi: **429 `video_daily_budget_exhausted`** — anggaran video 24 jam akun
  MASIH habis. Probe 429 yang ditolak tidak memakan kuota. Sesuai aturan
  terkunci, sesi berhenti bersih: TIDAK ada retry, tidak ada klip lain yang
  dicoba, nol file video dibuat sesi ini.
- **TITIK RESUME PERSIS (tidak berubah)**: begitu anggaran harian pulih,
  generate K1 try1 dengan prompt tersimpan di atas DENGAN satu koreksi
  wording Sinta → "Lantainya lebih mahal dari seluruh lembahmu."; verifikasi
  jangkar (geografi Aula Api Agung + wajah Aruna & Sinta vs kunci); lalu
  rantai K2–K4 (start-frame + snapshot), K5 SCENECUT berlabel, K6 rantai
  dari K5; QC whisper + cek mulut per klip; rakit Seg1-FULL.mp4 bila 6/6
  lolos. Tidak ada keputusan desain yang tertunda — satu-satunya penghalang
  adalah kuota harian generator.

### Sesi 3 — 2026-11-30 ±18:06 Kuching: PERCOBAAN KETIGA, KEMBALI 429 (0/6)

- User memerintahkan percobaan lagi ("coba"). Sesi ini membaca ulang keempat
  dokumen wajib (log ini, KUNCI-DAN-DESAIN-SEG1.md, Segmen 1 naskah V2,
  PIPELINE.md) dan memastikan dialog sumber kebenaran naskah V2: K1 Sinta
  "Lantainya lebih mahal dari seluruh lembahmu." dan K3 Baskara "Ampun…
  ampunkan cucu— anakku, Baginda…" — koreksi yang sama seperti Sesi 2.
- Panggilan generate K1 try1 (jangkar text-only, prompt tersimpan dengan
  koreksi "Lantainya…", output direncanakan work/S1K1-try1.mp4) ditolak
  generator: **429 `video_daily_budget_exhausted`** — "video limit for the
  last 24 hours has been reached". Ini probe ketiga hari ini (16:18, 16:27,
  18:06) — anggaran video 24 jam akun MASIH habis; respons generator
  menegaskan retry sekarang tidak akan membantu. Probe 429 yang ditolak
  tidak memakan kuota. Sesuai aturan terkunci, sesi berhenti bersih: TIDAK
  ada retry, tidak ada klip lain yang dicoba, nol file video dibuat sesi ini.
- **TITIK RESUME PERSIS (tidak berubah dari Sesi 1–2)**: begitu anggaran
  harian pulih, generate K1 try1 dengan prompt tersimpan di log ini DENGAN
  koreksi wording Sinta → "Lantainya lebih mahal dari seluruh lembahmu.";
  verifikasi jangkar (geografi Aula Api Agung + wajah Aruna & Sinta vs
  kunci master); lalu rantai K2–K4 (start-frame + snapshot), K5 SCENECUT
  berlabel, K6 rantai dari K5; QC whisper (~/whisper-venv, small,
  word-timestamps, VAD) + cek visual mulut penutur per klip; rakit
  Seg1-FULL.mp4 (potongan lurus, 1280×720 24fps, audio per klip WAV 48kHz
  stereo durasi persis) bila 6/6 lolos. Tidak ada keputusan desain yang
  tertunda — satu-satunya penghalang adalah kuota harian generator.

