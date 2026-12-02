# RENCANA PRODUKSI — "STAN NOMOR TUJUH" MUSIM 1

**Status:** RENCANA — belum ada generate. Produksi dimulai hanya setelah user menyetujui paket pra-produksi (breakdown + kunci visual) dan Pilot Episode 1 dinilai.
**Dokumen induk:** `BREAKDOWN-MUSIM-1.md` (526 klip, 54 episode) · `KUNCI-VISUAL-SNT.md` (bible visual) · naskah `NASKAH-STAN-NOMOR-TUJUH-MUSIM-1.txt` (terkunci, tidak diubah).
**Aturan yang mengikat:** Standar Rantai Terkunci pipeline (jangkar frame-awal PNG + resume snapshot, gerbang G1 angle & G2 set dinilai dulu terukur piksel, blocking penutur berprofil di detik pertama, potongan lurus), batas keras 6 roll/klip, still-anchor (perbaiki cacat di gambar jangkar, bukan melawan lewat prompt), QC whisper dua lintasan (VAD aktif + cek silang VAD mati) + cek visual mulut penutur per klip dialog.

---

# 1. FASE PRODUKSI

## Fase 0 — Persetujuan paket (sebelum generate apa pun)
- User menyetujui breakdown + kunci visual (atau menandai koreksi: terutama Bendera §8 kunci visual — denah aula, overlay teks untuk semua tulisan cerita).
- Tidak ada klip digenerate di fase ini.

## Fase 1 — PILOT: Episode 1 penuh (10 klip) — GERBANG PERSETUJUAN VISUAL
- Tujuan pilot bukan sekadar "Ep01 jadi", melainkan mengunci ASET yang dipakai 53 episode berikutnya:
  1. **Frame emas tokoh:** Lastri (dua fase: gedung tanpa celemek & stan dengan celemek), Ningrum, Vania+Sari, Petugas — dibuat dari klip jangkar pilot dan disetujui user satu per satu.
  2. **Frame emas set:** Gedung Perhimpunan pagi, Pintu Depan Festival, (Stan Tujuh versi tersegel difoto sekalian sebagai referensi Ep03–05 walau episodenya belum diproduksi).
  3. **Uji rantai:** dua rantai dalam episode (gedung K01–K06; pintu K07–K10) harus lolos gerbang G1/G2 dengan kelas diff target ±2/255 dan skala tokoh ≤±5%.
  4. **Uji overlay teks:** plakat Angkatan 01 + undangan dikerjakan sebagai overlay editing pada master pilot — user menilai apakah seluruh teks cerita musim ini layak memakai jalur overlay (keputusan ini mengunci ±40 beat teks di 54 episode).
- Master pilot dirakit (±100 detik, musik bed piano kontinu + ducking dua tingkat sesuai aturan pasca-produksi), dikirim ke user sebagai file + cadangan Drive.
- **Produksi berhenti di sini sampai user menilai pilot.** Tiga kemungkinan keputusan user: (a) lolos — lanjut Fase 2; (b) lolos dengan koreksi kunci (wajah/set/cahaya) — kunci direvisi, klip terdampak pilot di-generate ulang sebelum lanjut; (c) tidak lolos — berhenti, kunci dibangun ulang. Tidak ada episode lain yang diproduksi sebelum keputusan ini.

## Fase 2 — Produksi batch per episode (Ep02 → Ep54)
- **Satu batch = satu episode** (9–12 klip). Di dalam episode: klip rantai digenerate berurutan dari jangkar; SCENECUT antar-set dalam episode yang sama boleh digenerate sebagai jangkar segar terpisah setelah jangkar utamanya lolos.
- Urutan batch mengikuti urutan episode TANPA melompat (kontinuitas properti & wajah bergantung padanya), dengan dua pengecualian persiapan:
  - Properti foto lama (PROP-SNT-04) dibangun sebagai still tersetujui saat Ep47 mendekat (Fase 2 akhir), bukan di awal — di Ep01 foto hanya tampak punggung/sudut.
  - Set Warung (SET-SNT-17) dibangun & diuji sebagai jangkar tunggal saat Ep54 mendekat.
- **Laporan per episode** kepada user setiap batch selesai: tautan master episode + cadangan Drive, jumlah roll terpakai per klip, cacat yang diterima dengan catatan, titik cek user (baris yang dibaca ASR menyimpang, dsb.). Tidak ada laporan di tengah batch; tidak ada episode yang diterbitkan sebelum user melihat masternya.
- Perakitan master per episode langsung di batch yang sama: normalisasi audio per klip (WAV 48 kHz stereo), potongan lurus, overlay teks cerita, musik + ducking, loudness target −14 s.d. −16 LUFS.
- Ritme realistis: mengikuti jendela kuota generator bergulir 24 jam dan batas ±6 generate sukses per sesi agen — satu episode dapat memakan lebih dari satu sesi; batch berhenti bersih di titik tercatat dan dilanjutkan sesi berikutnya dari titik itu (pola yang sama dengan produksi Kompetisi).

## Fase 3 — Penutup musim
- Sesudah Ep54: pemeriksaan kesinambungan musim penuh (properti, kode, wajah), paket rilis musim (judul seri & deskripsi playlist — keputusan final user), lalu penerbitan per episode sesuai keputusan user. Tidak ada penerbitan otomatis.

---

# 2. AKUNTANSI ROLL — DINYATAKAN TERBUKA

- Produksi serial ini adalah **produksi BARU**. Batas keras 6 roll per klip berlaku FRESH untuk 526 klip breakdown ini: setiap klip mulai dari hitungan 0/6, dan setiap roll (termasuk yang ditolak QC) tercatat di catatan produksi episodenya (`PRODUKSI-EP<nn>.md` di folder ini).
- Ini BUKAN reset diam-diam atas produksi Kompetisi: klip-klip serial ini adalah klip yang berbeda (cerita, dialog, dan set berbeda) dari 18 klip Kompetisi yang sudah diproduksi; tidak ada satu pun klip Kompetisi yang "dilanjutkan hitungannya" ke sini, dan tidak ada klip serial yang mewarisi sisa kuota klip Kompetisi.
- Pengecualian batas (SCENECUT berlabel / elipsis / still-anchor edit) mengikuti aturan pipeline yang sama dan selalu dicatat terbuka di laporan episode, seperti preseden Kompetisi Seg3 K5 (strategi still disetujui user, roll pengecualian dihitung terpisah dan dinyatakan).
- Perkiraan beban jujur: 526 klip dengan rasio roll historis ±1,4–2,4 roll/klip (Kompetisi Seg1–3: 48 roll untuk 18 klip ≈ 2,7 — termasuk dua klip bermasalah berat) berarti musim ini berada di kisaran ±800–1.300 generate. Pada laju kuota yang teramati, ini pekerjaan berminggu-minggu, bukan berhari-hari — karena itu pilot dan gerbang per episode penting: kesalahan kunci yang ditemukan di Ep30 akan 30 kali lebih mahal daripada di pilot.

---

# 3. WARISAN DARI PRODUKSI KOMPETISI — PAKAI / BUANG

## Dipakai (sebagai pustaka still-anchor & referensi, BUKAN sebagai footage)
- **Frame-frame terterima Seg1–3 Kompetisi** (`~/workspace/oddchapter/kompetisi/Seg{1,2,3}K*.mp4` + arsip frame di `work/`): kandidat still jangkar untuk WAJAH tokoh yang kuncinya identik — Lastri, Vania, Bimo, Wisnu, Ratna, Darma, Sari, MC, Bagas — dan untuk wajah Brama versi foto (frame foto PROP-05 Kompetisi dari Seg1 K4 adalah referensi awal wajah Brama; wajah hidupnya tetap harus dibangun dan dicocokkan). Setiap still yang dipakai tetap wajib lolos gerbang terhadap kunci SNT dan disetujui pada pilot — tidak ada still yang otomatis sah.
- **Still bersih hasil strategi Ep. Kompetisi Seg3 K5** (`work/S3K5-anchor-clean-v1.png`) sebagai preseden metode: cacat yang tertanam di gambar diperbaiki di gambar.
- **Pelajaran produksi Kompetisi yang terbawa sebagai aturan:** pisahkan pengumuman MC dari bisikan dalam klip berbeda; hitung tokoh eksplisit pada beat kerumunan; hindari gerakan kamera mundur/dolly; baris dialog pertama selalu di detik 0–2 sehingga blocking penutur diatur sejak desain; teks terbaca utuh (nama/angka) dari generator = kelas tolak.
- **Dokumen desain Kompetisi** (KUNCI-VISUAL + DESAIN-SEG1–12) sebagai bahan rujukan grammar kamera — bukan sebagai desain shot serial ini.

## Dibuang (tidak dipakai di serial ini)
- **Seluruh 18 klip Kompetisi sebagai footage** — dialog & cerita berbeda; tidak ada yang bisa disambung ke serial.
- **Kunci tokoh Nara, Mak Ijah, Rina** — tokohnya tidak ada di naskah serial.
- **Geografi luar ruang Kompetisi** (jalur festival, gerbang, stan di bawah kanopi) — diganti denah aula SNT §2.
- **Mesin cerita Kompetisi yang tidak ada di naskah serial:** map standar Lasmi (PROP-04 lama), foto dinding Brama sebagai penampakan (PROP-05 lama), buku pegangan Bagas, peti tertukar Rina, kursi kehormatan — tidak masuk registri SNT.
- **Naskah Kompetisi V1–V4 & Naskah Penuh** — berstatus tergantikan/diarsipkan (keputusan user 2026-12-01 23:00); tidak menjadi sumber dialog serial.

---

# 4. RISIKO SPESIFIK SERIAL INI (diurutkan dampak)

**R1 — Konsistensi 54 episode dalam produksi panjang.** 526 klip diproduksi berminggu-minggu lintas banyak sesi: wajah, set aula, dan keadaan properti harus tetap sama dari Ep01 ke Ep54. Mitigasi: frame emas dikunci di pilot dan TIDAK diubah di tengah musim tanpa keputusan user; setiap episode dibuka dengan verifikasi jangkar terhadap frame emas (bukan terhadap episode sebelumnya saja); catatan produksi per episode mencatat still jangkar yang dipakai. Risiko terbesar bukan satu klip gagal, melainkan pergeseran kecil yang menumpuk — karena itu gerbang wajah/set dinilai terhadap kunci musim, bukan terhadap klip tetangga.

**R2 — Kontinuitas piring berkode.** Mesin keadilan musim ini adalah kode: E4 (Ep09) → verifikasi E4=07 (Ep11) → F3 bocor (Ep35) → kode baru K2/M6/Q8 (Ep37) → penilaian berurutan K2 (Ep38), M6 (Ep39), Q8 (Ep40) → pemetaan dibuka (Ep42: Q8—07; skor 95/91/89). Penonton mengikuti piring dari PLATING-nya (cekungan nasi Lastri, simetri Vania, gulungan Bagas), bukan dari teks kartu (yang overlay). Satu klip penilaian yang plating-nya tertukar atau berubah bentuk meruntuhkan tiga episode klimaks. Mitigasi: kunci plating per pemilik di KUNCI-VISUAL-SNT §5 (PROP-SNT-09) + frame emas plating dibuat di Ep33 (episode plating murni) dan dipakai sebagai still referensi wajib untuk Ep35–42; urutan masuk piring di meja juri tidak boleh diubah dari breakdown.

**R3 — Rantai tali pembatas Ep45–47 (rantai tersulit musim ini).** Tiga episode, satu set, satu waktu (petang), ±31 klip yang secara emosional adalah SATU adegan berkelanjutan: tali ditahan (Ep44) → piala diletakkan → Brama masuk dari pintu timur, berjalan, berhenti, tas turun (Ep45) → berbalik melewati tali, "Guru. Ibu nunggu di sini?", jabatan dua tangan + membungkuk (Ep46) → foto lama dibuka (Ep47). Kegagalan khas: posisi tali/meja kecil/piala bergeser antar-episode, cahaya petang berubah, tas Brama berpindah tangan tidak konsisten (bahu → Wisnu Ep46K01 → dibawa Wisnu Ep47K01), bungkusan sendok retak hilang dari tangan Lastri. Mitigasi: ketiga episode diproduksi sebagai SATU batch rantai (tidak diselingi episode lain), dengan still jangkar bersama yang dibuat dari frame akhir Ep44; gerbang G1/G2 dinilai antar-episode seketat antar-klip; bila satu klip mentok 6 roll, strategi cadangan resmi = SCENECUT berlabel pada titik pergantian penutur (bukan pada beat membungkuk atau beat foto — dua beat itu wajib rantai).

**R4 — Foto lama & wajah lintas usia.** Foto Ep47 memuat Brama muda + Lastri lebih muda memegang sendok yang sama; penonton membandingkannya dalam frame yang berdekatan dengan Brama & Lastri hari ini, dan foto yang sama sudah "ada" sejak Ep01. Wajah muda yang tidak turun dari kunci yang sama = pengakuan Ep46–47 kehilangan bukti visualnya. Mitigasi: properti foto dibangun sebagai still tersendiri yang disetujui user sebelum Ep47 diproduksi; di Ep01 foto tidak pernah ditunjukkan isinya (hanya punggung/sudut di tangan), sehingga tidak ada versi foto awal yang bisa bertabrakan.

**R5 — Beban teks cerita & dua versi papan/kartu.** Serial ini mengandung lebih banyak teks penentu cerita daripada seluruh produksi sebelumnya: plakat angkatan, undangan, daftar periksa, dua versi papan stan, dua versi kartu menu, kartu kode, kartu protokol, papan kerja, layar nilai. Semuanya overlay editing (aturan kunci §1.3) — risikonya bergeser dari generator ke meja editing: overlay yang salah nama/angka adalah cacat cerita, bukan cacat gambar. Mitigasi: daftar overlay per episode diekstrak dari breakdown (setiap catatan "teks = overlay editing") dan diperiksa dua kali sebelum master episode dikunci; papan lama vs papan baru dan kartu menu lama vs baru dibedakan juga secara VISUAL di dalam klip (posisi, keadaan, siapa memegang) supaya penonton tidak bergantung pada teks saja.

**R6 — Episode tanpa dialog (Ep08, 27, 33).** Tiga episode murni aksi memasak: risiko retensi (tidak ada dialog yang menahan penonton) dan risiko QC (tidak ada whisper yang bisa memverifikasi isi — hanya gerbang visual). Mitigasi: grammar proses perbandingan tiga stan (kunci §6 butir 5), durasi klip dijaga ketat 10 detik, dan ketiga episode ini dijadwalkan produksinya setelah episode dialog di sekitarnya stabil — bukan di awal musim.

**R7 — Layar di dalam layar.** Sedikitnya 10 beat bergantung pada layar (rekaman lama Vania, klip penonton, monitor, siaran langsung Ep51). Generator buruk dalam menampilkan layar yang konsisten; konten layar yang berubah antar-klip merusak rantai bukti Vania. Mitigasi: layar selalu digambarkan generik/blur ringan di klip + konten layar dipasang saat editing dari aset yang sama (rekaman "lama" dibuat sekali sebagai aset dan dipakai ulang di Ep16, 23, 30, 31, 39, 51).

---

# 5. URUTAN KEPUTUSAN USER YANG DIBUTUHKAN

1. Persetujuan paket pra-produksi ini (termasuk denah aula & jalur overlay teks).
2. Penilaian Pilot Ep01 (gerbang Fase 1) — termasuk persetujuan frame emas satu per satu.
3. Sesudah itu: laporan per episode; keputusan user hanya dibutuhkan pada (a) klip yang mentok batas roll dan butuh strategi pengecualian, (b) still properti foto lama (sebelum Ep47), (c) paket rilis & penerbitan di akhir musim.
