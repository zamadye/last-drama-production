# Pipeline Konten — Drama Anime AI-Video (Satu Niche: IG + YT)

Mulai 2026-11-25, atas keputusan user: SEMUA konten fokus ke satu niche ini — drama anime pendek AI-video dengan emosi + pelajaran hidup. Setup produksi mengikuti ~/workspace/oddchapter/AI-ANIME-SETUP-LOCKED.md (tidak boleh menyimpang tanpa keputusan user).

## Alur per episode (60 detik)

1. **Cerita** — tulis dokumen cerita di ~/workspace/oddchapter/stories/<slug>.md memakai template di bawah. Wajib: struktur reversal + loop, 6 beat, total naskah ±150 kata, ada konflik psikologis/emosional yang jelas dan SATU pelajaran hidup di kalimat penutup narator.
2. **Tokoh** — blok deskripsi tokoh (Inggris, untuk prompt) ditulis sekali di dokumen cerita dan dikunci; diulang PERSIS di semua prompt episode itu. Tokoh seri boleh dipakai lintas episode (mis. Raka & Ibu) dengan blok yang sama.
3. **Generate** — tepat 6 klip media.generate_video, BERURUTAN, klip berikutnya memakai resume_from_snapshot_id klip sebelumnya. Setiap prompt memuat: gaya terkunci, blok tokoh, adegan, jenis suara (narator dengan frasa terkunci ATAU dialog dengan format terkunci), dan frasa musik terkunci.
4. **Verifikasi suara** — ekstrak audio tiap klip, transkrip dengan whisper lokal (venv ~/workspace/oddchapter/.venv-tts, faster-whisper small, language id). Kalimat harus cocok dengan naskah; klip yang gagal boleh di-generate ulang (itu satu-satunya pengecualian kuota).
5. **QA visual** — ekstrak 1 frame per klip (detik ke-5), periksa konsistensi wajah/pakaian/latar/objek kunci dan tidak ada teks rusak yang mengganggu.
6. **Rakit** — ffmpeg concat 6 klip (masing-masing 10,0 dtk → master 60 dtk), caption Bahasa Indonesia dibakar dari file ASS (teks = naskah persis), kartu judul di awal (0,3–2,8 dtk). Thumbnail: frame adegan payoff (paling emosional) + teks judul besar saat editing.
7. **Caption FB + thumbnail** — WAJIB tiap render selesai, mengikuti ~/workspace/oddchapter/pipeline/CAPTION-THUMBNAIL.md: caption FB = judul menusuk + tepat 1 paragraf pola cermin→tusukan→pelajaran→pertanyaan reflektif; thumbnail = frame payoff + teks besar 3 baris (baris terakhir kuning) yang mencabik perasaan.
8. **Paket upload** — buat request JSON di ~/workspace/oddchapter/queue/ (ikuti pola queue/BEKAL-60S.json): judul ≤100 karakter dengan #Shorts, deskripsi (ringkasan + pelajaran + label fiksi & AI), tags, categoryId 1 (Film & Animation), madeForKids=false, containsSyntheticMedia=true, visibility public, provenance diisi JUJUR (AI-generated clips + ffmpeg assembly).
9. **Distribusi (niche sama di dua platform)**:
   - YouTube Shorts (channel Last Drama) via uploader Zernio Muse: dry-run → --send. CATATAN: per 2026-11-25 akun Zernio berstatus PAUSED (billing) — posting tertahan sampai user menyelesaikan pembayaran; jangan coba jalur bayar sendiri.
   - Instagram Reels: video yang sama diunggah ke akun IG user sebagai Reel dengan caption versi IG (hook 1 baris + pelajaran + hashtag) dan label AI. Penjadwalan/pengunggahan IG hanya setelah user menyetujui akun & paketnya.
10. **Catat hasil** — setelah terbit, tulis post ID/URL ke published.json (otomatis oleh uploader untuk YT) dan satu baris ringkasan episode ke ~/workspace/oddchapter/pipeline/EPISODES.md.

## Template dokumen cerita

```
# <Judul> (<kode episode, mis. BEKAL-02>)
Tokoh (blok terkunci):
- <Nama>: "<deskripsi Inggris persis untuk prompt>"
Latar utama: <tempat yang berulang>
Objek kunci: <satu objek yang berubah maknanya>
Konflik psikologis: <satu kalimat>
Pelajaran: <satu kalimat — jadi kalimat penutup narator>

| # | Beat | Suara | Adegan | Kalimat persis |
| 1 | Hook 0-10 | Narator | ... | "..." |
| 2 | Setup 10-20 | Dialog | ... | A: "..." B: "..." |
| 3 | Eskalasi 20-30 | Narator/Dialog | ... | "..." |
| 4 | Turn 30-40 | Narator | ... | "..." |
| 5 | Payoff 40-50 | Dialog | ... | A: "..." B: "..." |
| 6 | Button 50-60 | Narator | ... | "<pelajaran>" |
```

## Aturan Kontinuitas Klip (user, 2026-11-26 — berlaku SEMUA produksi: drama & komedi)

- **Di dalam satu segmen** (satu lokasi, satu rangkaian shot berkelanjutan): klip WAJIB antre ketat — klip berikutnya hanya dibuat setelah klip sebelumnya selesai dan memakai snapshot-nya. Detik terakhir klip sebelumnya dan detik pertama klip berikutnya harus NYAMBUNG sebagai satu adegan: posisi tokoh, arah pandang, dan aksi yang sedang berjalan diteruskan persis; dialog mengalir tanpa terasa putus; prompt klip lanjutan menyatakan eksplisit bahwa adegan melanjutkan momen terakhir klip sebelumnya. TIDAK boleh ada lompatan scene/angle di tengah segmen.
- **Antar segmen** (scene berpindah lokasi): segmen BOLEH digenerate paralel oleh agen berbeda, asalkan semuanya mengikuti kunci master yang sama (blok tokoh verbatim + frame emas) dan naskah — supaya saat cerita berpindah tempat, hasilnya tetap terasa satu cerita, bukan dua video berbeda.
- **Membuka segmen baru** (user, 2026-11-26): wajib diawali JANGKAR tokoh — generate dulu 1–2 klip pembuka sebagai referensi karakter di lokasi baru (atau buat foto kunci karakter untuk segmen itu), verifikasi wajah/penampilan tokoh cocok dengan kunci master/frame emas, BARU rantai sisa klip segmen dari jangkar tersebut. Jangkar yang salah tokoh wajib dibuat ulang sebelum melanjutkan, karena semua klip berikutnya mewarisinya.

## Ritme

- Target awal: 1 episode per hari produksi (6 generate + verifikasi + rakit), tayang YT Shorts + IG Reels di hari yang sama.
- Evaluasi tiap 7 episode: retensi & komentar menentukan tema cerita berikutnya (keluarga, persahabatan, sekolah, mimpi vs realita).

## Addendum 2026-11-29 — Koreksi Produksi User (berlaku EP04 dan semua produksi berikutnya)

1. **Angle kamera wajib benar & eksplisit** — setiap klip dirancang dulu dengan desain shot lengkap (§19 skill Cinematic Shot Direction): shot size, camera angle, camera height, lens feel, camera movement, komposisi, blocking, eyeline — ditulis dalam bahasa kamera yang tepat dan bermotivasi naratif, bukan asal/generik. Desain shot ditulis ke catatan produksi SEBELUM generate.
2. **Backsound dua tingkat (ducking)** — pada tahap perakitan master: musik dibuat sedikit LEBIH TINGGI saat tidak ada dialog; saat dialog masuk musik TURUN tetapi TETAP TERDENGAR (tidak hilang, tidak menutupi dialog). Mempertegas aturan bed piano kontinu (master wajib selalu bermusik).
3. **State transfer antar klip** — frame terakhir klip N dan frame pertama klip N+1 harus pose/keadaan yang SAMA PERSIS: gerakan yang dimulai di satu klip DISELESAIKAN di klip berikutnya (ilustrasi user: tokoh mulai duduk di Klip 01 pada 0–10 dtk; Klip 02 mulai dari pose tengah-duduk yang sama persis pada 10 dtk dan menyelesaikan duduknya pada 20 dtk). Target: episode terasa SATU klip utuh, bukan puluhan klip yang disatukan. Klip lanjutan digenerate dari snapshot klip sebelumnya dan prompt-nya menyatakan eksplisit pose awal = pose akhir klip sebelumnya.

## Addendum 2026-11-29 (2) — STANDAR RANTAI TERKUNCI (disetujui user 22:38; dibuktikan pada rantai EP04 Seg1 K1–K3; berlaku SEMUA rantai klip berikutnya)

1. **Jangkar frame-awal eksplisit** — setiap klip lanjutan digenerate dengan frame terakhir klip sebelumnya diekstrak sebagai PNG resolusi penuh dan diberikan sebagai start-frame (image-to-video), DIKOMBINASIKAN dengan resume_from_snapshot_id klip sebelumnya bila snapshot masih hidup. Bila snapshot invalid/kedaluwarsa, start-frame saja — dan dicatat di catatan produksi. Snapshot-resume SAJA terbukti tidak cukup (ronde 1 EP04: framing melompat, latar bergeser).
2. **Desain shot §19 sebelum generate** — per klip, ditulis ke catatan produksi: angle/posisi kamera, gerakan, blocking, state-in yang diwarisi (keadaan akhir AKTUAL klip sebelumnya, bukan rancangan), state-out yang direncanakan.
3. **Penilaian GERBANG DULU, terukur** — per sambungan, dua kriteria gerbang dinilai pertama dan bersifat mutlak: (G1) angle/posisi kamera kontinu — tidak salah tempat di titik sambungan DAN tidak pindah tempat/reframe/close-up liar di dalam klip (gerakan kamera tunggal yang termotivasi — mis. pan lambat mengikuti langkah — diperbolehkan); (G2) set identik — ruangan & tata letak yang sama di titik sambungan dan sepanjang klip. Ukuran objektif: mean absolute pixel difference frame 0 klip lanjutan vs frame akhir klip sebelumnya (kelas lolos ±2/255; pita noise jangkar terbukti 1,89–2,34) dan skala tokoh ≤ ±5%. Setelah gerbang: pose transfer, whisper isi dialog, lip-sync visual, konsistensi tokoh vs frame emas. Kandidat yang gagal gerbang TIDAK dipasang, berapa pun nilai kriteria lainnya. Maks 3 percobaan per klip per sesi; semua kandidat tersimpan di folder work/ episode. **BATAS KERAS LINTAS SESI (keputusan user 2026-11-30 22:12): total roll per klip di SEMUA sesi maksimal 6. Lewat 6 roll tanpa lolos, strategi WAJIB ganti — SCENECUT berlabel atau elipsis — bukan roll ulang lagi di sesi berikutnya.** Dasar: anggaran generator menghitung setiap roll (termasuk yang ditolak QC); EP05 Seg5K1 membakar 12+ roll lintas 6 sesi untuk nol klip (2026-11-30) — kebocoran yang tidak boleh terulang.
4. **Blocking menyesuaikan model (pola dialog mode resume/I2V)** — terbukti: model selalu menaruh baris pertama di detik 0–2 dan waktu datangnya TIDAK bisa digeser lewat prompt; tetapi VISIBILITAS mulut bisa direkayasa lewat blocking: penutur menoleh ke profil dalam detik pertama, dan tokoh lawan/penutur berikutnya masuk frame LEBIH AWAL, supaya setiap baris terucap dengan mulut penutur terlihat dan mulut lawan tertutup. Terapkan sejak desain shot, bukan sebagai perbaikan.
5. **Penggabungan** — potongan LURUS (straight cut) tepat di titik transfer; TANPA cross-dissolve/blend untuk menyamarkan sambungan. Trim hanya untuk mencapai titik pose terbaik, dan jumlah frame yang ditrim dilaporkan. Kemulusan harus datang dari state transfer, bukan trik transisi.

## Addendum 2026-12-02 — GERBANG VERIFIKASI RAKITAN (audit tools check; mengikat SEMUA produksi)

Latar: rakitan pilot Babak 1 Revisi 3 lolos semua QC lama (decode 3.120 frame + durasi format + SHA-256) padahal stream videonya runtuh timestamp-nya (66,67 dtk vs audio 130,26 dtk) — pemutar user membekukan gambar. Audit penuh: `~/workspace/oddchapter/pipeline/AUDIT-TOOLS-CHECK.md`.

1. **verify_video.py WAJIB** — setiap rakitan/master/belahan final harus lolos `python3 ~/workspace/oddchapter/tools/verify_video.py <file>` dengan `VERDICT: LOLOS` (exit 0) SEBELUM ditunjukkan ke user, diunggah ke Drive, atau dikirim ke Zernio. Pemeriksaan: durasi per-stream konsisten, pts monoton & pts terakhir ≈ durasi, jumlah frame ≈ durasi × fps nominal, probe seek 10/50/90% ada & bergerak, faststart (moov sebelum mdat). Verdict dicatat di catatan produksi.
2. **Peringatan dts/pts dari ffmpeg BUKAN "artefak"** — peringatan semacam itu berarti file GAGAL sampai verify_video.py membuktikan sebaliknya. Dilarang mengabaikannya dalam laporan QC.
3. **Pengiriman versi perbaikan = nama file BARU** (klien chat menyajikan cache di bawah nama yang sama — terbukti 2026-12-02). Setiap pengiriman media menyebut nama file + ukuran byte + 8 digit awal SHA-256.
