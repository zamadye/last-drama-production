# PRODUKSI SEG1 — TANDA TANGAN ITU (EP05 "Dititipkan ke Panti") — COLD OPEN

Serial: Ibu Pembantu — EP05 (naskah cadangan Panti, dipromosikan user menjadi EP05
2026-11-30; produksi dimulai 2026-11-30 07:26 Kuching). Standar produksi =
STANDAR TERKUNCI EP04 persis (jangkar frame-awal + snapshot resume, dua gerbang
angle/set dinilai dulu, blocking menyesuaikan model, potongan lurus). Penekanan
user untuk EP05: shot angle dan sambungan frame.

## KONTEKS & STRUKTUR SEGMEN

- **Lokasi TUNGGAL, adegan kontinu:** INT. RUANG PENDAFTARAN, PANTI WULAN ASRI —
  SIANG. Keenam klip adalah SATU adegan tanpa jeda waktu: K1 klausul dibacakan →
  K2 formulir digeser → K3 Vania menandatangani → K4 pengungkapan pintu (Lastri +
  Nara sudah mendengar semuanya) → K5 bisikan Nara → K6 Lastri melangkah masuk.
  RANTAI PENUH K1→K6 (start-frame + snapshot resume di semua klip lanjutan);
  tidak ada SCENECUT di segmen ini.
- **Prinsip segmen (naskah):** penonton merasakan ketidakadilan sebelum diberi
  tahu — klausul paling kejam diucapkan sedatar formalitas biasa. Relasi kuasa:
  pena & kertas di tangan petugas + Vania; Lastri & Nara di luar pintu tanpa
  kuasa. Informasi ditahan: siapa Lastri bagi panti ini (tidak disinggung).
- **Klip kunci segmen:** K1 (baris klausul — baris SHORTS #1) dan K5 (bisikan
  Nara — baris SHORTS #2). K4 adalah beat pengungkapan visual tanpa dialog.
- **Kartu teks "TIGA HARI SEBELUMNYA" + judul episode = tahap EDITING** (di
  akhir K6), BUKAN di dalam klip mentah. Klip mentah dilarang memuat teks.

## GEOGRAFI TERKUNCI — RUANG PENDAFTARAN PANTI WULAN ASRI (dibangun K1, diwarisi semua klip)

- Ruangan pendaftaran panti yang bersih dan terang, SIANG: dinding krem hangat
  pucat, lantai keramik krem muda mengkilap.
- **Meja pendaftaran kayu ek muda** melintang di TENGAH frame; di belakangnya
  duduk PETUGAS menghadap sisi pengunjung (tiga-perempat ke kamera).
- Di depan meja (sisi kamera): VANIA berdiri membelakangi kamera
  tiga-perempat, menghadap petugas.
- **Dua kursi pengunjung** sederhana di depan meja: Vania berdiri di kursi
  kanan; kursi KIRI KOSONG dengan **jaket pria kantor terang tergantung di
  sandarannya** (kursi kosong Bimo — properti cerita kunci, harus terbaca).
- Di atas meja: setumpuk kecil **formulir putih + satu pena** di sisi petugas;
  tanaman pot kecil di sudut jauh meja. (Teks formulir TIDAK terbaca — jarak
  medium, kertas tidak close-up; isi dibawa dialog.)
- **Pintu TERBUKA di dinding BELAKANG-KIRI**, cahaya koridor terang di
  baliknya (tempat Lastri + Nara berdiri — terungkap K4 saat kamera mundur).
- Deretan kursi tunggu sederhana di sepanjang dinding KANAN + jendela besar
  berdaylight lembut di dinding kanan.
- Sumbu kamera: sisi pengunjung, eye-level ±1,4 m, nuansa 35mm, TIDAK melompat
  sisi di seluruh segmen.

## BLOK TOKOH VERBATIM (naskah; diulang persis di setiap prompt)

- Bu Lastri: "Bu Lastri, a 62-year-old Indonesian woman with her grey hair in a neat bun with a small gold hairpin, wearing a simple sage green kebaya with a subtle floral pattern, reading glasses hanging from a beaded cord around her neck, a gentle wrinkled face" (+ penegasan "deeply wrinkled 62-year-old face")
- Vania: "Vania, a 29-year-old Indonesian woman with her dark hair in a high bun with a cream scrunchie, wearing a cream blazer and a small gold pendant necklace, an elegant arrogant expression"
- Nara: "Nara, a 9-year-old Indonesian girl with two small pigtails, wearing a yellow dress, carrying a toy tablet" (+ formulasi rambut pemenang EP04: "centre parting, TWO low pigtails tied with yellow hair ties, one hanging IN FRONT of each shoulder framing her face, NOT a single ponytail, NOT a side ponytail" + badan tiga-perempat)
- Petugas pendaftaran (tokoh minor satu adegan — deskripsi singkat konsisten, per naskah tanpa blok penuh): "a registration officer, an Indonesian woman of about 30 years old with her neat black hair tied back, wearing a light blue nursing-home uniform blouse"
- Bimo TIDAK muncul di segmen ini (hanya jaketnya di kursi kosong).

## PELAJARAN TERKUNCI EP04 YANG DITERAPKAN

Baris pertama selalu jatuh 0–2 dtk (fakta model) → visibilitas mulut direkayasa
lewat blocking (penutur tiga-perempat/profil sejak detik pertama). Non-penutur
dibekukan eksplisit ("eyes downcast / mouth firmly closed"), reaksi hanya
setelah baris selesai. Baris lembut (K3 gumaman, K6) = urutan aksi terbalik:
ucap dulu wajah terlihat, aksi fisik (menandatangani / melangkah) SETELAH baris
selesai. Tanpa gestur makan/minum/mencicipi (tidak ada di segmen ini). Tidak
ada relokasi tokoh duduk dalam klip (semua tokoh yang berdiri tetap berdiri;
petugas tetap duduk di kursinya). Klip rantai: klausul frame-0 pixel-faithful +
larangan perabot baru. Vokalisasi luar naskah = tolak. Subtitle terbakar
generator = tolak. K6 klip penutup segmen: waspada fade paksa — terima hanya
via trim terdokumentasi. Musik klip: frasa terkunci "Soft emotional piano
background music at low volume under the dialogue." (K4 tanpa dialog: piano
lembut volume rendah + keheningan tokoh eksplisit).

## QC

Whisper SMALL + WORD-TIMESTAMPS + VAD AKTIF (`work/qc_whisper.py`, venv
~/whisper-venv) vs naskah persis; diff frame-0 (`work/diff.py`) per sambungan
(target kelas ±2/255; skala tokoh ≤±5%) + verifikasi visual penuh; frame
sampel f0/f36/f72/f108/f144/f192/f239 + crop rapat penutur & non-penutur.
Maks 3 percobaan per klip; anggaran sesi ±6 generate.

---

## DESAIN §19 — Seg1K1 (JANGKAR SEGAR — pembuka episode & lokasi)

- **Scene/beat:** EP5-S1-B1 — klausul paling kejam diucapkan sedatar formalitas
  biasa; penonton merasakan ketidakadilan sebelum diberi tahu.
- **Shot size/composition:** Medium shot. Petugas duduk di belakang meja
  TENGAH-KANAN frame, tiga-perempat menghadap kamera/Vania, wajah + mulut
  TERLIHAT jelas. Vania di depan meja TENGAH-KIRI, punggung tiga-perempat ke
  kamera (bukan penutur; wajah tidak perlu terbaca). Kursi kosong + jaket pria
  di KIRI Vania terbaca di tepi kiri frame. Formulir + pena di atas meja di
  depan petugas. Pintu belakang-kiri di luar/tepi frame (geografi dicatat;
  terungkap K4).
- **Camera:** Eye-level ±1,4 m, nuansa 35mm, STATIS TOTAL sepanjang klip.
- **Blocking:** Petugas menunjuk satu baris formulir dengan penanya (tangan di
  atas kertas, wajah TETAP terangkat tiga-perempat — tidak menunduk dalam),
  membacakan baris itu datar administrasi, lalu menatap Vania menunggu. Vania
  diam membelakangi, mulut tertutup (tidak terlihat pun tidak bergerak).
- **Dialogue (naskah persis):** PETUGAS: "Kalau Ibu meninggal di sini, keluarga
  tidak perlu dikabari."
- **Lip-sync lock:** only the registration officer's mouth moves while
  speaking; Vania keeps her mouth closed and still.
- **Ending state (state-out):** Petugas menahan pena di atas baris formulir,
  menatap Vania; formulir tetap di sisi petugas di atas meja; Vania diam.
- **QC criteria (jangkar):** Geografi sesuai kunci di atas (meja, kursi kosong
  + jaket, pintu belakang-kiri, kursi tunggu kanan); petugas konsisten
  deskripsi (blus biru muda, ±30 th); Vania cocok frame emas EP04 (sanggul
  tinggi + scrunchie krem, blazer krem, liontin emas); whisper = 1 baris
  petugas PERSIS, satu penutur; mulut petugas terdokumentasi terbuka di tengah
  baris (crop rapat); kamera statis; tanpa subtitle terbakar; tanpa fade.
  Maks 3 percobaan (jangkar — prioritas).

## DESAIN §19 — Seg1K2 (RANTAI dari K1)

- **Scene/beat:** EP5-S1-B2 — formalitas berjalan: formulir + pena digeser
  melintasi meja ke arah Vania; tangan Vania ragu sesaat di atas kertas.
- **Shot size/composition:** Membuka IDENTIK frame akhir K1 (start-frame +
  resume). Setelah baris petugas, SATU push-in lambat termotivasi mengikuti
  geseran formulir, berakhir medium-close tiga-perempat SAMPING Vania di meja:
  tangan Vania melayang ragu di atas formulir di latar depan bawah, PROFIL
  Vania terbaca di frame yang sama (menyiapkan K3), kursi kosong + jaket di
  tepi kiri belakangnya.
- **Camera:** Statis 0–±3 dtk pada komposisi warisan; lalu satu push-in lambat
  tunggal; statis di akhir. Dilarang reframe/zoom mendadak/lompat angle.
- **Blocking:** Petugas menggeser formulir + pena melintasi meja SAMBIL
  berucap (wajah terangkat tiga-perempat, mulut terlihat; tangan yang
  menggeser, wajah tidak menunduk). Setelah barisnya selesai: tangan Vania
  masuk frame melayang di atas kertas, ragu, tidak menyentuh pena dulu.
  Vania diam, mulut tertutup rapat.
- **Dialogue (naskah persis):** PETUGAS: "Tanda tangan di sini, Bu Vania."
- **Lip-sync lock:** only the registration officer's mouth moves while
  speaking; the other characters keep their mouths closed and still.
- **Ending state:** Vania profil tiga-perempat di meja, tangan melayang di
  atas formulir, pena tergeletak di atas kertas; petugas di tepi frame
  belakang meja, tangan sudah ditarik.
- **QC criteria:** Gerbang diff frame-0 vs frame akhir K1 + verifikasi visual;
  set identik; push-in tunggal termotivasi (bukan pindah tempat); whisper =
  1 baris petugas persis; mulut petugas terdokumentasi; tangan ragu terbaca;
  teks formulir tidak terbaca. Maks 3 percobaan.

## DESAIN §19 — Seg1K3 (RANTAI dari K2)

- **Scene/beat:** EP5-S1-B3 — Vania melirik kursi kosong di sampingnya, lalu
  menandatangani dengan cepat sambil bergumam membenarkan diri.
- **Shot size/composition:** Membuka IDENTIK frame akhir K2 (profil
  tiga-perempat Vania di meja, tangan di atas formulir). Kamera STATIS
  sepanjang klip. Framing Vania dominan; kursi kosong + jaket terbaca di
  arah lirikan (tepi kiri frame).
- **Blocking (urutan terbalik untuk gumaman):** Dalam detik pertama Vania
  MENENGOK ke kiri ke arah kursi kosong (profil memperdalam, mulut TERLIHAT)
  dan menggumamkan barisnya SAMBIL menoleh — wajah tidak menunduk ke kertas
  selama baris. SETELAH baris selesai: ia mengambil pena dan menandatangani
  dengan cepat (kepala boleh menunduk HANYA setelah baris usai), lalu
  meletakkan pena. Petugas beku diam di latar, mulut tertutup rapat.
- **Dialogue (naskah persis):** VANIA: "Ini cuma formalitas. Yang penting Ibu
  dirawat baik." (intonasi: gumaman membenarkan diri, datar tertahan)
- **Lip-sync lock:** only Vania's mouth moves while speaking; the other
  characters keep their mouths closed and still.
- **Ending state:** Formulir sudah tertandatangani di atas meja, pena
  tergeletak di sampingnya; Vania menatap kertas itu, tangan sudah lepas;
  petugas diam di belakang meja.
- **QC criteria:** Gerbang diff + set identik; whisper = baris Vania persis
  (dua kalimat, satu penutur); mulut Vania terdokumentasi terbuka saat baris
  (crop rapat, jendela 0–2 dtk); aksi tanda tangan terjadi SETELAH baris;
  lirikan ke kursi kosong terbaca. Maks 3 percobaan.

## DESAIN §19 — Seg1K4 (RANTAI dari K3 — PENGUNGKAPAN, TANPA DIALOG)

- **Scene/beat:** EP5-S1-B4 — kamera mundur dari meja ke pintu yang terbuka:
  Bu Lastri + Nara sudah berdiri di sana dan sudah mendengar semuanya.
- **Shot size/composition:** Membuka IDENTIK frame akhir K3; SATU dolly-out
  lambat kontinu (gerakan tunggal termotivasi: penonton mundur selangkah
  bersama kesadaran Vania) melebar menjadi medium-wide: meja + petugas +
  Vania menyusut ke TENGAH-KANAN; pintu terbuka BELAKANG-KIRI masuk frame
  dengan LASTRI berdiri di ambangnya memegang koper kecil, NARA di
  sampingnya memegang tablet mainan — keduanya tiga-perempat, wajah terbaca
  ukuran medium. Kamera berhenti statis menahan tableau ini sampai akhir.
- **Blocking:** Lastri diam mematung di ambang, menggenggam pegangan koper
  kecil dengan kedua tangan di depan badan, menatap meja pendaftaran, TIDAK
  menangis, mulut tertutup rapat. Nara berdiri rapat di sisi Lastri,
  memeluk tablet mainan di dada, menatap meja/Vania, mulut tertutup. Vania +
  petugas di meja tetap diam (Vania masih menatap formulirnya); tidak ada
  yang berucap; tidak ada gerakan besar dari siapa pun.
- **Dialogue:** TANPA DIALOG. *Lip-sync lock: no character speaks; all
  mouths closed and still.*
- **Ending state:** Tableau tertahan: Lastri + Nara di pintu (tengah-kiri),
  meja pendaftaran tengah-kanan — dua kutub kuasa dalam satu frame.
- **QC criteria:** Gerbang: frame 0 = frame akhir K3; set identik (ruangan
  yang sama melebar, BUKAN tempat baru — pintu memang di dinding
  belakang-kiri sesuai kunci geografi); dolly-out tunggal kontinu, tanpa
  lompat angle; Lastri cocok kunci (sangat berkerut 62, tusuk EMAS, kacamata
  HANYA di tali, kebaya sage, koper kecil); Nara cocok kunci + dua kuncir +
  dua ikat kuning TERBUKTI via crop; whisper + VAD = NOL segmen ucapan;
  semua mulut tertutup di frame sampel; tanpa subtitle terbakar; tanpa
  fade. Maks 3 percobaan.

## DESAIN §19 — Seg1K5 (RANTAI dari K4 — BISIKAN NARA)

- **Scene/beat:** EP5-S1-B5 — framing warisan tableau K4; Nara menatap
  neneknya dan berbisik ketakutan: pertanyaan anak 9 tahun yang merangkum
  seluruh ketidakadilan episode.
- **Shot size/composition:** IDENTIK frame akhir K4 (kamera STATIS, posisi
  warisan — tidak ada push-in/reframe). Nara di pintu tengah-kiri,
  tiga-perempat, wajah terangkat ke arah Lastri di sampingnya.
- **Blocking:** Dalam detik pertama Nara menolehkan wajahnya lebih penuh ke
  arah neneknya (tiga-perempat ke Lastri, mulut TERLIHAT dari kamera) dan
  BERBISIK dengan wajah terangkat — tidak menunduk, tidak memeluk tablet
  lebih erat selama baris (aksi memeluk SETELAH baris bila ada). Lastri
  BEKU total selama baris: tatapan tetap ke meja, mulut tertutup rapat,
  tanpa reaksi kepala. Setelah baris usai: Nara menahan tatapan ke neneknya.
- **Dialogue (naskah persis):** NARA: "Nek… Nenek mau dibuang?" —
  PENGECUALIAN INTONASI naskah: bisikan bergetar ketakutan (bukan datar).
- **Lip-sync lock:** only Nara's mouth moves while speaking; the other
  characters keep their mouths closed and still.
- **Ending state:** Nara menatap neneknya menunggu jawaban; Lastri masih
  menatap meja, koper tergenggam — menyiapkan K6.
- **QC criteria:** Gerbang diff + set identik + kamera statis mutlak;
  whisper = 1 baris Nara persis, satu penutur; mulut Nara terdokumentasi
  terbuka di tengah bisikan (crop rapat); mulut Lastri tertutup rapat
  sepanjang jendela (crop rapat); dua kuncir + dua ikat kuning tetap
  terbukti. Maks 3 percobaan.

## DESAIN §19 — Seg1K6 (RANTAI dari K5 — PENUTUP SEGMEN)

- **Scene/beat:** EP5-S1-B6 — Lastri menatap Vania sejenak (keadaan warisan),
  berbicara menenangkan cucunya, menggenggam koper lebih erat, dan melangkah
  masuk dengan tenang. Martabat yang memilih, bukan menyerah.
- **Shot size/composition:** IDENTIK frame akhir K5; kamera STATIS.
- **Blocking (urutan terbalik):** Frame 0 = Lastri masih menatap meja/Vania
  (beat "menatap Vania sejenak" adalah state warisan). Dalam detik pertama
  ia menolehkan kepala turun-tiga-perempat ke arah Nara di sampingnya
  (mulut TERLIHAT) dan mengucapkan barisnya DATAR TENANG dengan wajah cukup
  terangkat agar mulut terbaca — tidak menunduk dalam, tidak menangis.
  SETELAH baris selesai: genggaman tangannya pada pegangan koper terlihat
  mengerat, lalu ia melangkah SATU langkah tenang masuk ke ruangan (Nara
  melangkah setengah langkah mengikut di sisinya), berhenti tertahan
  menghadap meja. Nara beku selama baris, mulut tertutup rapat.
- **Dialogue (naskah persis):** BU LASTRI: "Sudah, Sayang. Kita masuk saja."
- **Lip-sync lock:** only Bu Lastri's mouth moves while speaking; the other
  characters keep their mouths closed and still.
- **Ending state:** Lastri + Nara satu langkah di dalam ruangan, Lastri
  menatap meja pendaftaran dengan tenang — gambar penutup cold open.
  (Kartu "TIGA HARI SEBELUMNYA" ditambah saat editing, BUKAN di klip.)
- **QC criteria:** Gerbang diff + set identik + kamera statis; whisper =
  baris Lastri persis (dua kalimat, satu penutur); mulut Lastri
  terdokumentasi terbuka di tengah KEDUA kalimat (crop rapat); ekspresi
  datar tenang (tanpa air mata); genggaman koper + langkah masuk terjadi
  SETELAH baris; waspada FADE paksa penutup segmen — terima hanya via trim
  terdokumentasi; frame terakhir terang bila tanpa fade. Maks 3 percobaan.

---

---

## HASIL PRODUKSI — SESI 1 (2026-11-30 pagi Kuching): K1 TERPASANG; K2 GAGAL 3× (maks percobaan) — BERHENTI BERSIH DI K2

**Status: 1/6 klip terpasang. Anggaran sesi terpakai 5/6 generate (K1 ×2, K2 ×3)
— berhenti BUKAN karena 429 kuota, melainkan K2 mencapai maks 3 percobaan
terkunci dan sisa 1 generate tidak cukup (serta tidak sah) untuk percobaan
ke-4 maupun menyelesaikan K3–K6. `Seg1-FULL.mp4` BELUM dirakit. Titik lanjut
persis di bagian akhir catatan ini.**

### K1 (JANGKAR) — try1 DITOLAK, try2 TERPASANG

- **try1 (`work/Seg1K1-try1.mp4`, snapshot `e80a10f8…:zot0cx`) — DITOLAK
  (duplikasi tokoh):** model menggandakan PETUGAS — dua perempuan berseragam
  biru muda (satu di belakang meja, satu lagi di posisi pengunjung memegang
  pena di atas formulir, dan mulut duplikat itulah yang terbuka di tengah
  baris [3,50–7,08]); Vania benar tetapi terdesak ke tepi kanan. Whisper isi
  PERSIS, satu segmen. Kelas penolakan: duplikasi/substitusi tokoh pada klip
  jangkar (preseden Seg10K4 EP04) — jangkar cacat meracuni seluruh rantai.
- **try2 (`work/Seg1K1-try2.mp4` → TERPASANG sebagai `ep5/Seg1K1.mp4`, 10,00
  dtk, 1280×720 24 fps, snapshot `cd4dde1b-00ed-41a1-ae10-e5b581db0ec2:zsy2cg`)
  — LOLOS PENUH dengan prompt diperkeras (hitung eksplisit "EXACTLY TWO
  people", petugas = satu-satunya berseragam, Vania ditegaskan pengunjung
  BUKAN staf):** tepat dua orang; petugas duduk di belakang meja kiri-tengah
  tiga-perempat; Vania latar depan kanan punggung tiga-perempat — cocok
  frame emas EP04 (sanggul tinggi + scrunchie krem, blazer krem, liontin
  emas kecil). **Geografi kunci TERKUNCI dari frame ini** (frame kunci:
  `work/K1-t2-f3.png`): meja ek muda melintang tengah; kursi kosong
  pengunjung dengan JAKET PRIA abu tergantung di sandarannya terbaca jelas
  di tengah latar depan; kursi pengunjung kedua kosong di kiri depan;
  formulir + pena + tumpukan formulir di atas meja; tanaman pot kecil di
  sudut kiri meja; PINTU kaca terbuka di dinding belakang-KIRI dengan
  koridor terang di baliknya; deretan kursi tunggu cokelat di dinding kanan
  di bawah jendela besar berdaylight; poster-poster dinding + kalender
  (teks ter-render = kelas artefak tercatat, termasuk bocoran kata "VANIA"
  pada poster tepi kiri — tidak diandalkan cerita); pemadam api merah di
  dinding kanan. **Whisper PERSIS satu penutur [3,69–7,59]** "Kalau ibu
  meninggal di sini, keluarga tidak perlu dikabari." **Lip-sync
  terdokumentasi:** crop rapat petugas f120 (5,0 dtk) mulut TERBUKA di
  tengah baris, f144 (6,0 dtk) masih terbuka; wajah terangkat tiga-perempat
  selama baris; Vania diam membelakangi, mulut tertutup. Kamera statis total
  (komposisi f0/f120/f239 identik); tanpa subtitle terbakar; tanpa fade.
  Catatan: baris datang di 3,69 dtk (bukan 0–2) — mode generate segar, bukan
  resume; visibilitas mulut tetap lolos sehingga bukan cacat.
- **Keadaan akhir AKTUAL K1 (state-in wajib K2):** petugas menunduk menatap
  formulir, pena dipegang dua tangan di atas kertas; Vania latar depan
  kanan, kepala sedikit tertunduk, mata terpejam, diam. Frame jangkar:
  `work/K1-flast.png` (frame 239, resolusi penuh).

### K2 (RANTAI dari K1) — 3× DITOLAK, pola kegagalan berbeda tiap percobaan

Semua percobaan digenerate dari start-frame `work/K1-flast.png` + resume
snapshot K1 (`…:zsy2cg`, hidup di ketiga percobaan). **Gerbang sambungan
K1→K2 LOLOS di ketiga percobaan** (diff frame-0: try1 3,18/255 · try2
3,64/255 · try3 3,51/255; 2,0–2,8% piksel >10 — kelas noise re-render di
atas pita ±2 tetapi terverifikasi visual: komposisi/pose/set frame 0
identik dengan frame akhir K1; bukti `work/ST-K1K2-try3.jpg`). Kegagalan
selalu DI DALAM klip:

- **try1 (`work/Seg1K2-try1.mp4`, snapshot `…:stxs3g`) — DITOLAK (desain
  push-in versi pertama):** whisper persis [6,19–7,89] ("Bufania" =
  artefak normalisasi nama model small, kelas preseden). Push-in yang
  dirancang melesat menjadi CLOSE-UP profil Vania: pada jendela baris
  petugas (6,19–7,89) petugas praktis KELUAR frame dan bibir Vania
  (non-penutur) terbaca terbuka di f180 — atribusi mulut gugur + G1
  dalam-klip gugur (kamera "pindah tempat" melampaui satu gerakan
  termotivasi). Vania juga sudah memegang pena (beat K3 termakan).
- **try2 (`work/Seg1K2-try2.mp4`, snapshot `…:c1fsm8`) — DITOLAK (desain
  direvisi: kamera STATIS total):** gerbang + set + kamera statis LOLOS;
  whisper persis [6,70–8,40]. GAGAL LIP-SYNC dengan bukti crop dua arah:
  mulut PETUGAS TERTUTUP di f168/f180/f192 (seluruh jendela barisnya),
  sementara mulut VANIA TERBUKA jelas di f180 (7,5 dtk, tengah baris
  "tangan/di") — inversi atribusi penuh, kelas penolakan Seg7K2-try2 EP04.
  Cacat pendamping: formulir yang digeser tampak sudah memuat coretan
  mirip tanda tangan (beat K3 terancam termakan).
- **try3 (`work/Seg1K2-try3.mp4`, snapshot `…:60kdkc`) — DITOLAK (desain
  direvisi lagi: UCAP DULU baru geser + kepala Vania dikunci tertunduk):
  LIP-SYNC LOLOS PENUH** — baris datang lebih awal [3,06–4,90]; crop
  petugas f84 (3,5 dtk) mulut TERBUKA LEBAR di tengah baris, f108 (4,5 dtk)
  masih terbuka; crop Vania f84/f108 mulut TERTUTUP rapat dalam profil.
  Geseran formulir di atas meja yang sama terealisasi BENAR sampai ±f180
  (7,5 dtk): petugas menggeser, tangan Vania menerima di tepi dekat meja
  yang sama. **GAGAL G2 dalam-klip di ekor:** mulai ±f190–f204 muncul MEJA
  KEDUA di latar depan — formulir + pena berakhir di atas meja baru di
  depan Vania (f204/f228/f239 terverifikasi), perabot baru yang mengubah
  tata letak set (kelas penolakan Seg10K4-try8 EP04: perabot rekaan).
  Trim untuk menyelamatkannya butuh ±50 frame — jauh di luar kelas trim
  terdokumentasi (16–19 frame ekor fade / titik pose) dan pada dasarnya
  menyembunyikan kegagalan gerbang → TIDAK dilakukan.
- **Pelajaran yang terbukti dari tiga percobaan ini (untuk titik lanjut):**
  (1) urutan UCAP-DULU-baru-aksi + kunci kepala non-penutur MEMECAHKAN
  inversi mulut K2 (try3) — pertahankan persis; (2) transfer objek
  lintas-meja adalah titik rawan: model dua kali "menyelesaikan" beat
  formulir dengan cara terlarang (pena terambil dini di try1; meja baru di
  try3) — serang dengan kunci satu-meja eksplisit atau hilangkan geseran
  sama sekali (lihat titik lanjut).

### TITIK LANJUT PERSIS (sesi berikutnya)

1. **K2 ulang dari K1:** start-frame `work/K1-flast.png` + resume snapshot
   K1 `cd4dde1b-00ed-41a1-ae10-e5b581db0ec2:zsy2cg` (bila sudah invalid:
   start-frame saja, catat). Pertahankan dari try3: kamera statis total;
   petugas UCAP DULU (wajah terangkat, bibir bergerak terlihat) BARU
   menggeser; Vania kepala tertunduk/profil dengan bibir terkatup rapat
   sepanjang klip. TAMBAHKAN kunci satu-meja eksplisit: "there is only ONE
   desk in the room; the form slides across the surface of that same desk
   and comes to rest on the near edge of that same desk in front of Vania;
   no second table or desk exists or appears anywhere, including the
   foreground; Vania remains standing at the same desk for the entire
   clip; the final held frame is at that same desk." **Alternatif bila
   geseran tetap melahirkan perabot:** hapus geseran — petugas MEMUTAR
   formulir di sisinya sendiri dan menunjuk baris tanda tangan; beat
   tangan/pena Vania dipindah utuh ke K3 (amendemen desain, dialog tidak
   berubah; esensi beat K2 = instruksi "Tanda tangan di sini, Bu Vania." +
   formulir disodorkan).
2. Setelah K2 lolos: state-out AKTUALnya menjadi state-in K3 (desain §19 K3
   di atas menyesuaikan: bila framing tetap framing K1, lirikan Vania ke
   kursi kosong di kiri frame tetap berlaku; mulutnya harus terlihat profil
   saat gumaman 0–2 dtk).
3. Lanjutkan rantai K3 → K4 → K5 → K6 persis desain §19 di atas (K4
   dolly-out pengungkapan Lastri + Nara; K5 bisikan Nara; K6 penutup —
   waspada fade paksa, trim terdokumentasi saja).
4. Rakit `ep5/Seg1-FULL.mp4` (potongan lurus; normalisasi audio 48 kHz per
   klip sebelum concat) + bukti sambungan ST-K1K2 … ST-K5K6 di `work/`.

---

## SESI 2 (2026-11-30 pagi Kuching) — K2 try4 DITOLAK → AMENDEMEN DESAIN DIAKTIFKAN

### K2 try4 (`work/Seg1K2-try4.mp4`, snapshot `cd4dde1b…:m8hzry`, resume K1
hidup) — DITOLAK (kegagalan GANDA)
Prompt = elemen pemenang try3 (statis total; ucap-dulu-baru-geser; kepala
Vania tertunduk terkunci) + kunci satu-meja eksplisit persis titik lanjut
sesi 1. Gerbang frame-0 LOLOS (diff 3,08/255; 1,93% >10 — kelas sama dengan
sesi 1, verifikasi visual identik). Whisper isi PERSIS satu penutur
[7,79–9,25] ("Bufania" = artefak normalisasi nama, kelas preseden). TETAPI:
- **G2 dalam-klip gugur lagi:** meja/kaki meja KEDUA di latar depan sudah
  ada sejak ±f180 — formulir + pena berakhir di atas permukaan rekaan di
  depan Vania (f180/f239 terverifikasi). Kunci satu-meja eksplisit TIDAK
  menahan model. Kelas penolakan sama dengan try3.
- **Lip-sync INVERSE penuh (baru di percobaan ini):** baris bermigrasi ke
  ekor klip [7,79–9,25]; crop f210 (8,75 dtk, tengah baris): mulut PETUGAS
  TERTUTUP, mulut VANIA TERBUKA jelas dalam profil. Urutan ucap-dulu runtuh
  begitu digabung aksi geser di percobaan ini. Kelas penolakan Seg7K2-try2
  EP04.
Kesimpulan diagnosis: mekanisme GESER lintas-meja adalah sumber kegagalan
itu sendiri — terbukti melahirkan perabot 2× (try3, try4) dan kini juga
meruntuhkan urutan ucap. Sesuai Langkah 1b brief sesi 2 (ambang "geseran
tetap melahirkan perabot setelah 2 percobaan" terpenuhi lintas sesi:
try3 + try4), AMENDEMEN DESAIN diaktifkan. Dialog TIDAK berubah.

### AMENDEMEN DESAIN §19 — K2 (revisi, menggantikan desain geser di atas)
- Kamera statis total, komposisi warisan K1-flast, TANPA transfer objek
  apa pun: formulir TIDAK PERNAH meninggalkan sisi petugas.
- Blocking: petugas UCAP DULU — wajah terangkat tiga-perempat, bibir
  bergerak terlihat, pena di tangan di atas formulir di SISINYA SENDIRI.
  SETELAH baris selesai: ia MEMUTAR formulir sedikit di sisinya sendiri
  (putaran kecil kertas di depan dirinya) dan menunjuk baris tanda tangan
  dengan penanya — tetap di sisinya. Vania: kepala tertunduk profil, mata
  ke bawah, bibir tertutup rapat SEPANJANG klip; tangannya diam (beat
  tangan/pena PINDAH UTUH ke K3).
- State-out amendemen: formulir terputar di sisi petugas, pena petugas
  menunjuk baris tanda tangan; Vania tertunduk diam.
- QC sama: gerbang frame-0; set identik tanpa perabot baru sampai frame
  terakhir; whisper persis; crop dua arah (petugas terbuka di jendela
  baris / Vania tertutup rapat).

### AMENDEMEN DESAIN §19 — K3 (konsekuensi: beat tangan/pena pindah ke sini)
- Membuka dari state-out AKTUAL K2-amendemen (framing warisan K1: Vania
  latar depan kanan profil tiga-perempat; formulir di sisi petugas).
- Urutan beat direvisi (prinsip ucap-dulu dipertahankan): (1) detik
  pertama Vania MENENGOK ke kiri-bawah ke arah kursi kosong + jaket
  (profil memperdalam, mulut TERLIHAT) dan menggumamkan barisnya sambil
  menatap kursi itu — wajah TIDAK di atas kertas selama baris; (2) SETELAH
  baris selesai: tangan Vania menjangkau tepi dekat meja, mengambil pena
  yang tergeletak di samping formulir, mencondongkan badan di atas meja
  dan menandatangani formulir DI TEMPATNYA di meja yang sama (NOL
  perpindahan kertas), lalu meletakkan pena di samping formulir dan tegak
  kembali menatap kertas tertandatangani itu. Petugas BEKU sepanjang klip,
  mulut tertutup rapat.
- State-out: formulir TERTANDATANGANI di atas meja (sisi petugas/tengah
  meja), pena tergeletak di sampingnya; Vania tegak menatapnya; petugas
  diam. QC lain sama dengan desain K3 semula.

### AMENDEMEN DESAIN #2 — K3 MENJADI ANGKOR CUT-IN (SCENECUT berlabel)
Diputuskan sesi 2 setelah try1 + try2 K3 (lihat vonis di bawah): SETIAP
staging yang mengharuskan formulir berakhir di depan Vania (geser, tarik,
condong menandatangani di tempat) membuat model menata ulang shot —
kamera bergeser/melebar + formulir & pena TERDUPLIKASI (pola sama dengan
kegagalan geser K2). Fase dialog K3 sendiri LOLOS BERSIH di kedua
percobaan (whisper persis, atribusi benar, kamera statis, satu formulir)
— yang runtuh selalu fase tanda tangan. Maka: K3 = klip ANGKOR SEGAR
dengan framing medium-close tiga-perempat Vania di tepi dekat meja,
formulir + pena SUDAH tergeletak di depannya di atas meja yang sama
(konsisten dengan instruksi petugas di K2), petugas diam di latar
belakang meja, kursi kosong + jaket terbaca di tepi kiri latar (target
lirikan). Potongan K2→K3 menjadi SCENECUT berlabel (cut-in penekanan ke
momen tanda tangan — preseden SCENECUT dalam-segmen EP04: Seg5, Seg8,
Seg10K5). Dialog & isi beat TIDAK berubah: lirikan ke kursi kosong →
gumaman (mulut terlihat) → tanda tangan cepat SETELAH baris → pena
diletakkan → menatap formulir. Konsekuensi K4: dolly-out K4 kini membuka
dari framing cut-in K3 ini dan melebar ke tableau pintu — gerakan yang
sama dengan desain semula, state-in K4 menyesuaikan framing baru.
Prinsip "satu adegan kontinu" segmen dipertahankan lewat geografi &
waktu yang sama; yang dikorbankan hanya ketiadaan potongan di K2→K3.

### SISA KEKURANGAN JUJUR (sesi ini)

1. Segmen BARU 1/6 terpasang; K2 adalah satu-satunya penghalang (3 mode
   kegagalan berbeda terdiagnosis; tidak ada kandidat K2 yang dipasang
   setengah hati).
2. Teks ter-render pada poster/kalender dinding di K1 (termasuk bocoran
   kata "VANIA" di poster tepi kiri) — kelas artefak teks terkunci;
   geografi kunci mewarisinya apa adanya.
3. Baris K1 datang di 3,69 dtk (mode segar) — bukan cacat, tercatat agar
   sesi lanjut tidak mengira pola 0–2 dtk berlaku untuk klip pembuka segar.
4. Diff sambungan K1→K2 di ketiga percobaan (3,18–3,64) berada di atas
   pita target ±2/255 — lolos hanya via verifikasi visual penuh frame 0;
   kelas yang sama pernah diterima di EP04 (11,31/12,46) dengan syarat
   yang sama.

---

## HASIL PRODUKSI — SESI 2 (2026-11-30 pagi Kuching): K2 TERPASANG (try6); K3 GAGAL 3× — BERHENTI BERSIH DI K3

**Status: 2/6 klip terpasang (K1, K2). Anggaran sesi terpakai PENUH 6/6
generate (K2 ×3, K3 ×3) — berhenti karena anggaran habis, BUKAN 429.
`Seg1-FULL.mp4` BELUM dirakit (mustahil tanpa K3–K6). Titik lanjut persis
di akhir bagian ini.**

### K2 — try4 DITOLAK, try5 DITOLAK, try6 TERPASANG

- **try4 (`work/Seg1K2-try4.mp4`, snapshot `cd4dde1b…:m8hzry`; prompt =
  pemenang try3 + kunci satu-meja eksplisit titik lanjut sesi 1) —
  DITOLAK (kegagalan ganda):** gerbang frame-0 lolos (diff 3,08/255;
  1,93% >10); whisper persis [7,79–9,25] ("Bufania" = artefak nama).
  G2 gugur lagi: meja kedua di latar depan sudah ada sejak ±f180,
  formulir + pena berakhir di permukaan rekaan di depan Vania (f180/f239)
  — kunci satu-meja TIDAK menahan model. PLUS inversi lip-sync penuh:
  baris bermigrasi ke ekor; crop f210 (8,75 dtk, tengah baris) mulut
  petugas TERTUTUP, mulut Vania TERBUKA jelas. → AMENDEMEN DESAIN
  diaktifkan (geseran dihapus; lihat bagian amendemen di atas — ambang
  Langkah 1b terpenuhi lintas sesi: perabot lahir di try3 + try4).
- **try5 (`work/Seg1K2-try5.mp4`, snapshot `…:36aswh`; desain amendemen:
  petugas memutar formulir di sisinya + menunjuk baris tanda tangan) —
  DITOLAK (inversi lip-sync):** gerbang lolos (diff 3,38); SET BERSIH
  PENUH — tanpa meja kedua, formulir tetap di sisi petugas sampai f239
  (amendemen MEMECAHKAN masalah perabot). Whisper persis [6,64–8,36]
  ("buvanya" = artefak normalisasi nama model small). TETAPI crop dua
  arah di jendela baris: petugas menunduk ke formulir, mulut tertutup
  (f168 + f192), sementara mulut Vania terbaca terbuka dalam profil di
  kedua frame — inversi ketiga (pola try2). Baris yang datang TERLAMBAT
  (≥6,6 dtk) berkorelasi dengan inversi di rantai ini.
- **try6 (`work/Seg1K2-try6.mp4` → TERPASANG sebagai `ep5/Seg1K2.mp4`,
  10,00 dtk, snapshot `cd4dde1b…:0mymre`) — LOLOS dengan 2 cacat
  tercatat:** kunci baru yang memecahkan inversi: petugas mengangkat
  kepala & berucap SEGERA di awal (pena dipegang terangkat, tidak
  menulis, tidak menunduk selama baris) + Vania menunduk lebih dalam,
  bibir ditekan jadi satu garis tipis. Hasil: baris datang AWAL
  [2,96–4,52] (pola try3); crop petugas f84 mulut TERBUKA, f108 TERBUKA
  LEBAR — penutur terdokumentasi di dua frame tengah baris; gerbang
  frame-0 diff 3,27/255 (2,07% >10, kelas diterima, verifikasi visual
  identik; bukti `work/ST-K1K2.jpg`); set bersih sepanjang klip (desain
  amendemen dipertahankan: formulir tidak pernah meninggalkan sisi
  petugas; tanpa perabot baru); kamera statis; tanpa subtitle terbakar;
  tanpa fade. **Cacat tercatat:** (1) bibir Vania terbaca SEDIKIT
  terpisah pada crop f84/f108 di jendela baris petugas — kelas cacat
  reaksi non-penutur yang diterima-tercatat di EP04 (Seg5K6/Seg9K4/
  Seg9K5/Seg10K5): penutur asli terdokumentasi terbuka di kedua frame,
  satu suara terbukti whisper; BUKAN kelas tertukar penuh (pada
  try2/4/5 mulut petugas tertutup di SEMUA frame tengah baris). K2 =
  kandidat regen pertama segmen ini bila kelas ini dinilai terlalu
  berat (konsekuensi: K3+ wajib dirantai ulang dari frame akhirnya).
  (2) Di ekor klip pena petugas menempel di formulir saat menunjuk —
  coretan mirip tanda tangan tampak di area tanda tangan formulir
  (kelas cacat pendamping try2 sesi 1); beat tanda tangan Vania di K3
  tetap utuh karena aksi menandatanganinya sendiri yang terbaca.
  **State-out AKTUAL K2:** petugas menunduk menatap formulir, pena di
  tangannya menempel di atas formulir di sisinya; Vania latar depan
  kanan tertunduk diam. Frame rantai: `work/K2-flast.png`.

### K3 — 3× DITOLAK (maks percobaan sesi ini); pola kegagalan terdiagnosis tajam

Fase DIALOG terbukti LOLOS BERSIH di try1 & try2 (rantai dari
K2-flast): whisper PERSIS dua kalimat urut satu penutur, datang awal
(try1 [0,85–2,45]+[3,67–5,51]; try2 [0,75–2,27]+[3,49–5,33]); atribusi
benar (Vania terdokumentasi menggumam, petugas tertutup); kamera statis;
SATU formulir. Yang runtuh SELALU fase tanda tangan setelah baris:

- **try1 (`work/Seg1K3-try1.mp4`, snapshot `…:vjyb1c`; desain amendemen:
  tanda tangan di tempat, nol perpindahan kertas) — DITOLAK:** gerbang
  diff 3,74 lolos; fase dialog bersih s.d. f108. Pada fase tanda tangan
  (±5,5–6,0 dtk) model menata ulang shot: kamera melebar/bergeser
  (kursi jaket keluar frame, jam koridor muncul), formulir KEDUA yang
  sudah tertandatangani muncul di depan Vania + pena kedua di tengah
  meja (f144/f239). G1 dalam-klip + duplikasi properti pusat.
- **try2 (`work/Seg1K3-try2.mp4`, snapshot `…:sb92lj`; Vania MENARIK
  formulir yang sama ke tepi dekat + kunci satu-formulir/satu-pena +
  kunci kursi jaket tetap di frame) — DITOLAK:** gerbang diff 3,30;
  whisper persis. Fase tanda tangan menata ulang lagi: framing berubah
  jadi angle lebih rapat berbeda, Vania menandatangani formulir di
  depannya sementara formulir petugas (bercoretan) tetap di sisi
  petugas + pena berlipat (f192/f239). Kunci eksplisit tidak menahan.
- **try3 (`work/Seg1K3-try3.mp4`, snapshot `7745c5b3…:w4am3p`; AMENDEMEN
  #2: jangkar segar cut-in medium-close) — DITOLAK (gerbang jangkar):**
  whisper PERSIS ([0,34–1,80]+[2,54–4,30]). Visual gugur di banyak
  titik: rambut Vania TERGERAI ke bahu di f0 (bukan sanggul tinggi +
  scrunchie krem; baru terbaca sanggul di f239 — identitas tidak stabil
  dalam klip), wajah frontal menatap kamera (bukan profil
  tiga-perempat), liontin berbentuk bintang; geografi ditafsir ulang
  (meja diagonal, konter belakang berkomputer — bukan geografi terkunci
  K1); petugas AKTIF menulis di formulirnya sendiri di f239 (tidak
  beku; formulir + pena ganda lagi). Jangkar segar tanpa referensi
  gambar kunci terlalu bebas untuk segmen ini.

**Diagnosis K3 (untuk titik lanjut):** model menolak menyelesaikan aksi
menandatangani-menyeberangi-meja di dalam framing lebar warisan — ia
selalu "memperbaiki" staging dengan menggeser kamera dan/atau
menduplikasi formulir ke depan penandatangan. Fase dialog rantai tidak
pernah gagal. Dua jalur lanjut yang masuk akal (urut preferensi sesi
ini): (A) ELIPSIS TANDA TANGAN — rantai dari K2-flast, fase dialog
persis try1/try2, fase sesudah baris DIPOTONG dari aksi selesai: Vania
mengambil pena dan mencondongkan badan, klip BERAKHIR pada pena yang
baru menyentuh baris tanda tangan (goresan tidak selesai di dalam
klip); K4 membuka dengan keadaan formulir sudah tertandatangani lewat
sentuhan akhir tangan yang terangkat di detik pertama dolly-out.
(B) CUT-IN dengan REFERENSI GAMBAR — ulangi jangkar cut-in try3 tetapi
WAJIB memakai frame kunci `work/K1-t2-f3.png` (atau K2-flast) sebagai
referensi visual + kunci rambut eksplisit ("high bun with cream
scrunchie, hair NEVER worn down or loose") + petugas dibekukan tanpa
formulirnya sendiri (satu formulir total, di depan Vania).

### TITIK LANJUT PERSIS (sesi berikutnya)

1. K3 try4 = jalur (A) elipsis dari `work/K2-flast.png` + resume
   snapshot K2 `cd4dde1b-00ed-41a1-ae10-e5b581db0ec2:0mymre` (bila
   invalid: start-frame saja, catat). Fase dialog = prompt try1/try2
   yang terbukti (lirikan kursi kosong detik pertama + gumaman dua
   kalimat, wajah tidak di atas kertas). Fase akhir: setelah baris,
   Vania mengambil pena dari samping formulir, mencondongkan badan di
   atas meja yang sama, dan klip berakhir saat pena MENYENTUH baris
   tanda tangan — larang eksplisit: menandatangani sampai selesai,
   kamera bergerak, formulir kedua, pena kedua. QC sama (gerbang,
   whisper, crop dua arah, set identik, kursi jaket tetap di frame).
2. Bila (A) lolos: state-out aktualnya = state-in K4; desain §19 K4
   (dolly-out pengungkapan) menyesuaikan: detik pertama K4 tangan Vania
   terangkat dari formulir yang kini tertandatangani, lalu dolly-out
   berjalan persis desain. Bila (A) gagal: jalur (B) cut-in
   berreferensi (lihat diagnosis).
3. Lanjutkan K4 → K5 → K6 persis desain §19 (K5 bisikan Nara — kunci
   rambut dua kuncir + dua ikat kuning terbukti via crop; K6 penutup —
   waspada fade paksa, trim terdokumentasi saja).
4. Rakit `ep5/Seg1-FULL.mp4` (potongan lurus; normalisasi audio 48 kHz
   per klip sebelum concat) + bukti sambungan ST-K2K3 … ST-K5K6 di
   `work/` (ST-K1K2 sudah ada: `work/ST-K1K2.jpg`).

### SISA KEKURANGAN JUJUR (sesi 2)

1. Segmen di 2/6 terpasang; K3 adalah satu-satunya penghalang dan sudah
   memakan 6 percobaan lintas dua sesi untuk dua klip (K2: 6, K3: 3) —
   klip meja pendaftaran ini terbukti paling bermusuhan dengan staging
   kertas dalam serial ini.
2. K2 terpasang membawa 2 cacat tercatat (bibir Vania sedikit terpisah
   kelas reaksi di jendela baris petugas; coretan mirip tanda tangan
   dari pena petugas yang menunjuk) — keduanya terdokumentasi terbuka
   di vonis try6 di atas, bukan disembunyikan.
3. "buvanya"/"Bufania" pada transkrip whisper K2 = artefak normalisasi
   nama model small atas "Bu Vania" (konsisten 4 percobaan; struktur
   kata + satu penutur terverifikasi) — isi dinilai persis kelas
   preseden EP04.
4. Diff sambungan rantai segmen ini menetap di kelas 3,08–3,74/255
   (di atas pita target ±2) — lolos hanya via verifikasi visual penuh
   frame 0, konsisten dengan preseden penerimaan EP04.

---

## HASIL PRODUKSI — SESI 3 (2026-11-30 pagi Kuching): K3 GAGAL 3× LAGI (try4 elipsis, try5 elipsis diperkeras, try6 cut-in berreferensi) — BERHENTI BERSIH DI K3

**Status: tetap 2/6 klip terpasang (K1, K2). Anggaran sesi terpakai 3/6
generate (semua untuk K3: try4, try5, try6) — berhenti karena K3 mencapai
maks 3 percobaan sesi ini; sisa anggaran TIDAK dapat dipakai karena K4
wajib dirantai dari state-out aktual K3. `Seg1-FULL.mp4` BELUM dirakit.
Total percobaan K3 lintas sesi: 6 (sesi 2: try1–3; sesi 3: try4–6).**

### K3 try4 (`work/Seg1K3-try4.mp4`, snapshot `cd4dde1b…:0b69e7`; JALUR
ELIPSIS sesuai titik lanjut sesi 2) — DITOLAK
Rantai dari `work/K2-flast.png` + resume snapshot K2 `…:0mymre` (hidup).
Fase dialog = prompt try1/try2 yang terbukti; fase akhir diganti elipsis:
petugas meletakkan pena di samping formulir setelah baris, Vania mengambil
pena, mencondongkan badan, klip berakhir tepat saat ujung pena menyentuh
baris tanda tangan; larangan eksplisit: tanda tangan selesai, gerakan
kamera, formulir kedua, pena kedua.
- Gerbang frame-0 LOLOS: diff 3,32/255 (1,76% >10) — kelas rantai segmen
  ini; verifikasi visual f0 identik K2-flast.
- Whisper PERSIS dua kalimat urut satu penutur, datang awal:
  [1,36–2,90] "Ini cuma formalitas." + [4,26–6,04] "Yang penting ibu
  dirawat baik." Lip-sync bersih: f36 (1,5 dtk) mulut Vania TERBUKA dalam
  profil di tengah kalimat 1; petugas tertunduk mulut tertutup.
- Fase akhir RUNTUH dengan pola yang sama persis dengan try1/try2: di
  f144 (6,0 dtk) framing masih warisan dan baris baru selesai, tetapi
  antara f144–f192 kamera MELEBAR/BERGESER ke angle medium-close baru;
  di f192 formulir baru muncul di depan Vania SUDAH bercoretan tanda
  tangan + pena kedua tergeletak di meja; di f239 Vania AKTIF menulis
  tanda tangan pada formulir di depannya sementara petugas juga memegang
  pena di atas formulirnya sendiri. Elipsis tidak menahan model: begitu
  tangan Vania bergerak mengambil pena, model menata ulang shot dan
  MENYELESAIKAN tanda tangan di dalam klip.

### K3 try5 (`work/Seg1K3-try5.mp4`, snapshot `cd4dde1b…:lii6gy`; elipsis
DIPERKERAS) — DITOLAK (percobaan TERDEKAT sejauh ini)
Perubahan dari try4: kunci identitas framing eksplisit ("final frame has
EXACTLY the same framing/composition as the first frame; Vania never
leans, never bends, never grows larger in frame — only her arm extends");
petugas dibekukan lebih keras (kepala tertunduk sepanjang klip, tidak
pernah menengadah; hanya dua gerakan kecil setelah baris: meletakkan pena
+ memutar formulir sedikit di sisinya — gerakan yang terbukti lolos di
K2 try6); dua detik terakhir diminta membeku total pada sentuhan pena.
- Gerbang frame-0 LOLOS: diff 3,43/255 (1,91% >10); f0 identik visual.
- Whisper PERSIS, datang awal: [1,01–2,65] + [3,61–5,53]. Lip-sync
  bersih: f36 mulut Vania terbuka di tengah kalimat 1; petugas tertunduk
  mulut tertutup di semua frame sampel (f36/f192/f216/f239).
- **KUNCI KAMERA/FRAMING BERTAHAN PENUH untuk pertama kalinya** —
  komposisi f0 = f239 identik; set identik sepanjang klip; TANPA
  reframe, TANPA meja kedua, TANPA formulir duplikat. Fase dialog +
  fase pasca-baris bersih sampai ±f200 (8,33 dtk): crop formulir f200
  menunjukkan tangan Vania baru menggenggam pena yang tergeletak,
  formulir MASIH KOSONG, satu pena.
- **Kontaminasi ekor mulai ±f204–208:** crop f208 coretan pertama sudah
  muncul di tepi bawah formulir + genggaman menulis terbentuk; f220
  tanda tangan terbaca jelas; f224 DUA pena di atas formulir (tangan
  petugas ikut memegang pena); f239 dua coretan tanda tangan di
  formulir, Vania memegang pena di sisinya, petugas memegang pena lagi.
  Dua larangan eksplisit elipsis gugur di ±1,7 detik terakhir (tanda
  tangan terlihat selesai + pena kedua).
- Trim penyelamatan: titik bersih terakhir ±f203 → memotong 36 frame,
  JAUH di luar kelas trim terdokumentasi (16–19 frame ekor fade / titik
  pose). Menolak mengulang preseden sesi 1 (penolakan trim ±50 frame
  K2 try3): trim sebesar itu menyembunyikan kegagalan fase, bukan
  memotong artefak ekor. → DITOLAK, dengan catatan ini adalah kandidat
  terkuat bila induk/user memutuskan menerima trim diperluas secara
  eksplisit (lihat opsi B titik lanjut).

### K3 try6 (`work/Seg1K3-try6.mp4`, snapshot BARU `5e62f359…:v6cm8o`;
JALUR B — cut-in berreferensi, Amendemen #2) — DITOLAK
Jangkar segar TANPA resume; gambar referensi `work/K1-t2-f3.png` dilampirkan
+ kunci rambut eksplisit ("HIGH BUN WITH A CREAM SCRUNCHIE in every frame,
NEVER worn down, never loose") + petugas dibekukan TANPA formulir/pena
sendiri (tangan kosong di atas meja); desain: medium-close Vania di tepi
dekat meja, SATU formulir + SATU pena sudah tergeletak di depannya,
kursi kosong + jaket di tepi kiri latar.
- Whisper PERSIS: [1,65–3,25] + [4,71–6,63], satu penutur.
- **Kunci identitas KINI BERTAHAN (kemajuan nyata vs try3 sesi 2):**
  sanggul tinggi + scrunchie krem stabil di SEMUA frame sampel, profil
  tiga-perempat, tidak pernah frontal, liontin emas bulat. Referensi
  gambar + kunci rambut eksplisit MEMECAHKAN kegagalan gerbang jangkar
  try3.
- TETAPI desain framing tidak terwujud: f0 mereproduksi komposisi LEBAR
  gambar referensi (bukan medium-close yang dirancang) dengan petugas
  MEMEGANG pena di atas formulirnya sendiri — persis yang dilarang
  jalur B. Reframe ke medium-close terjadi DI DALAM klip sebelum f72:
  meja latar depan KEDUA direka, formulir di atasnya SUDAH bertanda
  tangan di f72, DUA pena tergeletak; di f144 Vania aktif menandatangani
  SAMBIL kalimat 2 masih berjalan (urutan ucap-dulu gugur) dengan pena
  kedua tergeletak di belakang tangannya; kursi kosong + jaket hilang
  dari frame di f239. Gugur di G1 dalam-klip + geografi/properti, BUKAN
  di identitas.

### DIAGNOSIS K3 YANG MENETAP (6 percobaan, 2 sesi)
1. Fase dialog rantai framing lebar lolos 5/5 (try1, try2, try4, try5 +
   pola K2): lirikan kursi kosong + gumaman dua kalimat tidak pernah
   gagal — whisper, atribusi, kamera statis, satu formulir selalu bersih.
2. Pemicu tunggal semua kegagalan = AKSI TANGAN+PENA menuju kertas di
   klip yang sama: model selalu "menyelesaikannya" dengan salah satu
   dari tiga cara terlarang — (a) reframe + duplikasi formulir/pena
   (try1/2/4), (b) menyelesaikan tanda tangan di ekor walau framing
   terkunci (try5, onset ±f204), (c) pada jangkar segar: menata shot
   dari komposisi referensi lalu reframe internal + meja depan rekaan
   (try6).
3. Kunci yang terbukti bekerja dan harus dipertahankan: rantai
   frame-awal + snapshot; framing dikunci eksplisit frame-awal=frame-
   akhir (try5); referensi gambar + kunci rambut eksplisit untuk
   jangkar segar (try6); baris datang awal + non-penutur tertunduk
   bibir terkatup.

### TITIK LANJUT PERSIS (sesi berikutnya — perlu keputusan induk untuk
### Amendemen #3 atau Opsi B)
K1 + K2 tetap terpasang; jangkar rantai tidak berubah (`work/K2-flast.png`
+ snapshot K2 `cd4dde1b-00ed-41a1-ae10-e5b581db0ec2:0mymre`).
- **OPSI A (DIREKOMENDASIKAN) — AMENDEMEN #3: ELIPSIS PENUH LINTAS
  POTONGAN.** K3 menjadi klip DIALOG SAJA: rantai dari K2 persis fase
  dialog try1/2/4/5 yang 5/5 lolos; setelah baris selesai Vania HANYA
  menahan tatapan ke formulir, tangannya mulai terangkat pelan dari
  sisinya — klip berakhir SEBELUM tangan menyentuh pena apa pun; NOL
  aksi pena di K3. Tanda tangan TIDAK PERNAH diperagakan di kamera:
  K4 membuka (desain §19 dolly-out) dengan state-in formulir SUDAH
  tertandatangani di atas meja dan tangan Vania terangkat meninggalkannya
  pada detik pertama — elipsis terjadi di potongan K3→K4, bentuk
  terkuat dari jalur yang sudah disetujui. Dialog & beat cerita tidak
  berubah; yang berubah hanya pembagian aksi antar klip.
- **OPSI B — terima try5 + trim diperluas 36 frame** (potong di ±f203,
  tepat pada pose tangan menggenggam pena di atas formulir kosong =
  akhir elipsis yang dirancang). Melampaui kelas trim terkunci
  (16–19 frame) → HANYA dengan keputusan eksplisit induk/user, dicatat
  terbuka sebagai pengecualian satu kali. Konsekuensi rantai: frame
  akhir try5-trim menjadi jangkar K4 (snapshot try5 `…:lii6gy`).
- **OPSI C — sisipan tangan saja (insert shot) di antara K3-dialog dan
  K4:** klip insert close-up tangan+formulir tanpa wajah untuk beat
  tanda tangan. Mengubah struktur segmen 6→7 klip; perlu persetujuan.
Setelah K3 lolos (opsi mana pun): K4 dolly-out pengungkapan (state-in
menyesuaikan opsi) → K5 bisikan Nara (formulasi rambut pemenang EP04:
belah tengah, DUA kuncir rendah ikat kuning di DEPAN bahu mengapit
wajah, badan tiga-perempat, terbukti via crop; Nara naik ke frame dalam
±1 dtk) → K6 penutup (waspada fade paksa; waspada relokasi tokoh duduk)
→ rakit `ep5/Seg1-FULL.mp4` (potongan lurus, normalisasi 48 kHz) + bukti
ST-K2K3 … ST-K5K6.

### SISA KEKURANGAN JUJUR (sesi 3)
1. Segmen masih 2/6 terpasang. K3 adalah penghalang tunggal dan kini
   klip paling banyak dicoba di serial ini (6 percobaan K3 + 6 percobaan
   K2 lintas sesi). Tidak ada kandidat setengah-lolos yang dipasang:
   try5 — kandidat terkuat — tetap ditolak sesuai kunci, menanti
   keputusan Opsi A/B/C di atas.
2. Dua cacat tercatat K2 (bibir Vania sedikit terpisah kelas reaksi di
   jendela baris petugas; coretan mirip tanda tangan dari pena petugas
   di area tanda tangan formulir) tetap berlaku apa adanya; cacat kedua
   justru menjelaskan mengapa formulir di frame awal K3 memang sudah
   bercoretan — Opsi A/B mewarisinya secara konsisten.
3. Diff rantai segmen ini menetap di kelas 3,08–3,74/255 (try4 3,32;
   try5 3,43) — di atas pita target ±2, lolos hanya via verifikasi
   visual penuh frame 0, konsisten preseden EP04.

---

## HASIL PRODUKSI — SESI 4 (2026-11-30 pagi Kuching): K3 TERPASANG (Amendemen #3, try7); K4 TERPASANG (amendemen statis, try3); K5 TERPASANG (try1, cacat tercatat); K6 GAGAL try1 — BERHENTI BERSIH DI K6 (5/6)

**Status: 5/6 klip terpasang (K1, K2, K3, K4, K5). Anggaran sesi terpakai
PENUH 6/6 generate (K3 ×1, K4 ×3, K5 ×1, K6 ×1) — berhenti karena
anggaran habis, BUKAN 429. `Seg1-FULL.mp4` BELUM dirakit (mustahil
tanpa K6). Keputusan induk sesi ini: OPSI A sesi 3 = AMENDEMEN #3
(elipsis penuh lintas potongan) dijalankan persis.**

### AMENDEMEN #3 — K3 MENJADI KLIP DIALOG SAJA (tercatat terbuka)
K3 tidak lagi memuat aksi pena apa pun: fase dialog persis staging yang
terbukti 5/5 (lirikan kursi kosong + gumaman dua kalimat, wajah tidak di
atas kertas, petugas tertunduk beku), lalu klip berakhir pada beat
tatapan Vania ke formulir. Tanda tangan tidak pernah diperagakan —
elipsis terjadi di potongan K3→K4 (K4 membuka dengan formulir yang
sudah bercoretan tanda tangan, konsisten dengan coretan pena petugas
yang tercatat di K2). Dialog & beat cerita TIDAK berubah; kelas
preseden: amendemen K2 sesi 2 + elipsis Seg10K4 EP04.

### K3 try7 (`work/Seg1K3-try7.mp4` → TERPASANG sebagai `ep5/Seg1K3.mp4`,
10,00 dtk, snapshot `cd4dde1b…:f0bwwz`) — LOLOS PENUH di percobaan
pertama Amendemen #3
Rantai dari `work/K2-flast.png` + resume snapshot K2 `…:0mymre` (hidup).
Larangan eksplisit baru: tangan Vania diam di sisi tubuh sepanjang klip
— tidak menjangkau pena, tidak menyentuh pena/formulir, tidak
mencondongkan badan, nol gerakan tanda tangan.
- Gerbang frame-0 LOLOS: diff 3,54/255 (2,17% >10) — kelas rantai
  segmen; verifikasi visual f0 identik K2-flast (bukti `work/ST-K2K3.jpg`).
- Whisper PERSIS dua kalimat urut satu penutur: [1,46–2,96] "Ini cuma
  formalitas." + [5,86–7,64] "Yang penting Ibu dirawat baik."
- Lip-sync dua arah TERDOKUMENTASI: crop Vania f60 mulut TERBUKA di
  tengah kalimat 1 (profil memperdalam menoleh ke kursi kosong —
  lirikan terbaca); crop f168 mulut TERBUKA di tengah kalimat 2;
  petugas tertunduk mulut tertutup rapat di kedua jendela (crop
  `work/K3-t7-crop-van-f60/f168.png`, `K3-t7-crop-off-f168.png`).
- Fase ekor BERSIH TOTAL (yang membunuh 6 percobaan sebelumnya):
  framing f0 = f239 identik; tangan Vania diam di sisinya di semua
  frame sampel (f144/f200/f239); TIDAK ada tanda tangan baru, formulir
  kedua, pena kedua, atau reframe. Tanpa subtitle terbakar; tanpa fade.
- Catatan ringan: petugas sempat mengangkat kepala menatap Vania di
  f144/f168 selama kalimat 2 — mulut tertutup rapat, pena diam; kelas
  reaksi non-penutur, bukan pelanggaran.
- **State-out AKTUAL K3:** Vania latar depan kanan tertunduk menatap
  formulir di meja; petugas menunduk, pena diam menempel di formulir
  bercoretan (warisan K2) di sisinya. Frame rantai: `work/K3-flast.png`.

### K4 — try1 DITOLAK (reframe), try2 DITOLAK (duplikasi masif),
### try3 TERPASANG dengan AMENDEMEN DESAIN (dolly-out → pengungkapan statis)
- **try1 (`work/Seg1K4-try1.mp4`, snapshot `…:jilckk`; desain §19 asli:
  angkatan tangan detik pertama + dolly-out) — DITOLAK:** gerbang lolos
  (3,49), whisper NOL segmen (benar untuk tanpa dialog), Lastri tunggal
  dan benar (kacamata di tali, koper, kerut dalam) — tetapi dolly-out
  TIDAK terjadi: model menata ulang shot ke angle lebih rapat dari
  posisi berbeda; Lastri + Nara tampil BESAR di samping meja (bukan
  kecil di ambang jauh), kursi kosong + jaket HILANG dari frame,
  sertifikat berbingkai baru muncul di dinding kanan atas. G1/G2
  dalam-klip gugur.
- **try2 (`work/Seg1K4-try2.mp4`, snapshot `…:cf29aj`; dolly-out PENDEK
  + kunci skala/geografi diperkeras) — DITOLAK (duplikasi masif):**
  gerbang 3,73. Di f239: DUA Bu Lastri (yang depan memakai KACAMATA DI
  WAJAH — pelanggaran kunci mutlak; yang belakang juga berkacamata di
  wajah) dan DUA Nara; sertifikat berbingkai muncul lagi; kursi jaket
  keluar frame. Whisper menangkap "Hmm." [0,30–1,04] pada klip tanpa
  dialog (mean volume intro −42,9 dB — kemungkinan artefak VAD atas
  piano sangat pelan; tidak diputuskan karena klip sudah gugur visual).
  Diagnosis: gerakan mundur kamera adalah pemicu penataan ulang +
  penggandaan tokoh pintu.
- **AMENDEMEN DESAIN K4 (tercatat terbuka):** dolly-out DIGANTI
  pengungkapan statis — kamera terkunci total pada framing warisan K3;
  Lastri + Nara terungkap diam di ambang pintu belakang-kiri yang
  memang sudah terlihat di framing itu, kecil di frame pada jarak
  sebenarnya. Beat & informasi identik dengan desain §19 (penonton
  melihat keduanya sudah mendengar semuanya); yang berubah hanya
  mekanik kamera. Kelas preseden: pelajaran Seg5K3 EP04 (jangan paksa
  reveal ke dalam shot terkunci) + Amendemen #2 K3 (SCENECUT berlabel).
- **try3 (`work/Seg1K4-try3.mp4` → TERPASANG sebagai `ep5/Seg1K4.mp4`,
  10,00 dtk, snapshot `cd4dde1b…:c3y8q4`) — LOLOS:** gerbang diff
  3,90/255 (2,68% >10; kelas rantai, verifikasi visual f0 identik;
  bukti `work/ST-K3K4.jpg`). Framing STATIS BERTAHAN PENUH f0 = f239
  (meja, kursi jaket di tengah, poster/kalender sama, tanpa perabot/
  dekor baru). Lastri TUNGGAL di ambang: sanggul + tusuk EMAS,
  kacamata HANYA di tali di dada, wajah sangat berkerut, kedua tangan
  menggenggam pegangan koper kecil, tidak menangis, mulut tertutup.
  Nara TUNGGAL di sisinya — crop `work/K4-t3-crop-nara-f239.png`
  MEMBUKTIKAN: belah tengah, DUA kuncir rendah, DUA ikat kuning (kiri
  + kanan kepala terbaca jelas), untaian di depan bahu mengapit wajah,
  dress kuning, tablet mainan dipeluk di dada, tiga-perempat, mulut
  tertutup. Petugas + Vania diam; whisper NOL segmen ucapan; tanpa
  subtitle terbakar; tanpa fade (f239 terang). Beat detik pertama
  (angkatan tangan Vania) terserap halus — Vania tegak diam di state
  akhir. **State-out AKTUAL K4:** tableau tertahan — Lastri + Nara di
  ambang pintu kiri, meja pendaftaran tengah-kanan, framing warisan
  K3. Frame rantai: `work/K4-flast.png`.

### K5 try1 (`work/Seg1K5-try1.mp4` → TERPASANG sebagai `ep5/Seg1K5.mp4`,
10,00 dtk, snapshot `cd4dde1b…:wce6gl`) — LOLOS dengan 3 cacat tercatat
Rantai dari `work/K4-flast.png` + resume snapshot K4 `…:c3y8q4`.
- Gerbang frame-0 LOLOS: diff 3,68/255 (2,70% >10); bukti
  `work/ST-K4K5.jpg`. Kamera statis mutlak; set identik; tanpa
  duplikasi; tanpa fade; tanpa subtitle terbakar.
- Whisper: [3,06–3,96] "Nek..." + [6,14–7,74] terbaca "Nek-Nek mau
  dibuang?" — kata kedua naskah "Nenek" terpecah dua segmen oleh model
  small atas bisikan tergetar (durasi 0,88 dtk untuk satu kata dua suku
  kata; struktur leksikal = naskah persis: Nek + Nenek + mau dibuang).
  Dinilai ISI LOLOS kelas artefak segmentasi model small (preseden
  ambiguitas EP04 Seg3K4); jeda antar-bagian ±2,2 dtk terbaca sebagai
  bisikan ketakutan yang terputus-putus — sesuai pengecualian intonasi
  naskah. Titik cek user bila perlu: Seg1 ±0:43–0:48 pada rakitan.
- Lip-sync TERDOKUMENTASI: crop pintu f168 (7,0 dtk, tengah "mau
  dibuang?") mulut NARA TERBUKA berbisik, wajah terangkat menatap
  neneknya (tidak menunduk, tidak memejam — aturan baris lembut lolos);
  mulut Lastri TERTUTUP rapat di crop yang sama; dua ikat kuning Nara
  terbukti lagi di f239 (kiri + kanan kepala). Bukti:
  `work/K5-t1-crop-pintu-f120/f168.png`.
- **Cacat tercatat:** (1) kepala Lastri ikut menoleh turun ke arah
  Nara pada paruh kedua baris (f168) — desain meminta beku total
  dengan tatapan ke meja; mulut tetap tertutup rapat sehingga bukan
  kelas atribusi; reaksi natural yang justru menyiapkan K6. (2) Vania
  mengangkat kepala dan menoleh profil ke arah pintu pada ekor klip
  (f239) — mulut tertutup; deviasi dari desain diam total, terbaca
  sebagai awal kesadaran; state-out mewarisinya apa adanya. (3) Teks
  "NARA" ter-render pada kalender dinding (kelas artefak teks
  terkunci, sama kelasnya dengan bocoran "VANIA" di K1).
- **State-out AKTUAL K5:** Lastri menatap ke depan/arah meja dari
  ambang, Nara menatap ke depan, Vania kepala terangkat menoleh ke
  arah pintu, petugas menunduk. Frame rantai: `work/K5-flast.png`.
  K5 = kandidat regen bila kelas cacat di atas dinilai terlalu berat
  (konsekuensi: K6 dirantai ulang dari frame akhirnya).

### K6 try1 (`work/Seg1K6-try1.mp4`, snapshot `cd4dde1b…:ge5oxe`) —
### DITOLAK (duplikasi Lastri + kacamata di wajah + kepala menunduk saat baris)
Rantai dari `work/K5-flast.png` + resume snapshot K5 `…:wce6gl`.
Gerbang diff 3,98/255 (3,96% >10). Whisper ISI lengkap urut satu
penutur [2,16–6,10] "Sudah sayang, kita masuk saja." (dua kalimat
naskah hadir semua katanya). TANPA fade (luma ekor datar 124,0 di
f216/f228/f239). TETAPI visual gugur di tiga titik keras:
- **Duplikasi Lastri:** di f239 satu Lastri sudah melangkah masuk ke
  tengah ruangan (beat langkah terealisasi) sementara Lastri KEDUA
  tertinggal berdiri di ambang pintu — model menyelesaikan langkah
  masuk dengan menggandakan tokoh (pola kegagalan yang sama dengan
  K4 try2).
- **Kacamata dipakai di WAJAH:** crop f60 — Lastri memakai kacamata
  baca di wajah DAN sepasang kedua menggantung di tali (duplikasi
  properti + pelanggaran kunci mutlak "kacamata hanya di tali").
  Sosok pintu di f239 juga berkacamata di wajah.
- **Baris lembut gugur:** di f60 (2,5 dtk, tengah kalimat 1) kepala
  Lastri menunduk dalam, mata terpejam, mulut tidak terbaca terbuka —
  lip-sync tidak terdokumentasi dan melanggar aturan wajah-terangkat.
Catatan pendamping: petugas menengadah menatap di f239; teks "BU
LASTRI" ter-render terbaca pada tumpukan formulir (kelas artefak
teks). K6 TIDAK terpasang; TIDAK ada generate tersisa sesi ini.

### TITIK LANJUT PERSIS (sesi berikutnya)
1. **K6 ulang dari `work/K5-flast.png` + resume snapshot K5
   `cd4dde1b-00ed-41a1-ae10-e5b581db0ec2:wce6gl`** (bila invalid:
   start-frame saja, catat). Pertahankan desain §19 K6 + urutan
   terbalik (ucap dulu, langkah setelah baris) + kamera statis.
   Perkeras TIGA kunci sesuai kegagalan try1:
   (a) HITUNG TOKOH + pintu kosong: "EXACTLY ONE Bu Lastri and ONE
   Nara in the whole clip; when she steps forward into the room, the
   doorway behind her is EMPTY — she does not also remain standing in
   the doorway; the woman who steps in is the only one of her."
   (Kunci yang sama untuk Nara: ia ikut melangkah, tidak tertinggal
   terduplikasi.)
   (b) KACAMATA: "her ONLY pair of glasses hangs from the beaded cord
   on her chest for the entire clip; NO glasses on her face at any
   moment, no second pair of glasses anywhere."
   (c) BARIS LEMBUT (formulasi pemenang Seg3K6/Seg7K3 EP04): ucap
   dengan wajah TERANGKAT menatap Nara, mata TERBUKA, larang eksplisit
   menunduk dalam dan memejamkan mata selama kedua kalimat; genggaman
   koper mengerat + langkah SATU langkah kecil hanya SETELAH baris
   selesai.
   Maks 3 percobaan.
2. Setelah K6 lolos: ekstrak frame akhirnya sebagai `work/K6-flast.png`,
   buat bukti `work/ST-K5K6.jpg`, lalu rakit `ep5/Seg1-FULL.mp4`
   (potongan lurus tanpa dissolve, 1280×720 24 fps, normalisasi audio
   48 kHz per klip sebelum concat — audio klip mentah 24 kHz) + bukti
   sambungan lengkap ST-K1K2 … ST-K5K6 (ST-K1K2, ST-K2K3, ST-K3K4,
   ST-K4K5 sudah ada di `work/`).
3. Jangan masuk Segmen 2 sebelum Seg1-FULL terakit dan tercatat.

### SISA KEKURANGAN JUJUR (sesi 4)
1. Segmen di 5/6 terpasang; K6 satu-satunya penghalang dan pola
   kegagalannya (duplikasi saat tokoh berpindah tempat + kacamata
   bermigrasi ke wajah) sudah terdiagnosis tajam dengan tiga kunci
   perbaikan tertulis di titik lanjut.
2. Dua amendemen desain sesi ini tercatat terbuka: Amendemen #3
   (K3 dialog saja — keputusan induk Opsi A) dan amendemen K4
   (dolly-out diganti pengungkapan statis). Dialog tidak berubah di
   satu pun langkah; beat cerita utuh.
3. K5 terpasang membawa 3 cacat tercatat (kepala Lastri menoleh di
   paruh kedua baris; Vania menoleh di ekor; teks "NARA" di kalender)
   dan K2 tetap membawa 2 cacat tercatat sesi 2 — semuanya
   terdokumentasi di vonis masing-masing, tidak disembunyikan.
4. Diff rantai segmen menetap di kelas 3,08–3,98/255 (K5→K6 try1
   3,98 tertinggi) — di atas pita target ±2, lolos hanya via
   verifikasi visual penuh frame 0, konsisten preseden EP04.

---

## HASIL PRODUKSI — SESI 5 (2026-11-30 pagi Kuching): K6 TERPASANG (try3) — SEGMEN 1 SELESAI 6/6, Seg1-FULL TERAKIT

**Status akhir segmen: 6/6 klip terpasang (K1–K6). `ep5/Seg1-FULL.mp4`
TERAKIT dan terverifikasi. Anggaran sesi terpakai 2 generate (K6 try2 +
try3; maks 3 percobaan K6 sesi ini tidak terlampaui). Segmen 2 TIDAK
dimasuki — sesuai batas brief; menunggu dispatch induk.**

### K6 try2 (`work/Seg1K6-try2.mp4`, snapshot `cd4dde1b…:7pnw6b`;
### tiga kunci diperkeras titik lanjut sesi 4) — DITOLAK
Rantai dari `work/K5-flast.png` + resume snapshot K5 `…:wce6gl` (hidup).
- **Yang membaik:** duplikasi pintu HILANG total (kunci (a) bekerja —
  Lastri/Nara tunggal di semua frame sampel, pintu kosong setelah
  melangkah); whisper PERSIS satu penutur, datang awal [0,34–2,98]
  "Sudah sayang, kita masuk saja."
- **Yang tetap gugur (dua titik keras):** (1) KACAMATA DI WAJAH lagi —
  crop f60 (2,5 dtk, tengah kalimat 1): Lastri MEMAKAI kacamata baca di
  wajah DAN sepasang kedua tetap menggantung di tali (pola identik
  try1; model memasangkan kacamata tepat saat ia menoleh/menunduk untuk
  berucap). Pelanggaran kunci mutlak → gugur sendiri. (2) Baris lembut
  gugur lagi: crop f36 (1,5 dtk, tengah kalimat 1) mata Lastri TERPEJAM,
  kepala tertunduk ke Nara, mulut tertutup — sementara mulut NARA
  terbaca TERBUKA di frame yang sama (lip-sync tidak terdokumentasi +
  atribusi visual terbalik).
- Pendamping: gerbang diff 4,19/255 (5,72% >10) — di atas kelas rantai
  segmen (3,08–3,98) walau f0 terverifikasi visual identik; langkah
  masuk kembali melampaui desain (berjalan sampai meja, bukan satu
  langkah di ambang — kamera statis, jadi ini gerak tokoh, bukan
  reframe).

### K6 try3 (`work/Seg1K6-try3.mp4` → TERPASANG sebagai `ep5/Seg1K6.mp4`,
10,00 dtk, snapshot `cd4dde1b…:h35u1f`) — LOLOS dengan 3 deviasi tercatat
Pola prompt diperkeras yang terbukti (instruksi induk): frame-0
piksel-setia + KUNCI KOMPOSISI eksplisit (locked-off wide, framing
frame-akhir = frame-awal, tidak ada yang membesar/mendekati meja) +
kacamata dirumuskan ulang sebagai larangan absolut berlapis ("hangs
UNUSED… her eyes are BARE in every frame") + dagu-tetap-terangkat
("CHIN STAYS UP, head upright, only turns slightly") + mulut Nara
dikunci eksplisit ("does not speak, does not open her mouth, does not
smile with her mouth open").
- **Gerbang frame-0 LOLOS:** diff **3,43/255 (2,70% >10)** — kembali ke
  kelas rantai segmen; f0 identik visual dengan K5-flast (bukti
  `work/ST-K5K6.jpg`). Kamera statis terbukti (framing f0 = f239;
  perubahan komposisi murni gerak tokoh di dalam frame). Set identik
  sepanjang klip; tanpa perabot baru; tanpa subtitle terbakar.
- **Kunci (a) BERTAHAN:** tokoh tunggal semua di SEMUA frame sampel
  (f0/f36/f60/f84/f108/f144/f192/f216/f228/f239); pintu KOSONG setelah
  Lastri melangkah (f192/f216/f239 terverifikasi).
- **Kunci (b) BERTAHAN PENUH — kunci penentu #1:** kacamata HANYA di
  tali di semua frame sampel (f60 — titik kegagalan try1/try2 — kini
  bersih: wajah telanjang, kacamata menggantung di dada; f108/f144/
  f192/f216/f239 sama bersih). Tidak ada pasangan kedua di mana pun.
- **Kunci (c) BERTAHAN — kunci penentu #2:** lip-sync TERDOKUMENTASI
  di KEDUA kalimat via crop rapat: f108 (4,5 dtk, tengah kalimat 1)
  mulut Lastri TERBUKA dalam profil terangkat menatap Nara, mata
  TERBUKA, tanpa kacamata di wajah; f144 (6,0 dtk, tengah kalimat 2)
  mulut TERBUKA lagi, mata terbuka (bukti `work/K6-t3-crop-duo-f108.png`
  + `K6-t3-crop-duo-f144.png`). Tidak ada menunduk dalam/memejam selama
  baris (bandingkan try1/try2).
- **Whisper PERSIS lengkap urut satu penutur [3,63–6,61]** "Sudah
  sayang, kita masuk saja." (kalimat 1 [3,63–4,99], kalimat 2
  [5,63–6,61]). **TANPA fade:** luma rata-rata datar 128,2–132,6 di
  semua frame sampel termasuk ekor (f216/f228/f239 terang) — TANPA
  trim.
- **Deviasi tercatat (diterima, tidak disembunyikan):** (1) mulut Nara
  terbaca TERBUKA bereaksi pada f144 di tengah kalimat 2, sementara
  penutur asli (Lastri) terdokumentasi berucap di frame yang sama dan
  whisper membuktikan satu suara — kelas cacat reaksi non-penutur
  yang diterima-tercatat di EP04 (Seg5K6/Seg9K4/Seg9K5/Seg10K5/
  Seg11K4) dan kelas yang sama dengan cacat tercatat K2 segmen ini;
  BUKAN tertukar penuh. (2) Langkah masuk melampaui desain: alih-alih
  satu langkah kecil di ambang, Lastri + Nara berjalan sampai meja dan
  berhenti di tengah ruangan menghadap meja (state-out aktual: Lastri
  menggenggam koper dengan kedua tangan di depan badan, kacamata di
  tali, Nara di sisinya memeluk tablet — substansi state-out desain
  "di dalam ruangan, menatap meja dengan tenang" terpenuhi; kedua
  gerbang utuh). Pola sama muncul di try2 → model memang menyelesaikan
  beat "masuk" sebagai jalan-ke-meja; dicatat sebagai pola untuk
  desain segmen berikutnya. (3) Baris datang terlambat [3,63–6,61]
  (pola rantai biasanya 0–2 dtk) — visibilitas mulut lolos di kedua
  kalimat sehingga bukan cacat (preseden K1 segmen ini: 3,69 dtk,
  tercatat bukan cacat).
- **State-out AKTUAL K6 (= akhir segmen):** Lastri + Nara berdiri di
  dalam ruangan di depan meja pendaftaran, Lastri tenang menatap meja,
  petugas menatap mereka (f239), Vania punggung tiga-perempat di kanan.
  Frame akhir: `work/K6-flast.png`.

### PERAKITAN Seg1-FULL (sesi 5)
- Metode persis kunci: potongan lurus tanpa dissolve; audio tiap klip
  diekstrak & dinormalisasi ke WAV 48 kHz stereo tepat 10,00 dtk
  (`work/seg1-k1..k6-48k.wav` → `work/seg1-audio-48k.wav`, 60,00 dtk);
  video di-concat + re-encode seragam (libx264 crf 17, yuv420p, 24 fps)
  lalu di-mux dengan audio 48 kHz (AAC 192k). TANPA trim di klip mana
  pun (K6 lolos tanpa fade; tidak ada titik trim terdokumentasi lain).
- **Hasil: `ep5/Seg1-FULL.mp4` — 60,000 dtk persis, 1280×720 24 fps,
  AAC 48 kHz stereo, 17.507.142 byte; decode penuh BERSIH (exit 0,
  nol error).**
- Bukti sambungan LENGKAP: `work/ST-K1K2.jpg`, `ST-K2K3.jpg`,
  `ST-K3K4.jpg`, `ST-K4K5.jpg`, `ST-K5K6.jpg` (baru sesi ini).
- **Whisper rakitan (small + word-timestamps + VAD) — SEMUA baris
  hadir lengkap & URUT, nol segmen ucapan liar:** [3,61–7,61] klausul
  K1 persis · [13,04–14,54] K2 ("buvanya" = artefak normalisasi nama
  model small atas "Bu Vania", kelas tercatat) · [21,70–22,88] K3
  kalimat 1 · [26,25–27,63] K3 kalimat 2 · K4 hening penuh (tanpa
  dialog, benar) · **[46,44–47,74] K5 "Nenek mau dibuang?"** ·
  [53,81–56,61] K6 persis. **Titik cek bisikan K5 pada rakitan:
  0:43–0:48** — onset "Nek…" di ±0:43 dan pertanyaan utuh terbaca di
  0:46,4–0:47,7 (pada QC klip, kata "Nenek" sempat terpecah dua segmen
  oleh model small atas bisikan tergetar; isi leksikal = naskah persis).

### STATUS AKHIR SEGMEN 1 — SELESAI (6/6 + rakitan terverifikasi)
Sisa kekurangan yang masih tercatat (kandidat regen HANYA bila induk/
user menilai kelasnya terlalu berat; konsekuensi = rantai ulang dari
klip itu):
1. **K2 (2 cacat):** bibir Vania sedikit terpisah kelas reaksi di
   jendela baris petugas; coretan mirip tanda tangan dari pena petugas
   yang menunjuk di area tanda tangan formulir.
2. **K5 (3 cacat):** kepala Lastri ikut menoleh ke Nara di paruh kedua
   baris; Vania mengangkat kepala menoleh ke pintu di ekor klip; teks
   "NARA" ter-render pada kalender dinding.
3. **K6 (3 deviasi):** mulut Nara terbuka bereaksi di tengah kalimat 2
   (kelas reaksi non-penutur); langkah masuk melampaui desain sampai
   ke meja; baris datang di 3,63 dtk.
4. Diff rantai segmen menetap di kelas 3,08–3,98/255 (K5→K6 try3
   3,43) — di atas pita target ±2, lolos via verifikasi visual penuh
   frame 0, konsisten preseden EP04.
5. Teks ter-render pada poster/kalender/formulir di seluruh segmen
   (termasuk "VANIA", "NARA", "BU LASTRI") — kelas artefak teks
   terkunci, tidak diandalkan cerita.
