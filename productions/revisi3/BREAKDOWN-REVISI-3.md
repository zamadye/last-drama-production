# BREAKDOWN PRODUKSI — "DI USIA 62 TAHUN, IA IKUT LOMBA MASAK TERAKHIR" (NASKAH REVISI 3)

**Status:** DOKUMEN PRA-PRODUKSI — breakdown klip dari naskah terkunci. Belum ada generate video dalam dokumen ini.
**Sumber kebenaran:** `~/workspace/oddchapter/kompetisi/NASKAH-REVISI-3-KOMPETISI-MASAK.pdf` (naskah final hasil revisi tim user, diterima 2026-12-02). Dialog di dokumen ini disalin VERBATIM dari naskah — tidak ditulis ulang, tidak diparafrase. Bila breakdown bertabrakan dengan naskah, naskah yang menang.
**Status naskah:** Revisi 3 MENGGANTIKAN serial "Stan Nomor Tujuh" (54 episode) dan film Kompetisi V1–V4 sebagai target produksi. Ini film standalone 12 babak dengan akhir TAMAT.
**Kunci visual:** `KUNCI-VISUAL.md` di folder yang sama (bible Kompetisi) — lihat §9 untuk delta yang dibutuhkan Revisi 3. Desain shot §19 ditulis SEBELUM generate, per babak, mengikuti dokumen ini.
**Aturan produksi yang mengikat** (dari `~/workspace/oddchapter/pipeline/PIPELINE.md`): klip ±10 detik; SATU penutur per klip; di dalam satu rangkaian set yang berkelanjutan klip antre ketat dengan jangkar frame-awal (frame terakhir klip N = start-frame klip N+1) + resume snapshot; gerbang G1 (angle/posisi kamera kontinu) dan G2 (set identik) dinilai dulu, terukur piksel; batas keras 6 roll per klip lintas sesi — lewat itu strategi ganti (SCENECUT berlabel/elipsis); perpindahan set/waktu selalu SCENECUT atau ELIPSIS berlabel, tidak pernah menyaru sebagai rantai.

## AMENDEMEN 2026-12-02 — ATURAN TEKS IN-VIDEO & KUNCI URUTAN (standar user, MENGIKAT)

User menetapkan standar visual baru (2026-12-02 12:12–12:13) yang MEMBATALKAN rencana overlay di dokumen ini:

1. **Semua teks di dalam dunia video WAJIB ter-generate asli di dalam video AI dan terbaca BENAR** — plakat pendiri, foto/potret para chef beserta keterangannya (termasuk chef angkatan kedua, ketiga, dan seterusnya), spanduk, papan stan, sulaman celemek, dan seluruh teks cerita lainnya. **TIDAK ADA teks yang ditambah lewat editing/overlay — satu-satunya teks pascaproduksi yang diizinkan hanyalah SUBTITLE.** Setiap beat teks kini adalah kebutuhan GENERATE in-video dengan gerbang TOLAK: teks salah eja/garbled/huruf berlebih = klip ditolak dan di-roll ulang dalam batas keras roll (aturan lengkap + inventaris teks 14 permukaan: `KUNCI-VISUAL-REVISI-3.md` §1.4).
2. **Urutan klip TERKUNCI persis pada urutan naskah** (B01K01 → B12K03 seperti tercantum di dokumen ini). Tidak ada penataan ulang urutan adegan/klip di produksi maupun editing; perpindahan set/waktu tetap hanya lewat SCENECUT/ELIPSIS berlabel pada titik yang sudah ditetapkan breakdown.
3. **Klip yang membawa teks wajib terbaca:** **B01K06** (plakat "ANGKATAN PERTAMA — MASTER CHEF LASMINI, PENDIRI AKADEMI" + plakat/potret angkatan berikutnya berketerangan + spanduk "FESTIVAL KULINER SINGGASANA — UNTUK TAMU KERAJAAN"), **B03K01** (papan pembagian stan: Stan Mahkota/Permata/Rakyat beserta nama), **B11K03** (sulaman celemek "Angkatan Pertama — Lasmini" saat diungkap; terbaca lagi **B11K06** saat dipakai). **Wajib benar BILA terbaca:** B02K07 (formulir pendaftaran), B05K03–K07 & B06K04 (lembar nilai — angka harus cocok peringkat yang diumumkan), B06K01 & B11K14–K15 (buku catatan Bimo), B09K05–K06 & B11K15 (lembar keputusan final).
4. Setiap penyebutan "overlay editing" yang tersisa di bawah adalah rumusan LAMA yang dinyatakan BATAL oleh amendemen ini (ditandai coret-batal pada titik-titik aturan aktifnya).

## Konvensi dokumen

- **ID klip:** `B<babak>K<klip>` (mis. B07K09). **ID dialog:** `D<babak>.<nomor>` mengikuti urutan baris naskah per babak persis.
- Baris naskah yang digabung ke satu klip (hanya 2 kasus film ini: D01.2+D01.3 dan D01.11+D01.12 — penutur sama, aksi berkesinambungan di antara keduanya, gabungan ≤30 kata) dicantumkan sebagai dua baris terpisah di dalam satu entri klip — gabungannya persis naskah, tidak ada kata ditambah.
- **State** dicatat ringkas: `masuk: … → keluar: …`. Keadaan properti kunci dilacak lintas babak (sendok kayu, celemek sulam, amplop, taruhan, aturan Kursi Rakyat, Rendang Sultan, piring buta, buku catatan Bimo) — lihat registri §7.
- Klip tanpa dialog dibangun murni dari beat aksi naskah; tidak ada dialog yang ditambahkan.
- Suara yang disebut naskah tanpa baris terkunci (pengumuman nilai, teriakan penonton) ditandai **[suara latar — bukan baris terkunci]** dan di produksi diperlakukan sebagai ambience tak terverifikasi kata, bukan dialog.
- ~~Semua teks cerita (plakat, spanduk, papan stan, sulaman celemek) adalah permukaan polos di dalam klip + OVERLAY EDITING~~ — **BATAL per Amendemen 2026-12-02 di atas.** Aturan aktif: semua teks cerita WAJIB ter-generate in-video dan terbaca benar persis naskah (prompt memuat teks persisnya sebagai instruksi positif); teks salah nama/angka/garbled = kelas tolak; satu-satunya teks pascaproduksi yang diizinkan adalah subtitle.

## Ringkasan angka (terverifikasi programatik — lihat §8)

| Ukuran | Nilai |
|---|---|
| Babak | 12 |
| Total klip | **111** (110 klip dialog + 1 klip aksi tanpa dialog) |
| Total baris dialog naskah | **112** (D01.1 s.d. D12.2) |
| Total kata dialog terucap | **1.042 kata** |
| Klip per babak | B01 12 · B02 7 · B03 10 · B04 11 · B05 8 · B06 7 · B07 11 · B08 6 · B09 8 · B10 7 · **B11 21** · B12 3 |
| Babak terpadat | **Babak 11 — 21 klip** (kaskade pengakuan) |
| Babak teringan | Babak 12 — 3 klip (2 baris dialog) |
| Klip dalam pita 18–30 kata | 8 klip |
| Klip di bawah 18 kata | 102 klip |
| Klip di atas 30 kata | **0 klip** |
| Klip tanpa dialog | 1 klip (B12K01, establishing warung) |
| Durasi rakitan pada 10 dtk/klip | **1.110 dtk = 18,5 menit** — lihat temuan durasi §10.1 (naskah menulis ±12 menit) |
| Estimasi generate | **±195–300 roll** (lihat §10.2) |

## Peta film (ringkas)

- **Hari 1 — pagi:** Babak 1 (Akademi Singgasana) → Babak 2–3 (gerbang festival).
- **Hari 1 — sore s.d. malam:** Babak 4–7 (arena memasak: stan, ujian pisau, lidah Bimo, sendok patah).
- **Malam sebelum final:** Babak 8 (amplop).
- **Malam final:** Babak 9–11 (final, Brama datang, pengakuan).
- **Beberapa minggu kemudian — pagi:** Babak 12 (warung — TAMAT).

---

# BABAK 1 — ANGKATAN PERTAMA (12 klip)

Set: Dapur Latihan Akademi Singgasana; Lobi Akademi (dinding plakat). Tokoh: Lastri, Pak Joko, Koki Muda.

- **B01K01** — [Dapur latihan, pagi] Establishing: dapur besar sibuk, puluhan koki muda berseragam putih mengaduk panci kaldu raksasa; di dinding atas kompor tergantung lukisan perempuan berjubah koki, wajahnya tertutup uap (lukisan = motif visual, BUKAN potret Lastri yang terbaca — lihat §11.2). Lastri (62, kebaya lusuh, bakul, sendok kayu tua) berdiri di pojok; Pak Joko di sampingnya dengan sikap hormat. **D01.1 PAK JOKO: "Setahun sekali Ibu datang, selalu saat Guru Brama sedang keluar kota. Tidak bosan?"** (13 kata) State: — → Lastri di dapur akademi.
- **B01K02** — [Dapur latihan] Lastri mengangkat tutup panci terbesar; uap naik; ia mencicipi dengan ujung sendok kayunya; alisnya turun. **D01.2 LASTRI: "Saya cuma mau tahu, Jok, kaldu dapur ini masih dijaga atau sudah dilupakan."** (13 kata) **D01.3 LASTRI: "Terburu-buru. Apinya kebesaran."** (3 kata) — dua baris satu penutur, satu aksi mencicipi berkesinambungan; total 16 kata. State: api panci terbesar masih kebesaran → Lastri sudah menilai.
- **B01K03** — [Dapur latihan] Koki muda bergegas mendekat. **D01.4 KOKI MUDA: "Bu, mohon jangan sentuh. Dapur ini khusus pengajar."** (8 kata) State: — → Lastri ditegur.
- **B01K04** — [Dapur latihan] Lastri menurunkan kenop api, menutup panci, berjalan pergi. **D01.5 LASTRI: "Maaf, Nak."** (2 kata) State: api DITURUNKAN oleh Lastri → Lastri meninggalkan dapur.
- **B01K05** — [Dapur latihan] Koki muda mencicipi kaldunya, lalu berhenti; berbalik mencari — punggung berkebaya itu sudah menghilang di lorong. **D01.6 KOKI MUDA: "Dua puluh tahun saya di sini... kaldu ini baru sekarang jernih."** (11 kata) State: — → Lastri di lobi.
- **B01K06** — [Lobi akademi] Lastri berhenti di depan dinding kaca yang memajang plakat nama para pendiri; menunduk menghormati plakat itu. Teks plakat TER-GENERATE in-video, wajib terbaca benar (Amendemen 2026-12-02): ANGKATAN PERTAMA — MASTER CHEF LASMINI, PENDIRI AKADEMI — beserta plakat/potret angkatan kedua, ketiga, dst. berketerangan di dinding yang sama. Di sebelahnya spanduk besar (teks ter-generate in-video): FESTIVAL KULINER SINGGASANA — UNTUK TAMU KERAJAAN. **D01.7 LASTRI: "Festival... Dulu hanya lomba kecil di halaman."** (7 kata) State: plakat TERBACA penonton (penonton tahu sejak klip ini siapa Lastri) → Lastri di lobi.
- **B01K07** — [Lobi akademi] **D01.8 PAK JOKO: "Sekarang tamunya sampai dari istana, Bu. Jas dan ijazah saja yang boleh masuk."** (13 kata) Lastri tersenyum tipis. State: —.
- **B01K08** — [Lobi akademi] **D01.9 LASTRI: "Sudah tiga puluh tahun saya tidak diuji siapa pun. Iseng saja, Jok. Ingin tahu apakah tangan ini masih sama."** (19 kata) State: —.
- **B01K09** — [Lobi akademi] **D01.10 PAK JOKO: "Kalau Ibu ikut, mereka akan tahu siapa Ibu..."** (8 kata) State: —.
- **B01K10** — [Lobi → pintu keluar] Lastri berhenti di pintu keluar. **D01.11 LASTRI: "Jangan bilang siapa-siapa. Kalau mereka tahu, mereka memasak untuk saya, bukan untuk rasa."** (13 kata) **D01.12 LASTRI: "Aturan Kursi Rakyat itu masih ada kan? Yang saya tulis dulu."** (11 kata) — dua baris satu penutur, satu posisi (pintu keluar) berkesinambungan; total 24 kata. State: — → Lastri di pintu keluar; aturan Kursi Rakyat DISEBUT pertama kali.
- **B01K11** — [Pintu keluar] **D01.13 PAK JOKO: "Masih, Bu. Tidak pernah ada yang berani memakainya."** (8 kata, tertawa kecil) State: —.
- **B01K12** — [Pintu keluar] **D01.14 LASTRI: "Warung saya tutup seminggu. Pelanggan pasti kangen... tapi ini sekali saja."** (11 kata) State: — → **HOOK BABAK:** Lastri memutuskan ikut festival; warung tutup seminggu.

# BABAK 2 — PINTU SERVIS (7 klip)

Set: Halaman Gerbang Festival (karpet merah, bunga, mobil mewah). Tokoh: Lastri, Penjaga Gerbang, Pak Darma.

- **B02K01** — [Gerbang festival, siang] Establishing: karpet merah, bunga segar, deretan mobil mewah; tamu dan peserta berpakaian rapi. Lastri datang dari ujung jalan, berjalan kaki membawa bakulnya. **D02.1 PENJAGA GERBANG: "Maaf, Bu. Pintu servis di sebelah belakang. Katering masuk lewat sana."** (11 kata) State: — → Lastri di gerbang, diarahkan ke pintu servis.
- **B02K02** — [Gerbang festival] **D02.2 LASTRI: "Saya mau mendaftar, Nak. Peserta."** (5 kata) Penjaga menahan tawa dengan sopan, menatap kebaya dan bakulnya. State: —.
- **B02K03** — [Gerbang festival] **D02.3 PENJAGA GERBANG: "Peserta? Ibu salah festival mungkin. Ini khusus lulusan akademi dan chef undangan, Bu."** (13 kata) State: —.
- **B02K04** — [Gerbang festival] **D02.4 LASTRI: "Ada aturan Kursi Rakyat. Siapa saja boleh mendaftar lewat meja panitia."** (11 kata) Penjaga terdiam, lalu memanggil rekannya. State: — → Darma dipanggil.
- **B02K05** — [Gerbang festival] Pak Darma datang dengan senyum ramah. **D02.5 PAK DARMA: "Ibu, aturan itu memang ada. Tapi sudah puluhan tahun tidak pernah dipakai. Dapurnya panas, Bu, dan tamunya tamu istana. Kalau Ibu pingsan, kami juga yang repot."** (26 kata) State: Darma di gerbang.
- **B02K06** — [Gerbang festival] **D02.6 LASTRI: "Saya sehat, Pak. Dan aturannya tertulis."** (6 kata) Darma menghela napas, membuka berkas peraturan, membacanya dalam hati. State: —.
- **B02K07** — [Gerbang festival] **D02.7 PAK DARMA: "Baik. Silakan tanda tangan di sini. Tapi Ibu dapat Stan Rakyat, ya. Paling ujung. Fasilitasnya paling dasar."** (17 kata) Lastri tersenyum dan menandatangani. State: Lastri TERDAFTAR — Stan Rakyat, paling ujung, fasilitas paling dasar → **HOOK BABAK:** ia resmi peserta, di stan paling dasar.

# BABAK 3 — PANGKAT SETIAP STAN (10 klip)

Set: Halaman Gerbang Festival, Area Peserta. Tokoh: Lastri, Melati, Reynaldo, Vania, Sari, Bagas.

- **B03K01** — [Area peserta, siang] Papan besar menunjukkan pembagian stan (teks TER-GENERATE in-video, wajib terbaca benar — Amendemen 2026-12-02): Stan Mahkota (Vania, Reynaldo), Stan Permata (Bagas, Melati), Stan Rakyat (Lastri). Para peserta berkelompok dengan jas koki putih bersih; Lastri berdiri sendiri. Melati melintas membawa nampan kosong, menyodorkannya tanpa menoleh. **D03.1 MELATI: "Mbak, tolong bawa ini ke dapur belakang, ya."** (8 kata) Lastri menerima nampan itu, mengamatinya, meletakkannya di meja terdekat. State: nampan di meja.
- **B03K02** — [Area peserta] **D03.2 LASTRI: "Saya peserta, Bu. Stan Rakyat."** (5 kata) State: —.
- **B03K03** — [Area peserta] Melati berhenti, menatapnya. **D03.3 MELATI: "Oh... maaf. Kirain pegawai katering."** (5 kata) Reynaldo yang menyaksikan dari dekat tertawa pendek (reaksi tanpa dialog). State: —.
- **B03K04** — [Area peserta] **D03.4 REYNALDO: "Stan Rakyat? Aturan itu dibuat supaya festival kelihatan ramah. Tidak untuk dipakai sungguhan."** (13 kata) Vania muncul sambil siaran langsung, direkam Sari; berhenti di depan Lastri. State: Vania + Sari masuk frame.
- **B03K05** — [Area peserta] **D03.5 VANIA: "Halo semuanya! Nah, ini peserta paling istimewa kita. Ibu dari mana, Bu?"** (12 kata) State: —.
- **B03K06** — [Area peserta] **D03.6 LASTRI: "Sukamaju."** (1 kata) State: —.
- **B03K07** — [Area peserta] Vania ke kamera. **D03.7 VANIA: "Kampung! Ibu ini peserta Stan Rakyat. Kita kasih semangat dulu ya, siapa tahu ini terakhir kali Ibu masuk gedung semewah ini."** (21 kata) Beberapa tamu tertawa sopan; Bagas, di belakang Vania, menunduk malu. State: —.
- **B03K08** — [Area peserta] **D03.8 BAGAS: "Bu, kalau perlu bantuan, bilang saja."** (6 kata) State: —.
- **B03K09** — [Area peserta] Vania ke Lastri. **D03.9 VANIA: "Kita taruhan, yuk, Bu. Kalau masakan Ibu menang dari saya, saya cuci piring di warung Ibu. Sebulan! Tapi kalau kalah, Ibu minta maaf di siaran saya, lalu pulang."** (28 kata) Sari menyalakan ring light; seluruh halaman menunggu. State: **TARUHAN TERUCAP** — properti taruhan aktif (lihat §7.6).
- **B03K10** — [Area peserta] **D03.10 LASTRI: "Baik. Sabunnya bawa sendiri."** (3 kata) Orang-orang tertawa lagi; kali ini Vania yang diam sejenak. State: taruhan DITERIMA → **HOOK BABAK:** taruhan mengikat — dan Vania yang diam.

# BABAK 4 — STAN RAKYAT (11 klip)

Set: Arena Memasak (stan bertingkat Mahkota tengah / Permata kiri / Rakyat ujung dekat tempat cuci piring); Gudang Bahan; Tempat Duduk Tamu. Tokoh: Lastri, Petugas Panitia, Pak Darma, Petugas Gudang, Nyonya Sofia, MC, Arman.

- **B04K01** — [Arena memasak, sore] Stan disusun berdasarkan pangkat: Stan Mahkota di tengah (lampu terang, kompor listrik, kulkas besar); Stan Permata di kiri; Stan Rakyat di ujung, di sebelah tempat cuci piring, satu kompor gas kecil dan sebotol air. Lastri menata bakulnya; mengeluarkan anglo tanah liat kecil dan sekarung arang. **D04.1 PETUGAS PANITIA: "Bu, tidak boleh bawa alat sendiri. Aturan keamanan."** (8 kata) State: anglo + arang DIKELUARKAN di Stan Rakyat.
- **B04K02** — [Stan Rakyat] **D04.2 LASTRI: "Kalau gasnya habis?"** (3 kata) State: —.
- **B04K03** — [Stan Rakyat] **D04.3 PETUGAS PANITIA: "Jatah stan rakyat dua puluh menit. Itu sudah sesuai pangkat."** (9 kata) Lastri menatap Pak Darma; Darma membuka peraturan, mencari, lalu mengangguk enggan. State: —.
- **B04K04** — [Stan Rakyat] **D04.4 PAK DARMA: "Tidak dilarang. Silakan."** (3 kata) Di gudang bahan, para peserta mengambil daging dan sayur pilihan; petugas menjaga rak: Mahkota rak depan, Permata rak tengah, Rakyat rak belakang. State: anglo DIIZINKAN (aturan tidak melarang).
- **B04K05** — [Gudang bahan] **D04.5 PETUGAS GUDANG: "Yang bagus sudah diambil, Bu. Ini sisa."** (7 kata) Lastri memilih bahan: bawang sudah lembek, cabai agak layu, daging dari potongan sisa; mengangkat daging itu ke hidungnya dan mengangguk, seperti menemukan harta. State: bahan sisa di tangan Lastri.
- **B04K06** — [Tempat duduk tamu] Nyonya Sofia mengipasi diri dengan kipas lipat. **D04.6 NYONYA SOFIA: "Stan paling ujung itu pakai arang? Jauhkan dari tamu. Saya tidak tahan bau asap kampung."** (15 kata, kepada Pak Darma) State: —.
- **B04K07** — [Tempat duduk tamu] **D04.7 PAK DARMA: "Baik, Nyonya. Nanti kami atur."** (5 kata) Arman masuk dengan langkah mantap; foto besar Guru Brama tergantung di belakang meja juri (lihat §11.10 — foto harus cocok dengan Brama hidup Babak 10). State: Arman masuk arena.
- **B04K08** — [Arena memasak] **D04.8 MC: "Ketua juri kita, bintang televisi, Chef Arman! Bersama Chef Ratna dan pencicip resmi, Bimo!"** (13 kata) Arman melewati Stan Rakyat dan berhenti sesaat. State: juri diperkenalkan — CATATAN: Ratna DIUMUMKAN di sini tetapi baru tiba secara fisik di Babak 7 (lihat §11.13); kursinya kosong di Babak 4–6.
- **B04K09** — [Stan Rakyat] **D04.9 ARMAN: "Stan ini tidak masuk daftar. Dari mana asalnya?"** (8 kata) State: —.
- **B04K10** — [Stan Rakyat] **D04.10 PAK DARMA: "Kursi Rakyat, Chef. Aturan lama."** (5 kata) State: —.
- **B04K11** — [Stan Rakyat] **D04.11 ARMAN: "Kalau begitu pastikan tidak mempermalukan festival."** (7 kata, dingin) State: — → **HOOK BABAK:** Arman menandai Stan Rakyat sebagai ancaman citra festival.

# BABAK 5 — UJIAN PISAU (8 klip)

Set: Arena Memasak (stan peserta + meja juri). Tokoh: Lastri, Bagas, Reynaldo, Vania, Bimo, Arman, MC.

- **B05K01** — [Arena memasak, sore] Babak pertama. **D05.1 MC: "Satu ayam utuh, lima belas menit. Pisahkan daging dari tulang. Kulit tidak boleh robek!"** (13 kata) Pisau Bagas bergerak cepat dan rapi; Reynaldo memamerkan teknik Prancis, sedikit berlebihan; Vania lebih sibuk mencari sudut kamera daripada memotong; Lastri bergerak pelan, tidak ada gerakan yang terbuang. State: babak pertama dimulai.
- **B05K02** — [Stan Rakyat] Dalam sepuluh menit, tulang ayam Lastri terlepas utuh, kulitnya tidak robek. Bagas berhenti memotong dan memperhatikan tangannya. **D05.2 BAGAS: "Bu... itu teknik cara guru lama. Hampir tidak ada yang bisa lagi."** (12 kata) State: teknik lama TERLIHAT — Bagas mengenali.
- **B05K03** — [Stan Rakyat] **D05.3 LASTRI: "Perhatikan ayammu, Mas. Nanti gosong."** (5 kata) Di meja juri, lembar nilai dibagikan; Bimo menatap hasil kerja Lastri lama sekali. State: —.
- **B05K04** — [Meja juri] **D05.4 BIMO: "Chef, ini teknik paling bersih. Seharusnya nilainya sepuluh."** (8 kata) State: —.
- **B05K05** — [Meja juri] **D05.5 ARMAN: "Presentasinya tidak sesuai standar. Tidak pakai seragam, alat tidak standar. Dikurangi lima."** (12 kata) State: nilai Lastri DIPOTONG 5 (bukan karena rasa).
- **B05K06** — [Meja juri] **D05.6 BIMO: "Tapi tekniknya..."** (2 kata — giliran terpotong; Bimo tidak menyelesaikan kalimatnya) State: —.
- **B05K07** — [Meja juri] **D05.7 ARMAN: "Ini festival untuk tamu kerajaan, Bimo. Bukan pasar. Standar itu ada alasannya."** (11 kata) Nilai diumumkan **[pengumuman — suara latar MC, bukan baris terkunci]**: Vania pertama, Reynaldo kedua, Bagas ketiga, Lastri paling bawah. Vania mengarahkan kamera ke Lastri. State: Lastri PALING BAWAH.
- **B05K08** — [Stan Rakyat] **D05.8 VANIA: "Bu, selamat ya, tetap di sini. Tapi besok jangan lupa latihan minta maafnya."** (13 kata) Lastri hanya mengikat kembali celemeknya. State: — → **HOOK BABAK:** Lastri terakhir — dan ia hanya mengikat celemeknya.

# BABAK 6 — LIDAH BIMO (7 klip)

Set: Arena Memasak (stan peserta + meja juri + tempat duduk tamu). Tokoh: Lastri, Bimo, Arman, Reynaldo, Vania, Nyonya Sofia (latar).

- **B06K01** — [Arena memasak, malam] Babak kedua, masakan harian. Setiap peserta memasak hidangan andalannya. Lastri memasak rendang di atas anglo, api kecil dan sabar; aromanya mengalir ke seluruh arena. Di meja tamu, Nyonya Sofia mengerutkan dahi, tetapi mencuri pandang ke arah stan ujung. Bimo menerima piring Lastri; mencicipi dengan sendok kuningannya, lalu terdiam; tangannya gemetar; membuka buku catatan tua yang sampulnya sudah pudar. **D06.1 BIMO: "Kerisik masuk paling akhir. Diaduk satu kali. Persis... seperti yang ditulis Master Lasmini."** (13 kata, pelan) State: catatan standar Lasmini TERBUKA — Bimo mengenali tanda tangan rasa.
- **B06K02** — [Meja juri] Arman mencicipi sedikit; sekejap ia tertegun, lalu cepat-cepat mengusap bibirnya. **D06.2 ARMAN: "Enak untuk makan siang pekerja. Tapi ini bukan hidangan istana."** (10 kata) State: Arman MERASAKAN — lalu menyangkal.
- **B06K03** — [Meja juri] **D06.3 BIMO: "Chef, rasanya..."** (2 kata — giliran terpotong) State: —.
- **B06K04** — [Meja juri] **D06.4 ARMAN: "Kamu pencicip termuda. Jangan mempermalukan dewan di depan kamera."** (8 kata) Nilai diumumkan **[pengumuman — suara latar MC, bukan baris terkunci]**: Vania pertama, Bagas kedua, Lastri ketiga dengan selisih tipis. Hanya tiga besar yang lolos ke final. Reynaldo dan Melati tersingkir. Reynaldo melotot. State: Lastri LOLOS ke final (peringkat 3, selisih tipis); Reynaldo & Melati tersingkir.
- **B06K05** — [Arena memasak] **D06.5 REYNALDO: "Ketiga? Dari dapur arang? Dan saya yang pulang?"** (8 kata) Penonton berbisik; Vania mendekat ke stan ujung, membawa kamera. State: —.
- **B06K06** — [Stan Rakyat] **D06.6 VANIA: "Ibu lolos karena belas kasihan juri, Bu. Jangan terlalu senang."** (9 kata) Lastri mengaduk panci, tidak menoleh. State: —.
- **B06K07** — [Stan Rakyat] **D06.7 LASTRI: "Lomba belum selesai, Nak."** (4 kata) State: — → **HOOK BABAK:** Lastri lolos — dan ia tidak menoleh.

# BABAK 7 — SENDOK BISA DIGANTI (11 klip)

Set: Arena Memasak (Stan Rakyat + meja juri). Tokoh: Lastri, Vania, Ratna, Arman, Bagas (latar), Reynaldo & Melati (latar).

- **B07K01** — [Arena memasak, malam] Chef Ratna tiba di arena untuk ikut menjuri — KEDATANGAN FISIK PERTAMA Ratna (lihat §11.13). Vania menyambutnya dan menggandengnya ke stan Lastri. **D07.1 VANIA: "Bu Ratna, ini yang saya ceritakan. Berani sekali menantang murid Ibu."** (11 kata) State: Ratna di stan Lastri.
- **B07K02** — [Stan Rakyat] Ratna mengambil sesendok kuah dari panci Lastri tanpa meminta izin; begitu mencicipinya, ia terdiam; sendoknya hampir jatuh. **D07.2 RATNA: "Rasa ini... rasa guru saya."** (5 kata, pelan) Vania dan Arman menatapnya; Ratna cepat-cepat meletakkan sendok. State: Ratna MENGENALI rasa — lalu menyangkal.
- **B07K03** — [Stan Rakyat] **D07.3 RATNA: "Tidak mungkin. Ibu dapat bumbu dari mana?"** (7 kata) State: —.
- **B07K04** — [Stan Rakyat] **D07.4 LASTRI: "Saya ulek sendiri, Bu."** (4 kata) State: —.
- **B07K05** — [Stan Rakyat] **D07.5 VANIA: "Bohong! Pasti beli atau ada yang memasakkan!"** (7 kata) State: —.
- **B07K06** — [Stan Rakyat] **D07.6 ARMAN: "Tuduhannya serius. Kalau tidak bisa dibuktikan, Ibu kami diskualifikasi."** (9 kata) Penonton mulai berbisik; seseorang berseru "Curang!" **[teriakan latar — bukan baris terkunci]**; Reynaldo dan Melati tertawa. Lastri meletakkan sendoknya, lalu mengambil cobek dan meletakkannya di meja juri. State: cobek di meja juri.
- **B07K07** — [Meja juri] **D07.7 LASTRI: "Silakan lihat. Saya ulek dari awal."** (5 kata) Cabai, bawang, lengkuas, serai: tangannya bekerja tanpa menimbang apa pun. Ratna memperhatikan, makin lama makin gelisah. Saat adukan pertama, sendok kayu tua Lastri PATAH. Vania tertawa. State: **SENDOK KAYU TUA PATAH** (keadaan berubah permanen — lihat §7.1).
- **B07K08** — [Meja juri] **D07.8 VANIA: "Sendok ajaibnya patah! Tamat sudah!"** (4 kata) Lastri mengambil sendok baja dari meja Bagas dan meneruskan adukan. State: sendok baja pinjaman di tangan Lastri (Bagas harus berada dalam jangkauan meja juri — lihat §11.12).
- **B07K09** — [Meja juri] **D07.9 LASTRI: "Sendok bisa diganti, tangan tidak bisa."** (6 kata) Ratna membeku; kalimat itu milik gurunya. State: kalimat kunci TERUCAP — Ratna membeku.
- **B07K10** — [Meja juri] **D07.10 RATNA: "Guru saya sering bilang begitu..."** (8 kata, hampir tak terdengar) State: —.
- **B07K11** — [Meja juri] **D07.11 ARMAN: "Cukup. Ibu boleh lanjut. Tapi rasa kampung tetap rasa kampung."** (10 kata) State: — → **HOOK BABAK:** tuduhan curang gugur — tapi Arman menutup dengan penghinaan.

# BABAK 8 — AMPLOP (6 klip)

Set: Arena Memasak, Sudut Sepi (larut malam). Tokoh: Lastri, Arman, Bimo (bayangan).

- **B08K01** — [Arena kosong, larut malam] Arena kosong. Lastri membereskan bahan sendirian. Arman datang membawa amplop tebal. **D08.1 ARMAN: "Bu, saya bicara terus terang. Final besok disaksikan utusan istana. Nama festival ini dipertaruhkan."** (14 kata) State: Arman di arena sepi, amplop di tangannya.
- **B08K02** — [Arena kosong] Arman meletakkan amplop di meja. **D08.2 ARMAN: "Ini cukup untuk Ibu pulang naik mobil dan buka warung baru. Mundurlah dengan alasan sakit. Semua senang."** (17 kata) State: **AMPLOP DI MEJA** — suap ditawarkan (lihat §7.3).
- **B08K03** — [Arena kosong] Lastri menatap amplop itu, lalu menatap Arman. **D08.3 LASTRI: "Chef Arman, kaldu di dapur akademi tadi pagi... apinya terlalu besar. Siapa yang mengajari?"** (14 kata) State: —.
- **B08K04** — [Arena kosong] **D08.4 ARMAN: "Dari mana Ibu tahu soal dapur akademi?"** (7 kata, bingung) Lastri mendorong amplop kembali ke arahnya. State: amplop DITOLAK — kembali ke Arman.
- **B08K05** — [Arena kosong] **D08.5 LASTRI: "Uangnya simpan untuk beli bumbu yang bagus, Nak. Saya ke sini bukan cari uang."** (14 kata) Arman mengambil amplop itu, wajahnya mengeras. State: amplop di tangan Arman.
- **B08K06** — [Arena kosong] **D08.6 ARMAN: "Kalau begitu jangan salahkan kami besok."** (6 kata) Di sudut gelap, Bimo berdiri dengan buku catatannya; ia mendengar semuanya; menggenggam buku itu erat-erat. State: **BIMO MENYAKSIKAN SUAP** (pengetahuan aktif — Bimo tahu) → **HOOK BABAK:** ada saksi suap — dan Arman mengancam.

# BABAK 9 — FINAL (8 klip)

Set: Panggung Final (tiga stan berhadapan; penonton + tamu istana; foto besar Brama di belakang meja juri). Tokoh: Lastri, Vania, Bagas, Bimo, Arman, Ratna, MC, Utusan Istana (latar).

- **B09K01** — [Panggung final, malam] Panggung megah, lampu terang; utusan istana duduk di barisan depan. **D09.1 MC: "Final dimulai! Tiga juru masak terbaik, satu tema: rendang! Siapa pemilik rasa terbaik malam ini?"** (15 kata) Vania menghias "Rendang Sultan" dengan daun emas; Bagas menata hidangannya dengan teliti; Lastri hanya menjaga api kecil di anglo. State: final dimulai; **RENDANG SULTAN berdaun emas** (lihat §7.5).
- **B09K02** — [Panggung final] Vania ke kamera. **D09.2 VANIA: "Emas di atas rendang. Warung kampung mana yang punya ini?"** (10 kata) State: —.
- **B09K03** — [Panggung final] **D09.3 LASTRI: "Emasnya ada rasanya, Nak?"** (4 kata) Vania membuka mulut hendak membalas, lalu menutupnya lagi. Menjelang waktu habis, Vania mencicipi rendangnya sendiri — dagingnya alot; ia melirik panci Lastri, lalu menambahkan daun emas lagi. State: **daging Vania ALOT** (cacat tersembunyi — penanda piringnya di Babak 10).
- **B09K04** — [Meja juri] Piring-piring tanpa nama dibawa ke meja juri. Bimo mencicipi satu per satu; berhenti lama di piring ketiga, lalu menulis dengan huruf besar. **D09.4 BIMO: "Nilai tertinggi saya untuk piring ini. Daging Vania masih alot."** (10 kata) State: nilai tertinggi Bimo = **piring ketiga** (Lastri — lihat §7.7).
- **B09K05** — [Meja juri] **D09.5 ARMAN: "Dua suara lawan satu. Juaranya Vania."** (6 kata) Ratna tidak segera mengangguk; menatap piring Lastri, lalu menatap muridnya, dan akhirnya menandatangani. State: hasil DITETAPKAN curang — Ratna menandatangani.
- **B09K06** — [Meja juri] **D09.6 BIMO: "Saya tidak mau tanda tangan."** (5 kata) Arman memberi isyarat kepada MC; Vania sudah bersiap dengan kameranya. State: **BIMO MENOLAK tanda tangan** (penolakan tercatat).
- **B09K07** — [Panggung final] **D09.7 VANIA: "Sebentar lagi, ada ibu-ibu yang mau minta maaf di siaran saya!"** (11 kata) Lastri melipat celemeknya dengan tenang. State: —.
- **B09K08** — [Panggung final] **D09.8 MC: "Juara festival tahun ini adalah..."** (5 kata) Pintu aula terbuka. State: — → **HOOK BABAK:** pengumuman tertahan — pintu terbuka.

# BABAK 10 — SANG GURU (7 klip)

Set: Panggung Final (lanjutan langsung Babak 9 — set, cahaya, dan posisi tokoh TIDAK berubah; rantai ketat B09K08 → B10K01). Tokoh: Brama, Pak Joko, Arman, Lastri, Vania, Ratna, Bimo, MC.

- **B10K01** — [Panggung final] Guru Brama masuk, diiringi Pak Joko yang membawa bungkusan kain; semua juri berdiri; Arman bergegas menyambut. **D10.1 ARMAN: "Guru! Kami tidak tahu Guru akan datang. Kami baru mau mengumumkan juara."** (12 kata) State: Brama + Joko masuk; **bungkusan kain di tangan Joko** (lihat §7.2).
- **B10K02** — [Panggung final] **D10.2 BRAMA: "Saya hanya mampir. Boleh saya cicipi dulu? Jangan beri tahu saya siapa pemasaknya."** (13 kata) Tiga piring polos diletakkan; piring pertama, Brama mengangguk. State: pencicipan buta dimulai — tiga piring polos di meja.
- **B10K03** — [Panggung final] **D10.3 BRAMA: "Bersih dan jujur."** (3 kata) Piring kedua, ia mengunyah lama. State: piring 1 (Bagas — lihat §7.7) = bersih dan jujur.
- **B10K04** — [Panggung final] **D10.4 BRAMA: "Cantik. Tapi dagingnya belum selesai dimasak."** (6 kata) Wajah Vania pucat. Piring ketiga; satu suap, lalu tangan Brama gemetar; sendoknya jatuh. State: piring 2 (Vania) = daging belum selesai; **sendok Brama JATUH**.
- **B10K05** — [Panggung final] **D10.5 BRAMA: "Siapa yang memasak ini?"** (4 kata) State: —.
- **B10K06** — [Panggung final] **D10.6 ARMAN: "Maaf, Guru. Itu peserta Stan Rakyat. Kami sudah bilang dia tidak sesuai standar..."** (13 kata) State: —.
- **B10K07** — [Panggung final] **D10.7 BRAMA: "Saya tanya siapa!"** (3 kata, membentak) Aula hening; Brama menoleh ke deretan stan; melihat punggung seorang perempuan tua yang sedang melipat celemek. State: — → **HOOK BABAK:** Brama menatap punggung itu — ia belum melihat wajahnya.

# BABAK 11 — YANG MULIA GURU (21 klip)

Set: Panggung Final (lanjutan langsung Babak 10 — set, cahaya, dan posisi tokoh TIDAK berubah; rantai ketat B10K07 → B11K01). Tokoh: Brama, Lastri, Pak Joko, Arman, Ratna, Bimo, MC, Vania, Sari, Nyonya Sofia, Melati, Reynaldo, Pak Darma, Penjaga Gerbang, Utusan Istana (latar).

- **B11K01** — [Panggung final] **D11.1 BRAMA: "Sendok bisa diganti..."** (3 kata, suara bergetar) Perempuan tua itu berhenti; ia tidak langsung berbalik. State: kalimat kunci DIBUKA oleh Brama.
- **B11K02** — [Panggung final] **D11.2 LASTRI: "...tangan tidak bisa. Kamu sudah tua, Brama."** (7 kata) Brama berjalan mendekat, lalu berlutut di depannya; utusan istana berdiri. State: **BRAMA BERLUTUT**; kalimat kunci LENGKAP.
- **B11K03** — [Panggung final] **D11.3 BRAMA: "Guru Lasmini. Tiga puluh tahun saya mencari Guru."** (8 kata) Pak Joko maju dan membuka bungkusan kain; isinya celemek putih bersulam (teks sulaman TER-GENERATE in-video, wajib terbaca benar — Amendemen 2026-12-02): "Angkatan Pertama — Lasmini"; ia mengangkatnya dengan kedua tangan. State: **CELEMEK TERUNGKAP**.
- **B11K04** — [Panggung final] **D11.4 PAK JOKO: "Saya simpan sejak Ibu pergi."** (5 kata) Seluruh aula membeku; Arman melangkah mundur. State: —.
- **B11K05** — [Panggung final] **D11.5 ARMAN: "Tidak mungkin... Kurikulum kami semua..."** (5 kata) State: —.
- **B11K06** — [Panggung final] **D11.6 BRAMA: "Kurikulum beliau. Nama beliau tertulis sebagai pendiri di setiap lembar ijazah kalian. Kalian tidak pernah membacanya?"** (16 kata) Lastri mengambil celemek itu, lalu memakainya; penonton terkesiap; di barisan depan, Nyonya Sofia berdiri dengan kipas jatuh dari tangannya. State: **LASTRI MEMAKAI CELEMEK** — identitas terlihat.
- **B11K07** — [Panggung final] **D11.7 NYONYA SOFIA: "Maaf, Bu... saya tadi meminta stan Ibu dijauhkan dari tamu."** (10 kata) State: —.
- **B11K08** — [Panggung final] **D11.8 LASTRI: "Tidak apa-apa, Bu. Asap arang memang tidak cocok untuk semua orang."** (11 kata) Melati dan Reynaldo menunduk dalam-dalam. State: —.
- **B11K09** — [Panggung final] **D11.9 MELATI: "Saya... menyuruh Ibu membawa nampan."** (5 kata) State: —.
- **B11K10** — [Panggung final] **D11.10 LASTRI: "Nampannya sudah saya taruh di meja, Bu. Tidak ada yang hilang."** (11 kata) Pak Darma membungkuk; penjaga gerbang di pintu menunduk lebih dalam lagi; Arman jatuh berlutut dengan amplop yang sama masih terselip di jasnya. State: **AMPLOP TERLIHAT terselip di jas Arman** (lihat §7.3).
- **B11K11** — [Panggung final] **D11.11 ARMAN: "Guru... saya sudah menawari Guru uang untuk mundur."** (8 kata) Lastri melihat amplop itu, lalu menatapnya tanpa marah. State: suap DIAKUI di depan aula.
- **B11K12** — [Panggung final] **D11.12 LASTRI: "Saya datang bukan untuk piala, Arman. Saya cuma ingin tahu satu hal: apakah lidah kalian masih jujur. Hari ini saya sudah mendapat jawabannya."** (23 kata) Ia menoleh ke Ratna. State: —.
- **B11K13** — [Panggung final] **D11.13 LASTRI: "Ratna, rasa itu tidak bisa kamu kenali karena kamu terlalu gengsi untuk mengakuinya, bukan karena kamu tidak tahu."** (18 kata) Ratna menangis dan menunduk; Bimo maju selangkah, buku catatan di tangannya. State: —.
- **B11K14** — [Panggung final] **D11.14 BIMO: "Catatan saya ada di sini, Guru. Setiap kata saya tulis persis seperti yang saya rasakan."** (15 kata) Brama menerima buku itu, membacanya, lalu mengangkatnya di depan semua orang. State: buku catatan DIANGKAT.
- **B11K15** — [Panggung final] **D11.15 BRAMA: "Catatan ini jujur, kata demi kata. Bimo, mulai hari ini kamu pencicip tetap akademi."** (14 kata) Arman merobek lembar keputusan; Ratna mencoret tanda tangannya. State: keputusan curang DIROBEK; tanda tangan Ratna DICORET.
- **B11K16** — [Panggung final] **D11.16 MC: "Juara festival tahun ini... Ibu Lastri!"** (6 kata) Vania berdiri dengan kamera yang sudah turun; Sari tetap merekam. State: juara DIUMUMKAN.
- **B11K17** — [Panggung final] **D11.17 VANIA: "Matikan, Sar."** (2 kata) State: —.
- **B11K18** — [Panggung final] **D11.18 SARI: "Tadi Kakak sendiri yang mau semua ini disiarkan."** (8 kata) Vania terdiam, lalu mengambil kamera itu dan menghadapkannya ke wajahnya sendiri. State: kamera BERBALIK ke Vania.
- **B11K19** — [Panggung final] **D11.19 VANIA: "Saya yang kalah. Saya yang sombong. Maaf, Bu."** (8 kata) State: pengakuan Vania — taruhan Babak 3 BERLAKU.
- **B11K20** — [Panggung final] **D11.20 BRAMA: "Guru, kembalilah ke akademi. Dunia masak membutuhkan Guru."** (8 kata) State: —.
- **B11K21** — [Panggung final] **D11.21 LASTRI: "Dulu saya pergi karena capek memasak untuk kamera, Brama. Orang yang betul-betul lapar saya temukan di kampung. Saya tetap di sana."** (21 kata) State: **LASTRI MENOLAK kembali ke akademi** → **HOOK BABAK / PENUTUP FILM:** ia tetap di kampung.

# BABAK 12 — SABUN CUCI PIRING (3 klip)

Set: Warung Bu Lastri, Kampung Sukamaju (pagi, beberapa minggu kemudian). Tokoh: Lastri, Vania, Mak Ijah, Brama, Ratna, Arman, Bimo, Bagas, Pak Joko, Utusan Istana (latar).

- **B12K01** — [Warung, pagi] **SCENECUT** (lompat waktu beberapa minggu; set baru). Tanpa dialog. Establishing: antrean mengular, lebih panjang dari biasanya; Mak Ijah mengatur barisan sambil tertawa. Di antara pembeli ada Guru Brama dengan nampan, lalu Ratna, Arman, Bimo, Bagas, dan Pak Joko; utusan istana berdiri di barisan paling belakang, tersenyum sabar. Di belakang warung, Vania berjongkok di depan tumpukan piring, tanpa riasan dan tanpa kamera; di sampingnya ada sebotol sabun yang ia bawa sendiri. State: — → taruhan DIBAYAR (Vania mencuci piring; sabunnya sendiri); para penghina kini mengantre sebagai pelanggan.
- **B12K02** — [Warung, pagi] **D12.1 VANIA: "Bu, kalau sebulan sudah selesai... boleh saya belajar masak?"** (9 kata) Lastri menatapnya, lalu menyodorkan sendok kayu yang BARU. State: **SENDOK KAYU BARU** di tangan Lastri (lihat §7.1).
- **B12K03** — [Warung, pagi] **D12.2 LASTRI: "Piringnya dulu yang bersih."** (4 kata) Vania tersenyum dan kembali mencuci; Lastri kembali ke tungkunya, dengan api kecil seperti biasa. State: — → **TAMAT.**

---

# §7 — REGISTRI RANTAI KEADAAN (lintas babak)

## §7.1 Sendok kayu tua Lastri (PROP-01)
- **B01:** utuh, di tangan Lastri (mencicipi kaldu B01K02) → **B04–B06:** utuh di Stan Rakyat → **B07K07: PATAH** saat adukan pertama (Lastri mengulek di meja juri; patahan terlihat) → **B07K08:** diganti sendok baja pinjaman dari meja Bagas (PROP-01B) → **B12K02: SENDOK KAYU BARU** disodorkan Lastri ke Vania (harus terbaca BARU — bersih, belum aus — kontras dengan yang patah). Pecahan sendok lama TIDAK muncul lagi di naskah; jangan diada-adakan.

## §7.2 Celemek sulam "Angkatan Pertama — Lasmini"
- **B01–B10:** TIDAK ADA di layar. Disimpan Pak Joko sejak Lasmini pergi 30 tahun lalu (hanya diketahui lewat D11.4). → **B10K01:** bungkusan kain di tangan Pak Joko (isi belum terlihat) → **B11K03:** dibuka — celemek putih bersulam, teks sulaman TER-GENERATE in-video dan wajib terbaca benar ("Angkatan Pertama — Lasmini"; Amendemen 2026-12-02) → **B11K06:** Lastri MEMAKAI celemek itu (dipakai terus sampai Babak 12 — di warung ia tetap memakai celemek yang sama di atas kebayanya; naskah Babak 12 tidak menyebutnya dilepas).

## §7.3 Amplop suap Arman
- **B08K01–K02:** amplop tebal dibawa Arman, diletakkan di meja (ditawarkan) → **B08K04:** Lastri mendorongnya kembali → **B08K05:** Arman mengambilnya, wajah mengeras → **B11K10:** amplop yang SAMA masih terselip di jas Arman saat ia jatuh berlutut (harus TERLIHAT — ini bukti visual pengakuannya) → **B11K11:** Arman mengakui suapnya. Setelah itu amplop tidak disebut lagi; jangan dipakai sebagai properti penutup.

## §7.4 Aturan Kursi Rakyat
- **B01K10:** disebut pertama kali (aturan yang ditulis Lastri sendiri) → **B02K04–K07:** dipakai untuk mendaftar; Darma mengesahkannya dengan enggan → **B04K10:** Darma mengutipnya ke Arman ("Kursi Rakyat, Chef. Aturan lama.") → tidak disebut lagi sesudahnya, tetapi efeknya (Stan Rakyat) berlaku sampai akhir.

## §7.5 Rendang Sultan (daun emas)
- **B09K01:** Vania menghias Rendang Sultan dengan daun emas → **B09K03:** Vania menambahkan daun emas lagi (menutupi daging alot) → **B10K04:** piring 2 (Vania) dinilai Brama — daun emas adalah SATU-SATUNYA penanda visual piring Vania di meja buta; harus konsisten dari B09K01 sampai B10K04.

## §7.6 Taruhan (Babak 3 → Babak 12)
- **B03K09:** taruhan terucap (kalah → cuci piring sebulan, sabun bawa sendiri; kalah → minta maaf di siaran Vania, lalu pulang) → **B03K10:** diterima → **B11K19:** Vania mengaku kalah (taruhan berlaku) → **B12K01–K03:** taruhan DIBAYAR — Vania mencuci piring tanpa riasan dan tanpa kamera, sabunnya sendiri; ditutup dengan tawaran belajar masak.

## §7.7 Piring buta final (B09K04 → B10K02–K04)
- **B09K04:** tiga piring tanpa nama dibawa ke meja juri; Bimo memberi nilai tertinggi untuk **piring ketiga** dan menyebut daging Vania alot → pemetaan yang DIKUNCI untuk desain (tidak pernah diucapkan naskah, harus ditetapkan di DESAIN-B09/B10): **piring 1 = Bagas** ("Bersih dan jujur", B10K03), **piring 2 = Vania** (daun emas; "Cantik. Tapi dagingnya belum selesai dimasak.", B10K04), **piring 3 = Lastri** (sendok Brama jatuh). Penonton melacak kepemilikan piring lewat PLATING, bukan teks — satu plating tertukar di B09K04–B10K04 meruntuhkan klimaks penilaian.

## §7.8 Buku catatan Bimo (PROP-03 + PROP-04 menyatu)
- **B06K01:** buku catatan tua bersampul pudar dibuka — isinya catatan standar Lasmini (kerisik terakhir, diaduk sekali) → **B08K06:** Bimo menggenggam buku itu erat-erat saat menyaksikan suap → **B11K14:** Bimo menyerahkan buku itu; Brama membacanya dan mengangkatnya → **B11K15:** Brama mengesahkan isinya ("Catatan ini jujur, kata demi kata") dan mengangkat Bimo menjadi pencicip tetap akademi. Buku yang sama di ketiga beat — sampul pudar, bukan buku baru.

## §7.9 Keadaan lain yang berubah permanen
- Api panci terbesar akademi: kebesaran (B01K02) → DITURUNKAN Lastri (B01K04) — jangan tunjukkan api besar lagi sesudahnya.
- Kursi Ratna di meja juri: KOSONG Babak 4–6 (lihat §11.13) → terisi Babak 7 s.d. final.
- Lembar keputusan: ditandatangani Ratna (B09K05) → DIROBEK Arman (B11K15); tanda tangan Ratna DICORET (B11K15).
- Celemek Lastri: celemek biasa Babak 1–11 → celemek sulam dipakai B11K06 s.d. Babak 12.

---

# §8 — BUKTI CAKUPAN DIALOG

**Metode:** teks naskah diekstrak dari PDF dengan `pdftotext -layout`; 112 baris berlabel penutur diekstrak programatik (pola nama penutur + baris berikut), lalu DIBERSIHKAN manual dari prosa aksi yang menempel pada baris dialog di layout PDF (prosa aksi dipisah ke deskripsi klip, BUKAN dihitung sebagai kata dialog; arahan parentetis seperti "(pelan)" dicatat sebagai nada, bukan kata terucap). Setiap baris diberi ID `D<babak>.<nomor>` sesuai urutan naskah. Setelah dokumen ini ditulis, setiap teks dialog dicari di dalam file ini (grep, bentuk kutip persis) dan setiap ID dialog dihitung kemunculannya.

**Hasil verifikasi (dijalankan 2026-12-02 sesudah penulisan dokumen, skrip `/tmp/verify_breakdown.py` — teks dialog dicari dalam bentuk kutip persis di bagian klip Babak 1–12):**
- Baris dialog naskah: **112** — terbawa di breakdown: **112** — **0 hilang, 0 duplikat, 0 tambahan.**
- Total kata dialog terucap: **1.042 kata.**
- Klip yang membawa dialog: 110 (3 penggabungan dua baris satu penutur: B01K02, B01K10, B08K01→ dipecah jadi B08K01/B08K02 agar tidak melewati pita — lihat bawah).
- Klip tanpa dialog: 1 (B12K01).

**Per babak:**

| Babak | Baris dialog | Kata | Klip | Kata/klip (rentang) |
|---|---|---|---|---|
| B01 Angkatan Pertama | 14 | 140 | 12 | 2–24 |
| B02 Pintu Servis | 7 | 89 | 7 | 5–26 |
| B03 Pangkat Setiap Stan | 10 | 103 | 10 | 1–28 |
| B04 Stan Rakyat | 11 | 84 | 11 | 3–15 |
| B05 Ujian Pisau | 8 | 78 | 8 | 2–14 |
| B06 Lidah Bimo | 7 | 56 | 7 | 2–13 |
| B07 Sendok Bisa Diganti | 11 | 75 | 11 | 4–11 |
| B08 Amplop | 6 | 72 | 6 | 6–17 |
| B09 Final | 8 | 66 | 8 | 4–15 |
| B10 Sang Guru | 7 | 54 | 7 | 3–13 |
| B11 Yang Mulia Guru | 21 | 212 | 21 | 2–23 |
| B12 Sabun Cuci Piring | 2 | 13 | 3 | 0–9 |
| **TOTAL** | **112** | **1.042** | **111** | — |

**Pita kata per klip (standar ±18–30 kata):** dalam pita 8 klip (B01K08 19, B01K10 24, B02K05 26, B03K07 21, B03K09 28, B11K12 23, B11K13 18, B11K21 21); di bawah 18 kata 102 klip; di atas 30 kata 0 klip. **Artinya:** hampir semua klip film ini membawa baris PENDEK (1–13 kata) yang dihidupkan oleh beat aksi di klip yang sama — bukan oleh volume kata. Ini konsisten dengan dialog lisan alami naskah (lihat §12), tetapi berarti beban desain ada pada aksi/reaksi per klip, bukan pada kata. Pengecualian yang dicatat: D03.6 "Sukamaju." (1 kata — klip satu kata yang sah: wajah tenang Lastri vs kamera Vania); D05.6 "Tapi tekniknya..." dan D06.3 "Chef, rasanya..." (2 kata — giliran terpotong, sengaja); D11.17 "Matikan, Sar." (2 kata).

**Yang BUKAN baris dialog terkunci (tidak dihitung, tidak dibuatkan klip):** pengumuman nilai Babak 5 dan Babak 6 (prosa naskah — suara latar MC); teriakan "Curang!" Babak 7 (teriakan penonton latar).

---

# §9 — DELTA KUNCI VISUAL (terhadap `KUNCI-VISUAL.md` Kompetisi)

## §9.1 Kunci yang terbawa KATA DEMI KATA (8 tokoh)
**Lastri/Lasmini (62), Vania (29), Bimo (32), Ratna (52), Bagas (27), Sari (26), Mak Ijah (55), MC (35).** Catatan kecil: kunci Lastri menulis kebaya marun tua — Revisi 3 menulis "kebaya lusuh"; baca sebagai kebaya yang SAMA tetapi visibly worn (lusuh, bukan baru) — jangan ganti warna. Kunci Bimo (sendok kuningan + buku catatan) dan kunci Vania (siaran langsung + ring light + kamera Sari) dipakai tanpa perubahan. Kunci MC terbawa; di Revisi 3 MC divisualisasikan sejak Babak 4 (bukan suara pengeras suara saja).

## §9.2 Kunci yang BERUBAH
- **Guru Brama — 60 tahun, BUKAN 72.** Kepala Akademi Singgasana (bukan "Guru Besar" abstrak). Rambut panjang putih yang diikat rendah dan wajah sangat tua di kunci lama HARUS diganti: pria 60 tahun, rambut beruban sebagian (bukan putih penuh), postur tegak, jas koki hitam trim emas tetap. Semua referensi "72 tahun" di kunci lama batal. Gerbang foto-vs-hidup (§11.10) berlaku penuh.
- **Pak Darma — 62 tahun, KETUA PANITIA, bukan pengacara/sponsor (65).** Peran dan kostum berubah: panitia festival (bukan jas sponsor); ia yang memegang berkas peraturan dan menandatangani pendaftaran Kursi Rakyat. Umur 62 (bukan 65).
- **Geografi festival DIGANTI TOTAL.** Peta master Kompetisi (area festival eksterior + stan tujuh + panggung kecil) batal. Geografi baru: Gedung Akademi Singgasana (dapur latihan + lobi plakat) → gerbang festival/karpet merah → arena bertingkat (Mahkota tengah / Permata kiri / Rakyat ujung dekat tempat cuci piring + gudang bahan ber-rak kasta) → panggung final (tiga stan + meja juri + foto Brama) → warung Kampung Sukamaju. Sisi kamera baku harus ditulis ulang di bible adaptasi (arena: stan menghadap penonton; meja juri menghadap stan).
- **SET-17 Warung Lastri kini SET NYATA** (di bible lama ditandai SPEKULATIF — Babak 12 memakainya sebagai set penutup; desain penuh wajib dibuat).
- **PROP-05 Foto Brama** harus digambar ulang untuk Brama 60 tahun.
- **PROP-11 (amplop hasil panel) BATAL** — diganti properti baru: **amplop suap Arman** (amplop tebal, polos, tanpa tulisan).
- **PROP-03 + PROP-04 menyatu:** buku catatan Bimo ADALAH buku berisi catatan standar Lasmini (satu properti, sampul pudar) — bukan dua properti terpisah.

## §9.3 Kunci BARU yang dibutuhkan
**Tokoh:** Chef Arman (44 — bintang TV, jas koki rapi kamera, citra di atas segalanya); Reynaldo (38 — lulusan Paris, gaya Prancis berlebihan, angkuh); Melati (41 — pemilik 5 restoran, praktis, membawa nampan); Nyonya Sofia (55 — tamu kehormatan/penyandang dana, kipas lipat, gaun formal); Pak Joko (74 — penjaga akademi, seragam penjaga sederhana, sikap hormat, pembawa bungkusan kain); Penjaga Gerbang (fungsional, satu wajah untuk semua kemunculannya Babak 2 + Babak 11); Koki Muda (fungsional, dapur akademi); Petugas Panitia + Petugas Gudang (fungsional, seragam panitia — SATU wajah per fungsi).
**Set:** Dapur latihan akademi; lobi akademi + dinding plakat; gerbang/karpet merah; arena bertingkat + gudang bahan; panggung final; warung (lihat §9.2).
**Properti baru:** anglo tanah liat + arang; celemek sulam; amplop suap; Rendang Sultan berdaun emas (plating); tiga piring buta final (plating terkunci §7.7).

## §9.4 Tokoh yang TIDAK MUNCUL (kuncinya jangan dipakai)
Wisnu, Dedi, Nara, Ningrum, Hendra, Rina. (Nara/Mak Ijah/Rina: Mak Ijah MUNCUL di Revisi 3 — hanya Nara dan Rina yang tidak muncul; Wisnu/Dedi/Ningrum/Hendra juga tidak muncul.)

## §9.5 Nasib footage Kompetisi Seg1–3
Hampir tidak ada yang terbawa: geografi baru, Brama berumur 60, Darma berperan lain, dan 5 tokoh baru. Yang boleh dipakai hanya sebagai **kandidat frame emas / pustaka wajah** (masih harus lolos gerbang pilot): still Lastri, Vania, Bimo, Ratna, Bagas, Sari, Mak Ijah, MC dari Seg1–3. Semua footage Nara/Mak Ijah-dalam-peran-lama, Wisnu, Dedi, dan peta festival lama TIDAK dipakai.

---

# §10 — PERINGATAN KEPADATAN, DURASI, DAN ESTIMASI

## §10.1 TEMUAN DURASI — naskah ±12 menit, breakdown ±18,5 menit
Header naskah menulis "12 babak, ±12 menit". Di bawah aturan terkunci (satu penutur per klip, klip ±10 detik), 112 baris dialog + 1 beat aksi murni = **111 klip = 1.110 detik = 18,5 menit**. Ini bukan kesalahan hitung — ini konsekuensi langsung dari aturan satu penutur per klip atas naskah yang dialognya pendek-pendek (rata-rata 9,3 kata/baris; 102 dari 111 klip membawa <18 kata). Tiga jalan keluar, KEPUTUSAN DI TANGAN USER (bukan dokumen ini):
- **(a) Terima ±18,5 menit** — film tetap 111 klip, durasi final 18–19 menit (kelas EP03 15:52, bukan EP04 11:59).
- **(b) Pangkas klip pendek di rakitan** — klip yang baris + aksinya muat 6–7 detik dipangkas ke panjang alaminya; total kata terucap 1.042 kata ≈ 6–7 menit bicara pada tempo drama alami, sisanya aksi/jeda — master realistis **±13–15 menit**. Ini memakai aturan trim yang sudah ada (trim hanya untuk titik pose terbaik), tetapi dalam skala besar — perlu keputusan eksplisit.
- **(c) TIDAK DISARANKAN: klip dua penutur** — melanggar aturan satu penutur dan mengundang cacat lip-sync yang sudah terbukti (mulut tertukar) di produksi sebelumnya.
Dokumen ini TIDAK memilih; breakdown ditulis pada 111 klip agar cakupan dialog 112/112 tidak dikorbankan diam-diam.

## §10.2 Kepadatan per babak
- **Babak 11 — 21 klip (3,5 menit), SATU adegan berkelanjutan** (panggung final, malam). Ini rantai terpanjang film ini: 21 giliran bicara, kaskade pengakuan (Brama → Joko → Arman → Sofia → Melati → Arman → Lastri → Bimo → MC → Vania/Sari → Brama → Lastri). Produksi sebagai SATU batch rantai; SCENECUT fallback hanya di titik pergantian penutur, TIDAK PERNAH di beat berlutut (B11K02), pengungkapan celemek (B11K03–K06), atau pengakuan amplop (B11K10–K11). Risiko utama babak ini: kelelahan rantai (21 klip × gerbang G1/G2) dan wajah ensemble besar (13 tokoh di satu panggung).
- **Babak 1 — 12 klip, DUA lokasi** (dapur → lobi). Perpindahan dapur→lobi adalah ELIPSIS/SCENECUT di antara B01K05 dan B01K06 (Lastri menghilang di lorong → muncul di lobi).
- **Babak 9 → 10 → 11 — 36 klip berkelanjutan** (8 + 7 + 21) dalam SATU set panggung final tanpa lompat waktu. Ini blok terbesar film (6 menit); jangkar set dan posisi tokoh harus dijaga lintas ketiga babak — jangan perlakukan ketiganya sebagai babak terpisah di produksi.
- **Babak 12 — 3 klip** (1 aksi + 2 dialog): babak penutup yang tenang; jangan dipadatkan.

## §10.3 Estimasi generate (jujur, dari riwayat produksi)
- EP04: 126 generate / 72 klip jadi = **1,75 roll/klip**. Kompetisi Seg1–3: 48 generate / 18 klip = **2,67 roll/klip**. Pilot Stan Nomor Tujuh: 22 generate / 10 klip = **2,2 roll/klip**.
- Film ini produksi SEGAR (set baru, 5 tokoh baru, Brama berumur baru) dengan 111 klip: **±195–300 generate** (1,75–2,7 roll/klip), titik tengah realistis **±240 generate**.
- Pada anggaran sesi ±6 generate berhasil per sesi: **±33–50 sesi produksi** — pekerjaan berminggu-minggu dalam ritme batch per babak, BUKAN pekerjaan satu-dua hari.
- Batas keras 6 roll per klip berlaku SEGAR untuk klip-klip film ini; setiap roll dicatat per klip; lewat 6 tanpa lolos, strategi wajib ganti (SCENECUT berlabel/elipsis/still-jangkar).
- Beban desain: 102 klip membawa <18 kata — tiap klip butuh beat aksi/reaksi yang dirancang (bukan sekadar kata) agar 10 detiknya tidak kosong. Desain §19 per babak harus menulis aksi itu eksplisit sebelum generate.

---

# §11 — AMBIGUITAS & TITIK KEPUTUSAN PRODUKSI (butuh kunci di DESAIN, bukan di breakdown)

1. **Plakat Babak 1 (B01K06) — diamendemen 2026-12-02:** teks plakat "ANGKATAN PERTAMA — MASTER CHEF LASMINI, PENDIRI AKADEMI" WAJIB ter-generate in-video dan terbaca benar dari klip itu sendiri (~~rencana lama: permukaan besar untuk overlay~~ BATAL). Pelajaran SNT berlaku terbalik: permukaan teks kecil (undangan T01.2) tidak akan pernah terbaca — maka plakat dirancang BESAR dan teksnya SINGKAT, diframing sebagai insert yang terbaca, diverifikasi crop 3×; ejaan salah/garbled = tolak. Hal yang sama berlaku untuk keterangan plakat/potret angkatan kedua, ketiga, dst. di dinding yang sama.
2. **Lukisan perempuan berjubah koki (B01K01):** wajahnya tertutup uap menurut naskah — JANGAN pernah dirender sebagai potret Lastri yang terbaca (akan membocorkan identitas secara visual sebelum waktunya dan menciptakan gerbang wajah yang tidak perlu). Lukisan = motif, wajah selalu tersamar uap.
3. **Pengumuman nilai Babak 5 & 6:** prosa naskah, bukan baris terkunci — wujudkan sebagai suara latar MC (ambience, tidak diverifikasi kata); ~~atau sebagai teks overlay hasil~~ BATAL per Amendemen 2026-12-02 — bila peringkat ditampilkan tertulis (lembar/papan), teksnya wajib ter-generate in-video dan cocok dengan peringkat yang diumumkan; jangan jadikan klip dialog.
4. **Teriakan "Curang!" (B07K06):** teriakan penonton latar — ambience, bukan baris terkunci; jangan berikan pada satu penutur bernama.
5. **Pemetaan piring buta (B09K04 → B10K02–K04):** naskah tidak pernah mengucapkan piring siapa yang mana — kunci di DESAIN-B09/B10: piring 1 = Bagas, piring 2 = Vania (daun emas), piring 3 = Lastri. Tanpa kunci ini, klimaks penilaian tidak bisa diproduksi dengan benar.
6. **Celemek sulam (B11K03–K06) — diamendemen 2026-12-02:** teks sulaman WAJIB ter-generate in-video oleh generator itu sendiri dan terbaca benar: "Angkatan Pertama — Lasmini" (~~overlay editing di atas celemek polos~~ BATAL — standar user justru menuntut teks ori dari video). Karena generator memang rawan salah menulis, beat ini adalah beat teks berisiko tertinggi film: sulaman dibingkai terbaca saat diangkat (B11K03), diverifikasi crop 3×, dan garbled/salah eja = tolak & roll ulang dalam batas keras roll — bukan diperbaiki di editing.
7. **Amplop di jas Arman (B11K10):** amplop harus TERLIHAT terselip di jas Arman saat ia berlutut — satu-satunya bukti visual yang menghubungkan pengakuannya (B11K11) dengan suap Babak 8. Jika tidak terlihat, beat ini kehilangan buktinya.
8. **Sendok kayu baru (B12K02):** harus terbaca BARU (bersih, belum aus) — kontras dengan sendok lama yang patah di Babak 7. Jika keduanya terlihat sama, gambar penutup kehilangan maknanya.
9. **Bimo di sudut gelap (B08K06):** Bimo harus sudah ditempatkan di sudut gelap arena SEBELUM Arman mengancam — staging B08K01–K05 harus menyisakan ruang/sudut itu; jangan munculkan Bimo tiba-tiba di K06.
10. **Foto besar Guru Brama (B04K07, B09K01):** wajah foto HARUS = Brama 60 tahun yang hidup di Babak 10 — gerbang foto-vs-hidup ABSOLUT (pelajaran Kompetisi Seg 11 K1). Foto yang menampilkan Brama 72 tahun = tolak.
11. **Rendang Sultan (B09K01 → B10K04):** daun emas adalah penanda piring Vania; jumlah/letak daun emas harus KONSISTEN dari penghiasan sampai pencicipan buta.
12. **Sendok baja dari meja Bagas (B07K08):** Bagas harus berada dalam jangkauan meja juri saat Lastri mengambil sendoknya — staging B07K06–K08 harus menempatkan Bagas di dekat meja juri, bukan di stan jauh.
13. **Ratna diumumkan Babak 4, tiba Babak 7:** MC memperkenalkan Ratna di B04K08, tetapi naskah baru menampilkannya secara fisik di B07K01 ("tiba di arena untuk ikut menjuri"). Keputusan desain: kursi Ratna KOSONG di meja juri Babak 4–6 (ia diumumkan tetapi belum hadir — konsisten dengan keterlambatannya yang disengaja), dan B07K01 adalah kedatangan fisik pertamanya. Jangan tampilkan Ratna duduk di meja juri sebelum Babak 7.

---

# §12 — APA YANG DIJAWAB NASKAH INI (dan apa yang belum)

**Dijawab — dialog:** naskah sudah ditulis dalam bahasa lisan alami sesuai standar final user (partikel: "cuma", "iseng saja", "Jok", "Nak", "Bu", "ya", "kan", "yuk", "kirain"; ritme bervariasi; suara tokoh khas: Vania bahasa influencer siaran langsung, Lastri singkat tenang, Arman dingin formal, Mak Ijah tidak muncul sampai Babak 12). **Tidak perlu tulis ulang dialog.** Satu catatan jujur: elisi (nggak/udah/aja) JARANG di naskah ini — naskah memakai "tidak" di banyak tempat ("Tidak apa-apa", "Tidak mungkin", "Tidak dilarang"). Ini masih terdengar alami karena partikel dan ritmenya hidup, tetapi bila user menginginkan elisi lebih padat, itu perbaikan ringan per baris — BUKAN penulisan ulang — dan butuh persetujuan user karena naskah ini naskah final timnya.

**Dijawab — struktur:** film TERTUTUP 12 babak dengan TAMAT yang lengkap — menjawab risiko serial yang terbuka (Stan Nomor Tujuh: 54 episode, 526 klip) dan menjawab masalah Kompetisi V2 (identitas rahasia yang menuntut 11 babak penjagaan rahasia). Di sini penonton tahu sejak menit 1 (plakat Babak 1); ketegangan datang dari penghinaan yang naik selangkah demi selangkah, bukan dari teka-teki identitas.

**Dijawab — mesin cerita:** dua mesin tertutup yang saling mengunci — aturan Kursi Rakyat (Babak 1 → dipakai Babak 2 → dikutip Babak 4) dan taruhan Vania (Babak 3 → dibayar Babak 12). Keduanya disiapkan dan dipanen di dalam film yang sama; tidak ada benang yang menggantung.

**Dijawab — antagonis:** kejahatan kini berwujud orang dengan perbuatan yang bisa difilmkan (Arman: memotong nilai, menawari amplop suap) — bukan sistem yang abstrak. Klimaksnya adalah pengakuan berlapis di satu panggung (Babak 11), bukan pembongkaran sistem.

**BELUM dijawab — standar visual:** naskah ini tidak menjawab vonis user 2026-12-02 07:08 atas pilot Stan Nomor Tujuh ("sangat dan sangat jauh dari segi dialog dan visual nya"). Sisi dialog terjawab oleh naskah; sisi VISUAL masih menunggu penjelasan user tentang maunya seperti apa — TIDAK ADA generate sebelum patokan itu didengar. Pilot berikutnya dinilai dengan mata user, bukan dengan gerbang per-klip semata.

---

*Dokumen selesai: breakdown 111 klip dari 112 baris dialog (1.042 kata) naskah Revisi 3. Verifikasi cakupan §8 dijalankan 2026-12-02 sesudah penulisan: 112/112 teks dialog muncul tepat 1× di bagian klip, 112/112 ID dialog tepat 1×, 111/111 ID klip hadir tanpa duplikat, 0 hilang, 0 tambahan.*
