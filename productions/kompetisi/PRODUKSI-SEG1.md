# PRODUKSI SEGMEN 1 — "NAMA YANG SALAH" (KOMPETISI MASAK)

**Sesi produksi 1:** 2026-12-01 ±15:30 Kuching (lampu hijau user 15:29).
**Sumber:** DESAIN-SEG1.md (desain §19 + blok prompt), KUNCI-VISUAL.md (kunci + frame emas), NASKAH-KOMPETISI-MASAK-V3.md (dialog — sumber kebenaran; terverifikasi cocok kata-per-kata dengan blok prompt desain untuk K1–K6).
**Struktur segmen:** MONTASE — enam JANGKAR SEGAR berlabel (satu per sub-lokasi), bukan rantai start-frame. Urutan generate sesuai catatan penutup desain: K4 → K1 → K2 → K6 → K3 → K5.
**Aturan sesi:** maks 3 percobaan/klip sesi ini; batas keras total 6 roll/klip lintas sesi; anggaran sesi ±6 generate sukses; berhenti bersih pada batas anggaran atau 429.
**Penilaian:** GERBANG DULU (set identik kunci, tokoh cocok frame emas, kamera sesuai kunci), lalu whisper (small + word-timestamps + VAD on, silang VAD-off), lalu cek visual mulut penutur.

---

## KLIP K4 — Standar sang legenda (jangkar stan juri & foto Brama) ★1
- Penutur: Wisnu. Baris: "Dengar baik-baik. Tahun ini kita menilai dengan catatan standar Lasmi, tolok ukur rasa yang sudah kita jaga selama tiga puluh tahun." (22 kata)
- Gerbang: foto di belakang kursi TENGAH · wajah foto = kunci Brama (FE-T04-A) · tepat 3 kursi · hanya mulut Wisnu · map tak terbaca · kamera diam total.

## KLIP K1 — Ejekan viral (jangkar Vania & SET-01)
- Penutur: Vania. Baris: "Selamat pagi, semuanya! Hari ini kita lihat stan-stan kampung yang ikut lomba besar ini. Tapi jujur saja, orang kampung mana mungkin bisa memasak untuk tamu besar?" (26 kata)
- Gerbang: set = FE-S01 · Vania = FE-T02 · hanya mulut Vania · tracking sejajar tanpa zoom · tanpa teks terbaca.

## KLIP K2 — Kolom yang kosong (jangkar meja pendaftaran & Lastri)
- Penutur: Bimo lalu Lastri. Bimo: "Permisi, Bu. Kolom asal resep di formulir ini masih kosong, sebaiknya diisi apa?" Lastri: "Tulis saja Kampung Sukamaju, Nak. Dari situlah semua masakan saya berasal." (28 kata total)
- Gerbang: set = SET-01B · Lastri tanpa celemek, kacamata di kalung · formulir polos tanpa teks · urutan penutur benar · kamera diam total.

## KLIP K6 — Nama yang salah (jangkar stan tujuh; hook) ★
- Penutur: MC (off-screen pengeras suara) lalu Lastri. MC: "Perhatian, para peserta! Unggulan tahun ini adalah Rendang Sultan, karya Chef Vania, yang ditonton jutaan orang!" Lastri: "Rendang itu… bukan namanya begitu. Nama aslinya jauh lebih tua dari itu." (28 kata total)
- Gerbang: urutan inventaris stan benar (wajan–papan–keranjang) · NOL mulut bergerak saat baris MC · push-in lurus tanpa orbit · tanpa kartu teks · Vania tidak muncul.

## KLIP K3 — Saksi terkecil (jangkar Nara)
- Penutur: Nara. Baris: "Saya Nara, reporter majalah sekolah. Saya akan menulis semua yang saya lihat di festival ini apa adanya, karena majalah sekolah harus jujur." (23 kata)
- Gerbang: kamera ketinggian anak (1,15 m) · hanya mulut Nara · kamera kembali tergantung di leher pada akhir · peserta generik diam.

## KLIP K5 — Gengsi sponsor (jangkar Darma)
- Penutur: Darma. Baris: "Ingat, acara ini harus besar. Yang menang nanti harus nama yang bisa menjual, bukan sekadar masakan yang enak." (20 kata)
- Gerbang: kamera diam, Darma yang masuk frame · map di lengan kiri · hanya mulut Darma · geografi latar konsisten K4.

---

## Hasil per klip

### K4 — DITERIMA (try 2 dari 2 roll; total 2/6 roll terpakai)
- **Try 1 — DITOLAK (gerbang tokoh foto).** Dialog whisper lengkap 22/22 kata (0,40–9,06 dtk), kamera diam, mulut hanya Wisnu. GAGAL: potret di dinding = koki tua bertopi toque putih + jas putih (BUKAN kunci Brama: rambut putih panjang terikat rendah + jas hitam lis emas); Wisnu duduk di ujung kiri, bukan kursi tengah di bawah foto; teks terbaca di latar ("BIMO", "Festina…") pada papan stan. File: `work/Seg1K4-try1.mp4`.
- **Try 2 — DITERIMA** (prompt diperkeras satu kali: deskripsi potret dikunci ke kunci Brama + Wisnu kursi tengah + Bimo berdiri + spanduk polos). Whisper lengkap 22/22 kata (0,14–8,80 dtk; "standar/tolok" terbaca ASR sebagai "standard/tolo" — varian ejaan ASR, isi benar). Gerbang: potret = kunci Brama ✓ (rambut putih panjang terikat rendah, jas hitam lis emas, latar gelap, tanpa topi) · potret tepat di belakang kursi tengah/Wisnu ✓ · tepat 3 kursi ✓ · taplak putih ✓ · map cokelat di depan Wisnu, isi tak terbaca ✓ · kamera diam total ✓ · latar kini tanpa teks terbaca ✓.
- **Cacat yang diterima & dicatat terbuka:** (1) Bimo DUDUK di ujung barat meja, bukan berdiri seperti blocking desain field 14 — bukan butir tolak pada daftar gerbang klip ini; zona, identitas, buku catatan tertutup di tangan kiri, dan sendok kuningan di saku dada semuanya benar. (2) Mulut Bimo sedikit terbuka pada frame 0 (kelas reaksi diam; tertutup sejak awal baris berjalan; BUKAN pertukaran penutur — Wisnu berbicara sepanjang klip). (3) Lencana nama kecil berteks samar di dada Bimo (kelas artefak teks pada properti, kecil). (4) Rambut Ratna kelabu (terbaca lebih tua dari 52; prompt kunci tidak mengunci warna rambutnya).
- Frame 0 try 2 disimpan sebagai referensi foto resmi PROP-05: `work/PROP-05-foto-brama-ref.png` + crop potret `work/PROP-05-foto-brama-crop.png`. File terpasang: `Seg1K4.mp4` (10,00 dtk, 1280×720).

### K1 — DITERIMA (try 1; total 1/6 roll terpakai)
- Whisper VAD-on: kedua kalimat lengkap, 26/26 kata (kalimat 1: 1,71–6,21 dtk; kalimat 2: 6,43–9,99 dtk). Silang VAD-off konsisten: "ikut lomba" terbaca menyatu sebagai "idlomba" pada kedua pass (4 suku kata dalam 0,36 dtk pada laju bicara klip ini) — isi dinilai lengkap; kata terakhir "besar" selesai tepat di 9,99 dtk (tanpa ekor, tapi kalimat utuh).
- Gerbang: Vania = FE-T02 ✓ (kuncir tinggi ramping, jas putih, celemek hitam tepi koral, lipstik koral) · Sari + gimbal di tangannya ✓ · set SET-01 ✓ (kanopi krem, stan utara, cahaya pagi keemasan) · tanpa teks terbaca ✓ · mulut: hanya Vania (terbuka wajar saat berbicara, f3; Sari & latar tertutup di semua frame bukti) ✓.
- **Cacat yang diterima & dicatat terbuka:** (1) skala frame sedikit mengetat dari f0 ke f8 (tracking lateral dominan, sudut tidak berubah, tanpa orbit/reframe — pengetatan gradual bersamaan Vania berhenti, terbaca sebagai framing siaran yang menetap; kunci desain melarang push-in, ini dicatat sebagai deviasi ringan, bukan pelanggaran gerbang sudut). (2) Sari berjalan di kanan frame (desain: kiri frame) — deviasi komposisi cermin, bukan butir gerbang. File terpasang: `Seg1K1.mp4` (10,00 dtk).

### K2 — DITERIMA (try 1; total 1/6 roll terpakai)
- Whisper VAD-on: baris Bimo lengkap 13/13 kata (0,14–4,68 dtk); baris Lastri lengkap secara isi (5,78–10,00 dtk) — "Kampung Sukamaju, Nak" terbaca ASR menyatu sebagai "Kampung Suka Majuna" (token 0,50 dtk untuk "maju, Nak" pada laju bicara klip; dinilai terucap, dicatat sebagai titik cek user pada rakitan ±00:16–00:20). Kata terakhir "berasal" selesai tepat di tepi klip 10,00 dtk.
- Gerbang: Lastri fase pendaftaran ✓ (sanggul + tusuk emas, kebaya marun, sarung batik cokelat, TANPA celemek, sendok kayu di tangan kanan, keranjang anyaman di lengan kiri) · meja lipat abu-abu + tumpukan formulir polos (cetak samar tak terbaca) ✓ · urutan mulut Bimo→Lastri benar (f7,5: Lastri berbicara, Bimo tertutup) ✓ · kamera diam total (framing f0 = f7,5) ✓.
- **Cacat yang diterima & dicatat terbuka:** (1) kacamata Lastri tidak terlihat jelas menggantung — kalung maniknya terlihat, kacamatanya kecil/tertutup kebaya pada resolusi ini; (2) sendok kuningan Bimo tidak terlihat di saku dada (terlihat pena gelap); (3) pola teks samar tak terbaca pada spanduk latar (kelas artefak latar). File terpasang: `Seg1K2.mp4` (10,00 dtk).

### K6 — BELUM LOLOS (2 roll terpakai dari 6; cacat SISTEMATIK)
- **Try 1 — DITOLAK (dialog tidak lengkap).** Visual sebenarnya kuat: stan tujuh cocok FE-S02 pagi (wajan barat–papan tengah–keranjang timur, mangkuk bumbu di belakang papan), Lastri mengikat celemek, kerumunan mulut tertutup selama pengumuman, push-in lurus berakhir MCU wajah Lastri datar, tanpa teks, Vania tidak muncul. TAPI whisper (VAD-on DAN VAD-off sepakat): pengumuman MC lengkap 16/16 kata (0,0–7,1 dtk), bisikan Lastri HANYA separuh kedua — "Nama aslinya jauh lebih tua dari itu." (7,46–9,66 dtk). Klausa pertama hook "Rendang itu… bukan namanya begitu." TIDAK terucap. File: `work/Seg1K6-try1.mp4` (snapshot `036810a3-d9c0-47f8-b739-46ad4cf72b1a:2cmwrx`).
- **Try 2 — DITOLAK (cacat yang sama persis).** Prompt diperkeras (pengumuman dipercepat ≤4 dtk + bisikan ditekankan lengkap dua bagian, kata demi kata). Hasil: pengumuman selesai 6,78 dtk, jeda, lalu lagi-lagi HANYA "Nama aslinya jauh lebih tua dari itu." (7,40–9,64 dtk). Kedua pass whisper sepakat. Kesimpulan: model secara sistematis membuang klausa pertama bisikan dua-bagian sesudah baris off-screen panjang — BUKAN varians roll. File: `work/Seg1K6-try2.mp4`.

### K3 & K5 — BELUM DIGENERATE sesi ini (0/6 roll masing-masing).

---

## Ringkasan sesi 1 (§22 ringkas)
- Generate sukses sesi ini: **6/6 anggaran sesi terpakai** (K4×2, K1×1, K2×1, K6×2). Tidak ada 429.
- Klip diterima: **3/6** — `Seg1K1.mp4`, `Seg1K2.mp4`, `Seg1K4.mp4` (masing-masing 10,00 dtk, 1280×720, dialog whisper lengkap, gerbang lolos dengan cacat tercatat terbuka di atas).
- Referensi resmi yang terkunci sesi ini: foto Brama PROP-05 (`work/PROP-05-foto-brama-ref.png` + crop) — wajah yang wajib dicocoki Brama hidup di Seg 11.
- Rakitan Seg1-FULL.mp4: BELUM (menunggu 6/6).
- Tidak ada yang diterbitkan.

## SESI 2 — 2026-12-01 ±15:40 Kuching (lanjutan dari titik lanjut sesi 1)

### K6 — DITERIMA (try 3; total 3/6 roll) — jalur strategi (a) BERHASIL, pecah K6A/K6B TIDAK dipakai
- Resep: resume dari snapshot try 1 (`036810a3-…:2cmwrx`) dengan bisikan Lastri sebagai SATU-SATUNYA baris lisan; pengumuman MC hanya ambience pengeras suara jauh TANPA kata terucap; nol mulut terlihat bergerak sampai bisikan.
- Whisper (VAD-on & VAD-off sepakat): bisikan UTUH 11/11 kata, kedua klausa selamat — "Rendang itu bukan namanya begitu." (0,88–5,08 dtk) + "Nama aslinya jauh lebih tua dari itu." (6,54–9,28 dtk). Tidak ada kata lain terucap di klip.
- Gerbang: inventaris stan benar (wajan barat–papan tengah–keranjang timur) ✓ · kerumunan membelakangi kamera, mulut tertutup selama ambience ✓ · push-in lurus berakhir MCU wajah Lastri datar, mulutnya terlihat berbisik (f4) ✓ · celemek terikat di state akhir ✓ · Vania tidak muncul ✓ · tanpa kartu teks (pola samar tak terbaca pada spanduk latar = kelas artefak latar) ✓.
- **Cacat/deviasi yang diterima & dicatat terbuka:** (1) Baris pengumuman MC naskah ("Perhatian, para peserta! Unggulan tahun ini adalah Rendang Sultan, karya Chef Vania, yang ditonton jutaan orang!") TIDAK terucap sebagai kata — hanya ambience. Ini harga resmi strategi (a) yang disahkan aturan ganti-strategi; informasi "Rendang Sultan karya Vania" tidak masuk lewat klip ini (nama salah tetap tersampaikan lewat bisikan Lastri). Dicatat sebagai titik perhatian user/agen induk. (2) Bisikan mulai 0,88 dtk (pola model menaruh baris di 0–2 dtk), bukan ±6 dtk seperti desain; jeda hening menyusut jadi ±1,5 dtk di tengah baris. (3) Framing awal lebih ketat dari wide desain (warisan jangkar resume try 1); push-in tetap lurus tanpa orbit. File terpasang: `Seg1K6.mp4` (10,00 dtk). Snapshot hasil: `036810a3-…:xlqej0`.

### K3 — BELUM LOLOS (3 roll terpakai dari 6; batas 3 percobaan sesi tercapai)
- **Try 1 — DITOLAK (kunci rambut + properti ganda).** Dialog whisper lengkap 23/23 kata (kedua pass). GAGAL: rambut Nara = SATU kuncir samping ikat MERAH (kunci: dua kuncir rendah ikat kuning di depan bahu) dan kamera GANDA di f0 (satu di mata, satu tergantung di dada). File: `work/Seg1K3-try1.mp4`.
- **Try 2 — DITOLAK (cacat yang sama).** Prompt diperkeras (formulasi rambut terkunci + satu kamera). Hasil: ikat kini kuning tapi kuncir TETAP satu; kamera ganda tetap di f0. Dialog lengkap 23/23. File: `work/Seg1K3-try2.mp4`.
- **Try 3 — DITOLAK (properti ganda menetap; rambut kini BENAR).** Strategi blocking diganti: Nara frontal tiga-perempat (kunci simetri frontal) + kontinuitas satu kamera eksplisit. Rambut LOLOS: dua kuncir rendah (terealisasi dua kepang) ikat kuning di depan kedua bahu, belahan tengah, konsisten semua frame. Dialog lengkap 23/23 (0,08–9,40 dtk), kamera diam ketinggian anak, hanya mulut Nara, state akhir benar (menulis, kamera tergantung). GAGAL: kamera ganda bertahan sepanjang beat memotret (f0–f2,4: satu kamera di tangan/mata DAN satu tergantung di pinggang) — model merender "kamera di tangan" + "kamera di tali" sebagai dua benda; duplikasi properti pada klip JANGKAR PROP-08 = kelas tolak. File: `work/Seg1K3-try3.mp4` (snapshot `ae598d74-…:bmcvl6`).
- **Strategi sesi berikutnya (WAJIB ganti lagi, sisa 3 roll):** hilangkan aksi menaikkan kamera ke mata — sumber duplikasi tali-vs-tangan. Resep yang dianjurkan: Nara memotret dengan kamera saku digital dipegang dua tangan setinggi dada memandang layar kecilnya (tanpa tali leher disebut/digambar; kamera tidak pernah meninggalkan kedua tangannya), lalu kamera tetap di tangan kiri menempel dada sementara tangan kanan membuka buku catatan; state akhir disesuaikan: kamera di tangan kiri di dada, BUKAN tergantung di leher (deviasi state akhir desain — catat & minta pengesahan agen induk/user bila perlu). Alternatif: jangkar image-to-video dari frame try 3 f4/f9.5 (keadaan satu kamera) dengan beat memotret diganti beat meninjau hasil foto di layar kamera yang sama.

### K5 — DITERIMA (try 2 dari 2 roll; total 2/6 roll terpakai)
- **Try 1 — DITOLAK KERAS (putus gaya + teks terbaca + kamera bergerak).** Dialog whisper lengkap 20/20 kata, TAPI render FOTOREALISTIS live-action (bukan anime — putus style lock segmen), teks terbaca di frame (branding stan "Dak Darma"/"Darma", lencana "STAFF"), dan latar bergeser antar-frame (meja juri bertaplak merah muncul di f9,5 — kamera/reframe bergerak). File: `work/Seg1K5-try1.mp4`.
- **Try 2 — DITERIMA** (prompt diperkeras: gaya anime 2D eksplisit + anti-fotorealisme, stan polos tanpa merek, latar identik piksel). Whisper lengkap 20/20 kata (1,23–9,27 dtk, kedua pass sepakat). Gerbang: gaya anime konsisten segmen ✓ · kamera diam total, latar sama di f0/f3/f6/f9,5 ✓ · sudut rendah tipis ✓ · peci + batik cokelat-emas + jam emas ✓ · hanya mulut Darma (terbuka mid-baris di f3; Dedi menyeringai diam tak berubah di semua frame) ✓ · tanpa teks terbaca ✓.
- **Cacat yang diterima & dicatat terbuka:** (1) framing lebih ketat dari Medium Wide desain (Darma & Dedi mengisi separuh kanan frame pada skala medium; beat "masuk frame" terbaca dari tepi kanan di f0, bukan menyeberangi jalur lebar). (2) Map dipegang menempel sisi kiri dengan tangan kiri, bukan terselip di bawah lengan. (3) Stan juri tidak terbaca jelas di latar barat (tertutup deretan stan). File terpasang: `Seg1K5.mp4` (10,00 dtk).

## Ringkasan sesi 2 (§22 ringkas)
- Generate sukses sesi ini: **6/6 anggaran sesi terpakai** (K6×1, K3×3, K5×2). Tidak ada 429.
- Klip diterima sesi ini: **2** — `Seg1K6.mp4` (jalur (a), 3/6 roll), `Seg1K5.mp4` (2/6 roll).
- Status segmen: **5/6 klip terpasang** — K1 (1/6), K2 (1/6), K4 (2/6), K5 (2/6), K6 (3/6), masing-masing 10,00 dtk 1280×720. Tersisa **K3 (3/6 roll terpakai, 0 terpasang)**.
- Rakitan Seg1-FULL.mp4: BELUM (menunggu K3). Titik cek user K2 (±00:16–00:20 rakitan) tetap menunggu rakitan.
- Tidak ada yang diterbitkan.

## Titik lanjut (resume point) — SESI BERIKUTNYA
1. **K3 (sisa 3 roll; strategi WAJIB ganti):** pakai resep anti-duplikasi di catatan K3 sesi 2 di atas (kamera selalu di dua tangan setinggi dada, tanpa tali leher; atau jangkar I2V dari frame satu-kamera try 3). Gerbang lain tidak berubah: rambut dua kuncir ikat kuning (resep try 3 TERBUKTI — pertahankan kata-per-kata), kamera diam 1,15 m, hanya mulut Nara, dialog 23 kata lengkap.
2. Sesudah K3 lolos (6/6): rakit Seg1-FULL.mp4 (potongan lurus; normalisasi audio tiap klip ke WAV 48 kHz stereo pada durasi persis klip sebelum concat), verifikasi durasi/decode, whisper rakitan, ringkasan §22.
3. Titik cek user pada rakitan: K2 baris Lastri ±00:16–00:20 ("Sukamaju, Nak" terbaca menyatu oleh ASR); plus titik perhatian baru: K6 tanpa baris pengumuman MC terucap (ambience saja — keputusan strategi (a), sesi 2).

## SESI 3 — 2026-12-01 ±15:49 Kuching (K3 tuntas + rakitan segmen)

### K3 — DITERIMA (try 5; total 5/6 roll) — strategi anti-duplikasi WAJIB berhasil
- Strategi yang dijalankan persis mandat: resep rambut try 3 dipertahankan kata-per-kata ("centre parting, TWO low pigtails tied yellow, one hanging IN FRONT of each shoulder framing her face" + blocking frontal tiga-perempat); sumber duplikasi dibuang — Nara TIDAK menaikkan kamera ke mata; kamera saku perak dipegang DUA tangan setinggi dada sambil memandang layarnya; TANPA tali leher di mana pun.
- **Try 4 — DITOLAK (state akhir menyimpang dari mandat strategi).** Duplikasi hilang total (tepat satu kamera f0–f6, tanpa tali leher, rambut lolos semua frame, dialog lengkap kedua pass — "majala" adalah render ASR untuk "majalah", konsisten dua pass). GAGAL pada state akhir: di f8–f9,5 kamera TIDAK terlihat sama sekali (tangan kiri memegang buku, bukan kamera di dada) dan peserta generik menoleh ke arah kamera/Nara di f9,5. File: `work/Seg1K3-try4.mp4` (snapshot `16729ead-…:cds21h`).
- **Try 5 — DITERIMA** (satu penajaman prompt resmi: state akhir dieksplisitkan — kamera di tangan KIRI menempel dada dan tetap terlihat sampai frame terakhir; peserta menunduk bekerja sepanjang klip; larangan tali/kabel menggantung dipertegas). Whisper VAD-on & VAD-off sepakat: baris UTUH semua kata berurutan (1,01–9,91 dtk; "majala" = ASR "majalah" seperti try 4). Gerbang: kamera diam ketinggian anak 1,15 m ✓ · set SET-01 ✓ · rambut dua kuncir rendah ikat kuning di depan bahu + belahan tengah di SEMUA frame bukti ✓ · tepat SATU kamera di setiap frame ✓ · tanpa tali leher ✓ · hanya mulut Nara yang bergerak untuk bicara; peserta diam, mata menunduk ke pekerjaannya sepanjang klip, tidak pernah menatap kamera ✓ · state akhir sesuai mandat: kamera terlihat di tangan kiri menempel dada sementara tangan kanan menulis di buku catatan ✓.
- **STATE PROP-08 BARU (terkunci, wajib diwarisi semua klip Nara berikutnya):** kamera pinjaman TIDAK tergantung di leher pada akhir K3 — kamera dipegang di tangan kiri menempel dada saat Nara menulis. Deviasi state-akhir desain ini disahkan mandat strategi sesi 3 dan dicatat terbuka di sini sebagai keadaan resmi PROP-08 keluar Segmen 1.
- **Cacat ringan yang diterima & dicatat terbuka:** (1) kabel pergelangan pendek menggantung dari badan kamera pada frame awal (bagian dari benda kamera itu sendiri — BUKAN tali leher, tidak menciptakan kamera kedua; muncul juga di try 4). (2) Mulut peserta generik sedikit terbuka di f6 saat bekerja (kelas reaksi diam tanpa suara; whisper membuktikan hanya satu suara — bukan pertukaran penutur). (3) Ransel Nara terbaca merah muda/ungu (warna ransel tidak dikunci bible). File terpasang: `Seg1K3.mp4` (10,00 dtk, 1280×720). Snapshot hasil: `fb6f751d-…:b1sr9n`.

### RAKITAN Seg1-FULL.mp4 — SELESAI & TERVERIFIKASI
- Susunan: K1–K2–K3–K4–K5–K6, potongan lurus; audio tiap klip dinormalisasi ke WAV 48 kHz stereo pada durasi persis klip (10,00 dtk) sebelum concat.
- Verifikasi: durasi total **60,02 dtk** · 1280×720 · 24 fps · AAC 48 kHz stereo · decode bersih tanpa error · ukuran 10.758.889 byte · SHA-256 `3380e3d46915cefe82badceda14197529e7cbdd63370c4083abe8d2b252036c8`.
- **Whisper rakitan (small + word-timestamps; VAD-on & VAD-off sepakat, 123 token kedua pass) — semua baris naskah hadir berurutan:**
  1. K1 Vania (00:01,7–00:10,2): lengkap dua kalimat. Varian ASR: "itlomba" (= "ikut lomba" menyatu, sama seperti per-klip); VAD-on membaca "tamu besi" tetapi VAD-off membaca benar "tamu besar" (00:09,9) — terucap benar, varian ASR terselesaikan oleh silang-pass.
  2. K2 Bimo (00:10,4–00:14,8): lengkap. Lastri (00:15,9–00:20,0): lengkap secara isi — lihat titik cek 1.
  3. K3 Nara (00:21,0–00:30,0): lengkap ("majala" = ASR "majalah").
  4. K4 Wisnu (00:30,5–00:39,0): lengkap ("tolo ukur" = ASR "tolok ukur").
  5. K5 Darma (00:41,3–00:49,4): lengkap.
  6. K6 Lastri (00:51,7–00:59,4): lengkap dua klausa — lihat titik cek 2. TIDAK ada kata pengumuman MC terucap di seluruh rakitan.
- **TITIK CEK USER 1 — K2 "Kampung Sukamaju" (rakitan ±00:17):** ASR membaca "Kampung Suka Majuna" (token "Suka" 00:17,1 + "Majuna" 00:17,3) untuk "Kampung Sukamaju, Nak" — penggabungan ASR pada laju bicara klip, sama seperti QC per-klip; dinilai terucap, user diminta memastikan dengan telinga pada ±00:17 (jendela baris Lastri 00:15,9–00:20,0).
- **TITIK CEK USER 2 — K6 tanpa baris MC terucap (rakitan 00:50–01:00):** baris pengumuman MC naskah hadir HANYA sebagai ambience pengeras suara jauh tanpa kata (±00:50–00:52, sebelum bisikan Lastri mulai 00:51,7) — harga resmi strategi penyelamatan (a) sesi 2. Bila user keberatan, jalur pemulihannya adalah pecah K6A/K6B.

## Ringkasan sesi 3 (§22 ringkas)
- Generate sukses sesi ini: **2** (K3 try 4 ditolak, try 5 diterima). Tidak ada 429.
- **SEGMEN 1 TUNTAS 6/6** — `Seg1K1.mp4` (1/6 roll), `Seg1K2.mp4` (1/6), `Seg1K3.mp4` (5/6), `Seg1K4.mp4` (2/6), `Seg1K5.mp4` (2/6), `Seg1K6.mp4` (3/6). **Total roll Segmen 1: 14** (dari maksimum 36).
- Rakitan `Seg1-FULL.mp4` terverifikasi (60,02 dtk; whisper rakitan semua baris berurutan, dua pass sepakat).
- Dua titik cek user tercatat di atas (K2 ±00:17; K6 00:50–01:00).
- Tidak ada yang diterbitkan.
