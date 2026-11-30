# PRODUKSI SEG2 — DEMI KEBAIKAN IBU (EP05 "Dititipkan ke Panti") — KILAS BALIK

Serial: Ibu Pembantu — EP05 (naskah cadangan Panti). Standar produksi =
STANDAR TERKUNCI EP04 persis (jangkar frame-awal + snapshot resume, dua gerbang
angle/set dinilai dulu, blocking menyesuaikan model, potongan lurus). Produksi
dimulai 2026-11-30 pagi Kuching, setelah Seg1 selesai 6/6 + Seg1-FULL terakit.

## KONTEKS & STRUKTUR SEGMEN

- **Lokasi TUNGGAL, adegan kontinu:** INT. RUANG KELUARGA (rumah Bu Lastri) —
  MALAM, tiga hari sebelum Segmen 1. Keenam klip SATU adegan tanpa jeda waktu:
  K1 Bimo membuktikan perubahan EP03 (uang sekolah dibayar langsung) → K2
  Vania mengeluh lelah → K3 Bimo menenangkan → K4 Vania menanam ide "tempat
  bagus" → K5 "dirawat orang profesional" → K6 keputusan "lihat dulu saja".
  RANTAI PENUH K1→K6 (start-frame + snapshot resume di semua klip lanjutan);
  tidak ada SCENECUT direncanakan.
- **Prinsip segmen (naskah):** tunjukkan Bimo yang SUDAH berubah supaya
  kejatuhannya terasa; Vania meyakinkan dirinya sendiri lebih dulu — kelelahan
  dan ambisi butik berbicara dengan bahasa kepedulian. Relasi kuasa: Vania
  memegang narasi "demi kebaikan Ibu"; Bimo percaya.
- **Klip kunci segmen:** K1 (bukti perubahan Bimo — jangkar) dan K6 (keputusan
  "lihat dulu saja" — pintu menuju Segmen 1 terbuka).
- **Teks layar ponsel (bukti pembayaran, foto panti) = tahap EDITING**, BUKAN
  di dalam klip mentah. Di prompt: layar ponsel menyala redup/blur, TANPA teks
  terbaca. Klip mentah dilarang memuat teks/subtitle terbakar.
- **Cue musik (naskah):** MUS-03 (Family Pressure) sangat tipis di bawah
  dialog → frasa prompt terkunci: "Soft emotional piano background music at
  low volume under the dialogue."

## GEOGRAFI TERKUNCI — RUANG KELUARGA RUMAH, MALAM (dibangun K1, diwarisi semua klip)

- Ruang keluarga Indonesia yang hangat di MALAM hari: cahaya lampu meja
  kuning hangat; jendela gelap di latar (malam).
- **Sofa tiga dudukan** melintang TENGAH frame. BIMO duduk di sisi KIRI sofa
  (kiri frame), VANIA duduk di sisi KANAN sofa (kanan frame). Keduanya duduk
  sepanjang segmen — TIDAK ada relokasi tokoh duduk di dalam klip mana pun.
- **Meja kopi rendah** di depan sofa. Di atasnya: ponsel butik Vania menyala
  redup (properti K2–K3; diangkat Vania di ekor K3).
- **Kardus-kardus stok pakaian berserakan di lantai** di sekitar sofa dan
  meja kopi (latar depan + sisi) — tanda butik yang mulai ramai.
- **Amplop wasiat berbingkai** tergantung di dinding belakang (kontinuitas
  EP01) — kecil di latar, tidak close-up.
- Sumbu kamera: dari depan sofa, eye-level ±1,4 m, nuansa 35mm, STATIS TOTAL
  di seluruh segmen (satu framing master medium-wide dua orang diwarisi
  semua klip; framing "tunggal" naskah dicapai lewat blocking & atensi,
  BUKAN reframe — preseden amendemen statis Seg1K4 EP05).

## BLOK TOKOH VERBATIM (naskah; diulang persis di setiap prompt)

- Bimo: "Bimo, a 32-year-old Indonesian man with short neat black hair, wearing a neat light office shirt, a gentle tired face"
- Vania: "Vania, a 29-year-old Indonesian woman with her dark hair in a high bun with a cream scrunchie, wearing a cream blazer and a small gold pendant necklace, an elegant arrogant expression"
- Bu Lastri & Nara TIDAK muncul di segmen ini. Tepat DUA orang di setiap klip.

## PELAJARAN TERKUNCI YANG DITERAPKAN (EP04 + Seg1 EP05)

Baris pertama selalu jatuh 0–2 dtk → penutur menoleh tiga-perempat/profil
sejak detik pertama, mulut TERLIHAT; baris terlambat ≥6,6 dtk berkorelasi
inversi (Seg1) → penutur berucap SEGERA, non-penutur menunduk lebih dalam,
bibir ditekan tertutup, dibekukan eksplisit. Aksi fisik (tepuk bahu, pijat
leher, anggukan, mengangkat/menurunkan ponsel) SELALU setelah baris selesai
(urutan terbalik). TIDAK ada aksi tangan menuju objek selama dialog; ponsel
sudah berada di tangan/posisi sejak frame 0 bila penutur memegangnya.
Gerakan kamera mundur/dolly memicu restage + duplikasi (Seg1K4) → kamera
STATIS mutlak. Hitung tokoh eksplisit "EXACTLY TWO people" di semua prompt
(preseden jangkar Seg1K1). Vokalisasi luar naskah = tolak; subtitle terbakar
= tolak; teks ter-render pada properti = kelas artefak tercatat. Prompt
diperkeras (frame-0 piksel-setia + kunci komposisi + larangan negatif
berlapis) adalah obat cacat sistematis — jangan mengulang prompt identik.

## QC

Whisper SMALL + WORD-TIMESTAMPS + VAD AKTIF (`work/qc_whisper.py`, venv
~/whisper-venv) vs naskah persis; diff frame-0 (`work/diff.py`) per
sambungan (target kelas ±2/255; kelas rantai EP05 teramati 3,08–3,98 lolos
HANYA via verifikasi visual penuh frame 0; skala tokoh ≤±5%) + frame sampel
f0/f36/f72/f108/f144/f192/f239 + crop rapat penutur & non-penutur.
Maks 3 percobaan per klip; anggaran sesi ±6 generate.

## DESAIN §19 — Seg2K1 (JANGKAR SEGAR — pembuka segmen & lokasi)

- **Scene/beat:** EP5-S2-B1 — Bimo yang sudah berubah: ia menunjukkan bukti
  pembayaran sekolah Nara yang ia bayar langsung (hasil EP03).
- **Narrative purpose / target emotion:** penonton percaya perubahan Bimo
  itu nyata, supaya kelengahannya nanti terasa sebagai kejatuhan.
- **Shot size/composition:** Medium-wide two-shot master segmen. Bimo KIRI
  frame, Vania KANAN frame, keduanya pinggang-ke-atas di sofa; kardus stok
  di lantai latar depan bawah; meja kopi di antara kamera dan sofa;
  amplop wasiat berbingkai kecil di dinding belakang tengah.
- **Camera:** Eye-level ±1,4 m, nuansa 35mm, STATIS TOTAL. Lighting: lampu
  meja hangat dari sisi kanan-belakang; wajah tetap terbaca jelas.
- **Blocking:** Bimo SUDAH memegang ponselnya terangkat di depan dada
  sejak frame 0, layar menyala redup menghadap Vania (layar blur, tanpa
  teks terbaca). Detik pertama Bimo menoleh tiga-perempat ke arah Vania
  (mulut TERLIHAT profil) dan berucap. Vania menoleh ke Bimo, membalas
  (mulut terlihat tiga-perempat). Setelah KEDUA baris selesai: Bimo
  menurunkan ponselnya ke meja kopi dan meletakkannya (beat ekor tanpa
  dialog). Ponsel butik Vania tetap menyala redup di meja kopi sisi kanan.
- **Dialogue (naskah persis):** BIMO: "Uang sekolah Nara sudah aku bayar
  langsung, Van." — VANIA: "Iya, Mas. Terima kasih." (intonasi datar)
- **Lip-sync lock (§11):** active speaker Bimo lalu Vania; only Bimo's
  mouth moves while he speaks, then only Vania's; each keeps their mouth
  closed and still while the other speaks.
- **Starting state:** segar (jangkar). **Ending state (state-out):** kedua
  tokoh duduk menatap satu sama lain; ponsel Bimo tergeletak di meja kopi;
  ponsel Vania menyala redup di meja kopi sisi kanan.
- **Transition:** rantai frame-awal + snapshot ke K2. **Estimasi:** 10 dtk.
- **QC criteria (jangkar):** geografi sesuai kunci di atas; TEPAT dua
  orang; Bimo cocok blok (kemeja kantor terang, wajah lelah lembut);
  Vania cocok frame emas (sanggul tinggi + scrunchie krem, blazer krem,
  liontin emas — referensi `ep5/work/K1-t2-f3.png` Seg1); whisper = dua
  baris PERSIS urut, dua penutur; mulut tiap penutur terdokumentasi
  terbuka di jendela barisnya & mulut lawan tertutup (crop dua arah);
  kamera statis; tanpa subtitle terbakar; tanpa fade. Maks 3 percobaan.

## DESAIN §19 — Seg2K2 (RANTAI dari K1)

- **Scene/beat:** EP5-S2-B2 — Vania mengeluh: kelelahan butik + rumah;
  benih jalan pintas ditanam sebagai keluhan, bukan rencana.
- **Shot size/composition:** IDENTIK frame akhir K1 (framing master
  diwarisi; kamera STATIS). Vania penutur tunggal; Bimo pendengar beku.
- **Blocking:** Vania berucap SEGERA di detik pertama — wajah terangkat
  tiga-perempat ke arah Bimo, mulut TERLIHAT; tiga kalimat pendek datar
  lelah. Bimo BEKU: menunduk menatap kardus di lantai, bibir tertutup
  rapat, tanpa reaksi kepala selama baris. SETELAH baris selesai: Vania
  memijat lehernya pelan dengan satu tangan (gestur lelah), lalu diam.
- **Dialogue (naskah persis):** VANIA: "Aku capek, Mas. Butik lagi ramai.
  Di rumah juga semua aku yang urus."
- **Lip-sync lock:** only Vania's mouth moves while speaking; Bimo keeps
  his mouth closed and still.
- **Ending state:** Vania diam menatap ke depan/bawah, tangan kembali
  turun; Bimo masih menunduk.
- **QC criteria:** gerbang diff frame-0 vs frame akhir K1 + verifikasi
  visual; set identik; whisper = baris Vania persis (tiga kalimat, satu
  penutur); crop dua arah; gestur pijat leher hanya SETELAH baris.
  Maks 3 percobaan.

## DESAIN §19 — Seg2K3 (RANTAI dari K2)

- **Scene/beat:** EP5-S2-B3 — Bimo menenangkan: tanggung jawab rutinnya
  berjalan; ia menawarkan mengambil alih rumah besok.
- **Shot size/composition:** IDENTIK frame akhir K2; kamera STATIS.
- **Blocking:** Bimo berucap SEGERA — menoleh tiga-perempat ke Vania,
  mulut TERLIHAT, datar hangat. Vania BEKU menunduk, bibir tertutup.
  SETELAH baris selesai: Bimo menepuk bahu Vania pelan dua kali; lalu —
  beat ekor tanpa dialog — Vania meraih ponsel butiknya dari meja kopi
  dan mengangkatnya di depan dada (menyiapkan state-in K4; aksi selesai
  di dalam klip ini, tanpa dialog selama aksi).
- **Dialogue (naskah persis):** BIMO: "Kamu istirahat. Besok biar aku
  yang urus rumah."
- **Lip-sync lock:** only Bimo's mouth moves while speaking; Vania keeps
  her mouth closed and still.
- **Ending state:** Vania memegang ponselnya terangkat di depan dada,
  layar redup menghadap dirinya/Bimo; Bimo diam menatapnya.
- **QC criteria:** gerbang + set identik; whisper = baris Bimo persis
  satu penutur; crop dua arah; tepuk bahu & angkat ponsel hanya SETELAH
  baris; tepat dua orang. Maks 3 percobaan.

## DESAIN §19 — Seg2K4 (RANTAI dari K3)

- **Scene/beat:** EP5-S2-B4 — ide ditanam: Vania membingkai panti sebagai
  kepedulian ("Ibu kerja terus, nggak pernah istirahat").
- **Shot size/composition:** IDENTIK frame akhir K3; kamera STATIS.
  Vania SUDAH memegang ponsel terangkat sejak frame 0 (state warisan).
- **Blocking:** Vania berucap SEGERA — menoleh tiga-perempat ke Bimo
  sambil ponsel tetap terangkat diam di tangannya (layar blur menyala,
  menghadap Bimo; TANPA gerakan membuka/menggeser layar selama baris).
  Bimo BEKU menatap ponsel/Vania, bibir tertutup rapat. Setelah baris:
  keduanya diam menatap layar sejenak.
- **Dialogue (naskah persis):** VANIA: "Aku kepikiran Ibu, Mas. Di rumah
  Ibu kerja terus, nggak pernah istirahat."
- **Lip-sync lock:** only Vania's mouth moves while speaking; Bimo keeps
  his mouth closed and still.
- **Ending state:** Vania tetap memegang ponsel terangkat; Bimo menatap
  layar itu, ragu mulai terbaca.
- **QC criteria:** gerbang + set identik; whisper = baris Vania persis;
  crop dua arah; ponsel diam di tangan sepanjang baris (nol aksi layar);
  tanpa teks terbaca di layar. Maks 3 percobaan.

## DESAIN §19 — Seg2K5 (RANTAI dari K4)

- **Scene/beat:** EP5-S2-B5 — penjualan berlanjut: "perawat, dokter,
  orang profesional" — kata "panti" masih belum diucapkan.
- **Shot size/composition:** IDENTIK frame akhir K4; kamera STATIS.
- **AMENDEMEN DESAIN (tercatat terbuka):** staging naskah "Vania
  memperbesar foto di layar" DIGANTI memegang ponsel tetap diam
  terangkat (gestur pinch = aksi jari menuju layar di tengah dialog —
  kelas aksi yang terbukti rawan di Seg1; beat & informasi identik:
  Bimo tetap "melihat" foto taman/ruang perawat yang dibicarakan).
  Dialog TIDAK berubah.
- **Blocking:** Vania berucap SEGERA, tiga kalimat pendek datar meyakinkan,
  wajah tiga-perempat ke Bimo, ponsel diam di tangan. Bimo BEKU, bibir
  tertutup, tatapan di layar/Vania.
- **Dialogue (naskah persis):** VANIA: "Ada tempat yang bagus. Ada
  perawat, ada dokter. Ibu dirawat orang profesional."
- **Lip-sync lock:** only Vania's mouth moves while speaking; Bimo keeps
  his mouth closed and still.
- **Ending state:** sama seperti state-in, ponsel tetap terangkat; Bimo
  masih menatap, keraguan mengental — menyiapkan K6.
- **QC criteria:** gerbang + set identik; whisper = tiga kalimat persis
  satu penutur; crop dua arah. Maks 3 percobaan.

## DESAIN §19 — Seg2K6 (RANTAI dari K5 — PENUTUP SEGMEN)

- **Scene/beat:** EP5-S2-B6 — kata "panti" akhirnya terucap; Bimo ragu,
  Vania menutup dengan "demi kebaikan Ibu"; keputusan "lihat dulu saja"
  membuka pintu menuju Segmen 1.
- **Shot size/composition:** IDENTIK frame akhir K5; kamera STATIS.
- **Blocking:** Bimo berucap SEGERA — menoleh profil ke Vania, mulut
  TERLIHAT, datar ragu; Vania diam membalas tatapan, bibir tertutup.
  Lalu Vania membalas (menoleh tiga-perempat ke Bimo, mulut terlihat),
  Bimo beku bibir tertutup. SETELAH baris Vania selesai: Bimo mengangguk
  kecil ragu satu kali, lalu diam menatap ponsel — tableau penutup.
  Ponsel Vania tetap terangkat/diturunkan ke pangkuan setelah barisnya
  (beat ekor kecil, tanpa dialog).
- **Dialogue (naskah persis):** BIMO: "Panti, Van? Ibu pasti nggak mau."
  — VANIA: "Kita lihat dulu saja. Demi kebaikan Ibu."
- **Lip-sync lock:** only Bimo's mouth moves while he speaks, then only
  Vania's; each keeps their mouth closed and still while the other speaks.
- **Ending state:** Bimo menatap layar ponsel dengan anggukan ragu yang
  tertahan; Vania menatapnya — keputusan sudah diambil tanpa terasa.
- **QC criteria:** gerbang + set identik; whisper = dua baris PERSIS
  urut dua penutur; crop dua arah per baris; anggukan hanya SETELAH
  baris Vania; waspada FADE paksa penutup segmen — terima hanya via
  trim terdokumentasi (kelas 16–19 frame); frame terakhir terang bila
  tanpa fade. Maks 3 percobaan.

---

---

## HASIL PRODUKSI — SESI 1 (2026-11-30 pagi Kuching): K1–K4 TERPASANG (4/6) — BERHENTI BERSIH, ANGGARAN SESI HABIS 6/6

**Status: 4/6 klip terpasang (K1, K2, K3, K4). Anggaran sesi terpakai PENUH
6/6 generate (K1 ×1, K2 ×3, K3 ×1, K4 ×1) — berhenti karena anggaran habis,
BUKAN 429. K5–K6 BELUM digenerate; `Seg2-FULL.mp4` BELUM dirakit (mustahil
tanpa K5–K6). Rantai snapshot hidup: basis `f8345b6c-179c-40a0-bb3b-a627ad91502f`,
snapshot terakhir K4 `:xqbo60`. Titik lanjut persis di akhir bagian ini.**

### GEOGRAFI SEG2 TERKUNCI dari K1 (frame kunci: `work/S2K1-t1-f0.png`)
Ruang keluarga malam, lampu hangat kiri atas; sofa bermotif batik merah-cokelat
melintang tengah; BIMO kiri frame (kemeja biru muda), VANIA kanan frame
(blazer krem, sanggul tinggi + scrunchie krem, liontin emas); meja kopi di
latar depan dengan DUA ponsel tergeletak (ponsel Bimo kini gelap di depan
Bimo; ponsel Vania menyala di sisi kanan — diangkat Vania di ekor K3);
kardus-kardus stok pakaian terlipat di lantai kiri + kanan dan bertumpuk di
belakang sofa kanan; sertifikat/amplop berbingkai di dinding belakang tengah;
jendela malam kanan belakang. Framing aktual = medium two-shot (lebih rapat
dari rancangan medium-wide; wajah besar terbaca — MENGUNTUNGKAN lip-sync;
diterima dan dikunci sebagai framing master segmen). Kamera statis total.

### K1 (JANGKAR) — try1 TERPASANG
(`work/Seg2K1-try1.mp4` → `ep5/Seg2K1.mp4`, 10,00 dtk, snapshot
`f8345b6c…:5zean0`) — LOLOS di percobaan pertama. Tepat dua orang; geografi
sesuai kunci; identitas cocok blok + frame emas Vania Seg1. **Whisper PERSIS
dua baris urut dua penutur:** Bimo [0,24–2,94] "Uang sekolah Nara sudah aku
bayar langsung, Fan." ("Fan" = artefak normalisasi model small atas "Van",
kelas preseden "Bufania" Seg1) + Vania [5,88–7,88] "Iya, Mas. Terima kasih."
**Lip-sync dua arah terdokumentasi:** crop Bimo f36 mulut TERBUKA profil di
tengah barisnya, Vania tertutup; crop Vania f176 mulut terpisah terbaca di
tengah "Terima kasih", Bimo tertutup (f165). Beat ekor terealisasi: ponsel
Bimo berakhir tergeletak di meja kopi (f239). Kamera statis; tanpa subtitle
terbakar; tanpa fade. **Catatan:** baris balasan Vania datang terlambat
(5,88 dtk — jeda panjang setelah baris Bimo; mode jangkar segar, kelas sama
dengan Seg1K1 3,69 dtk; isi + atribusi benar, BUKAN cacat). Frame rantai:
`work/S2K1-flast.png`.

### K2 — try1 DITOLAK, try2 DITOLAK, try3 TERPASANG
Rantai dari `work/S2K1-flast.png` + resume snapshot K1 (hidup di ketiga
percobaan). Gerbang frame-0 LOLOS di ketiga percobaan (diff: try1 2,85 ·
try2 2,74 · try3 2,61 per 255; 1,40–1,65% >10 — kelas rantai, verifikasi
visual f0 identik; bukti `work/ST-K1K2-S2.jpg` dari try3).
- **try1 (`work/Seg2K2-try1.mp4`, snapshot `…:623h2z`) — DITOLAK (gestur
  menabrak baris):** whisper PERSIS tiga kalimat satu penutur, datang awal
  [0,24–7,58]; lip-sync kalimat 1–2 terdokumentasi (crop f36/f84 mulut
  Vania terbuka, Bimo tertunduk tertutup). TETAPI gestur pijat leher yang
  dirancang untuk SETELAH baris dimulai model di tengah kalimat 3
  (±5,5 dtk): di jendela kalimat 3 [5,24–7,58] Vania sudah menoleh menjauh
  + tangan di leher + mata terpejam + mulut tertutup (f144/f156/f168) —
  lip-sync kalimat 3 tidak terdokumentasi. Kelas kegagalan Seg9K5 EP04
  (gestur struktural menabrak baris).
- **try2 (`work/Seg2K2-try2.mp4`, snapshot `…:eh391b`; prompt diperkeras:
  gestur dihapus total, tangan terkunci di pangkuan) — DITOLAK (whisper
  isi):** transkrip terbaca "…butuh lagi ramai…" — kata "Butik" terbaca
  "butuh" pada transkrip penuh DAN pada cek silang potongan audio
  (VAD aktif maupun nonaktif sepakat). Dua pembacaan independen sepakat →
  tidak dapat disertifikasi sebagai artefak model; kata salah makna di
  baris kunci segmen. (Pelajaran: prompt diperkeras mengubah banyak
  variabel sekaligus berisiko menggeser pelafalan; try3 kembali ke
  struktur try1 + satu kunci tambahan.)
- **try3 (`work/Seg2K2-try3.mp4` → TERPASANG sebagai `ep5/Seg2K2.mp4`,
  10,00 dtk, snapshot `…:29pgi2`) — LOLOS dengan 2 deviasi tercatat:**
  prompt = struktur try1 + kunci eksplisit "wajah ke Bimo + mata terbuka +
  kedua tangan diam di pangkuan SELAMA baris; pijat leher hanya di dua
  detik terakhir setelah kata terakhir selesai". **Whisper PERSIS**
  [0,75–7,43] satu segmen, "butik" benar. **Lip-sync terdokumentasi di
  ketiga kalimat:** crop Vania f35 (kalimat 1) mulut TERBUKA mata terbuka;
  f90 (kalimat 2) TERBUKA; f138 (kalimat 3, "di rumah") TERBUKA. Bimo
  tertunduk beku mulut tertutup rapat di semua frame sampel (f152).
  **Deviasi tercatat:** (1) Vania memejamkan mata singkat ±6,3 dtk di
  tengah kalimat 3 (f152; mulut terdokumentasi terbuka di f138 pada
  kalimat yang sama, atribusi tidak pernah diragukan, satu suara terbukti
  — kelas reaksi/kelelahan, diterima-tercatat); (2) pijat leher mulai
  menyentuh kata terakhir ("urus", f170 ±7,1 dtk, mulut masih terpisah
  menyelesaikan kata) — tumpang tindih gestur ekor hanya pada kata
  terakhir, bukan seluruh kalimat seperti try1. **State-out AKTUAL K2:**
  Vania diam setelah memijat leher, tangan turun; Bimo masih tertunduk.
  Frame rantai: `work/S2K2-flast.png`.

### K3 — try1 TERPASANG
(`work/Seg2K3-try1.mp4` → `ep5/Seg2K3.mp4`, 10,00 dtk, snapshot
`…:sdz182`) — LOLOS di percobaan pertama. Gerbang diff 3,09/255 (1,68% >10;
bukti `work/ST-K2K3-S2.jpg`). **Whisper PERSIS satu penutur [1,17–5,47]**
"Kamu istirahat. Besok biar aku yang urus rumah." **Lip-sync
terdokumentasi di kedua kalimat:** crop Bimo f48 mulut TERBUKA profil
(kalimat 1); crop f118 mulut TERBUKA (kalimat 2, "yang urus"); Vania
bersandar mata terpejam mulut tertutup rapat sepanjang baris (non-penutur
beku, terbaca beristirahat — sesuai beat). Beat ekor terealisasi: Vania
meraih ponsel butiknya dari meja kopi (f192) dan mengangkatnya di depan
dada menatap layar (f239) = state-in K4 persis desain. **Catatan jujur:**
tepuk bahu Bimo tidak terbaca jelas di frame sampel (di antara akhir
baris dan f192 lengan Bimo sudah kembali turun) — beat informasi segmen
tidak bergantung padanya; tidak diklaim terjadi. **State-out AKTUAL K3:**
Vania memegang ponsel terangkat menatap layar; Bimo diam menatapnya.
Frame rantai: `work/S2K3-flast.png`.

### K4 — try1 TERPASANG
(`work/Seg2K4-try1.mp4` → `ep5/Seg2K4.mp4`, 10,00 dtk, snapshot
`…:xqbo60`) — LOLOS di percobaan pertama. Gerbang diff 2,94/255 (1,80% >10;
bukti `work/ST-K3K4-S2.jpg`). **Whisper satu penutur [0,82–7,17]** "Aku
kepikiran ibu mas, di rumah ibu kerja terus gak pernah istirahat." —
"gak" dinilai artefak normalisasi model small atas "nggak" (onset nasal
lemah pada ucap santai; kelas preseden artefak nama Seg1); semua kata lain
persis. **Lip-sync terdokumentasi:** crop Vania f60 mulut terpisah di
tengah kalimat 1; f140 mulut terbuka di tengah kalimat 2; Bimo menatap
Vania/ponsel dengan mulut tertutup rapat di semua frame sampel. Ponsel
Vania diam tergenggam dua tangan sepanjang klip (nol aksi layar — kunci
anti-gestur bekerja); layar menyala berisi ikon aplikasi blur tanpa teks
terbaca (kelas artefak layar; konten galeri tetap urusan editing).
**State-out AKTUAL K4:** Vania tetap memegang ponsel terangkat, keduanya
diam menatap layar — state-in K5 persis desain. Frame rantai:
`work/S2K4-flast.png`.

### AMENDEMEN DESAIN sesi ini (tercatat terbuka)
1. **K5 (dari desain awal):** staging "memperbesar foto" diganti memegang
   ponsel tetap diam (sudah tertulis di desain §19 K5 sebelum generate).
2. **K2 try1→try3:** gestur pijat leher dipertahankan tetapi dikunci
   keras hanya setelah kata terakhir; percobaan penghapusan total (try2)
   justru merusak pelafalan "Butik" → struktur try1 + kunci waktu gestur
   adalah formulasi pemenang segmen ini. Dialog tidak berubah di mana pun.

### TITIK LANJUT PERSIS (sesi berikutnya)
1. **K5 dari `work/S2K4-flast.png` + resume snapshot K4
   `f8345b6c-179c-40a0-bb3b-a627ad91502f:xqbo60`** (bila invalid:
   start-frame saja, catat). Desain §19 K5 di atas berlaku persis:
   Vania berucap SEGERA tiga kalimat ("Ada tempat yang bagus. Ada
   perawat, ada dokter. Ibu dirawat orang profesional."), ponsel DIAM
   tergenggam (nol aksi layar/pinch), Bimo beku bibir tertutup menatap
   layar. Maks 3 percobaan.
2. **K6 dari frame akhir K5 terpasang** + snapshot-nya: desain §19 K6 di
   atas (Bimo berucap segera → Vania membalas → anggukan kecil Bimo
   HANYA setelah baris Vania selesai; ponsel Vania turun ke pangkuan
   sebagai beat ekor; WASPADA fade paksa penutup segmen — terima hanya
   via trim terdokumentasi kelas 16–19 frame).
3. Setelah K6 lolos: rakit `ep5/Seg2-FULL.mp4` (potongan lurus tanpa
   dissolve, 1280×720 24 fps, normalisasi audio tiap klip ke WAV 48 kHz
   stereo tepat 10,00 dtk sebelum concat — pola perakitan Seg1) + bukti
   sambungan ST-K4K5-S2 & ST-K5K6-S2 di `work/` (ST-K1K2-S2, ST-K2K3-S2,
   ST-K3K4-S2 sudah ada) + verifikasi rakitan (decode bersih; whisper
   rakitan: urutan baris K1 [0–10] → K6 [50–60]) + tutup catatan ini.

### SISA KEKURANGAN JUJUR (sesi 1)
1. Segmen 4/6 terpasang; K5–K6 menunggu sesi berikutnya murni karena
   anggaran sesi (6/6), bukan karena kegagalan — K2 memakan 3 generate
   (gestur menabrak baris, lalu pelafalan "butuh", lalu lolos).
2. Cacat tercatat yang terpasang: K1 jeda balasan Vania panjang (5,88
   dtk; kelas jangkar segar); K2 dua deviasi (pejam singkat tengah
   kalimat 3; pijat leher menyentuh kata terakhir); K3 tepuk bahu tidak
   terverifikasi di frame sampel; K4 layar ponsel memuat ikon aplikasi
   blur (kelas artefak layar, konten galeri = editing).
3. Diff rantai segmen ini 2,61–3,09/255 — di kelas rantai EP05 yang
   diterima (3,08–3,98 Seg1) bahkan sedikit lebih baik; tetap di atas
   pita target ±2, lolos via verifikasi visual penuh frame 0.
4. Teks ter-render kecil pada sertifikat dinding & kertas di meja
   (tidak terbaca, tidak diandalkan cerita) — kelas artefak teks
   terkunci.

---

## HASIL PRODUKSI — SESI 2 (2026-11-30 pagi Kuching): K5–K6 TERPASANG — SEGMEN 2 SELESAI 6/6 + Seg2-FULL TERAKIT

**Status akhir: 6/6 klip terpasang; `ep5/Seg2-FULL.mp4` TERAKIT &
TERVERIFIKASI (60,000 dtk persis). Sesi ini memakai 3 generate (K5 ×1,
K6 ×2). Rantai snapshot basis `f8345b6c-179c-40a0-bb3b-a627ad91502f`
tetap hidup sepanjang sesi.**

### K5 — try1 TERPASANG
(`work/Seg2K5-try1.mp4` → `ep5/Seg2K5.mp4`, 10,00 dtk, snapshot
`f8345b6c…:jdfzs2`) — LOLOS di percobaan pertama. Rantai dari
`work/S2K4-flast.png` + resume snapshot K4 `…:xqbo60` (hidup). Gerbang
diff **2,83/255 (1,62% >10)**; f0 identik visual dengan frame akhir K4
(bukti `work/ST-K4K5-S2.jpg`). **Whisper PERSIS tiga kalimat satu
penutur, datang AWAL:** [0,08–1,40] "Ada tempat yang bagus." +
[2,08–5,00] "Ada perawat, ada dokter." + [5,94–7,56] "Ibu dirawat
orang profesional." **Lip-sync terdokumentasi di ketiga kalimat:**
crop Vania f12 mulut terpisah di tengah kalimat 1 (ia mulai berucap
sambil masih menatap ponsel, wajah terangkat setelahnya); f72 (frame
penuh) mulut TERBUKA di tengah kalimat 2 menghadap Bimo; crop f156
mulut TERBUKA di tengah kalimat 3 ("dirawat"). Bimo tertunduk beku
mulut tertutup rapat di semua frame sampel (crop f168). Ponsel DIAM
tergenggam dua tangan di pangkuan sepanjang klip — nol aksi
layar/pinch (amendemen desain §19 K5 bekerja); tepat dua orang;
kamera statis; tanpa subtitle terbakar; tanpa fade (f239 terang).
**Deviasi tercatat:** ponsel yang tergeletak di meja kopi tampak
menyala berwarna di frame tengah/ekor, padahal gelap di frame akhir
K4 — kelas artefak layar, tanpa teks terbaca. **State-out AKTUAL K5:**
Vania diam menatap ponsel di pangkuan; Bimo tertunduk. Frame rantai:
`work/S2K5-flast.png`.

### K6 — try1 DITOLAK (reframe dalam-klip di ekor), try2 TERPASANG
- **try1 (`work/Seg2K6-try1.mp4`, snapshot `…:i7doda`) — DITOLAK:**
  gerbang lolos (2,85/255); whisper PERSIS dua baris urut dua penutur
  [1,01–4,29] "Panti, Fun. Ibu pasti nggak mau." ("Fun" = artefak
  normalisasi atas "Van?", kelas preseden) + [5,67–9,35] "Kita lihat
  dulu saja. Demi kebaikan Ibu."; lip-sync Bimo terdokumentasi (f36
  profil mulut terbuka). TETAPI mulai ±f192 ekor DITATA ULANG terus-
  menerus (diff antar-frame berurutan 18,93 / 27,77 / 26,41 / 15,86
  per 255; f239 = framing lebih rapat, kedua tokoh condong menunduk,
  posisi sertifikat bergeser) — kamera push-in/restage di dalam klip =
  gugur gerbang G1/G2 dalam-klip, kelas penolakan Seg12K6 EP04.
  Diagnosis pemicu: koreografi ekor (anggukan + ponsel diturunkan +
  tatapan ke bawah) mengundang model menata ulang shot.
- **try2 (`work/Seg2K6-try2.mp4` → TERPASANG sebagai `ep5/Seg2K6.mp4`,
  10,00 dtk, snapshot `f8345b6c…:xufqr7`) — LOLOS:** prompt diperkeras
  pola terbukti (kunci komposisi eksplisit "framing frame terakhir =
  frame pertama persis" + larangan negatif berlapis: tanpa zoom/
  push-in, tanpa condong/membungkuk) + koreografi ekor disederhanakan:
  ponsel TETAP di tangan (sudah di pangkuan sejak state-out K5);
  anggukan = celupan dagu kecil saja. Gerbang diff **2,76/255
  (1,49% >10)**; bukti `work/ST-K5K6-S2.jpg`. **Whisper PERSIS urut
  dua penutur:** Bimo [0,53–4,09] "Panti, Fun? Ibu pasti nggak mau."
  + Vania [5,45–8,51] "Kita lihat dulu saja. Demi kebaikan Ibu."
  **Lip-sync dua arah terdokumentasi:** crop Bimo f24 mulut TERBUKA
  profil di tengah "Panti," (f72 terpisah di tengah kalimat yang
  sama); Vania mulut TERBUKA di f144 di tengah barisnya; non-penutur
  tertutup rapat (Vania f36 mata terpejam mulut tertutup selama baris
  Bimo; Bimo tertutup di f144/f192 selama baris Vania). **Framing
  BERTAHAN PENUH f0 = f239** — diff antar-frame ekor yang besar
  terverifikasi murni gerak kepala: kepala Bimo menunduk di f216
  (9,0 dtk, SETELAH baris Vania selesai 8,51 — beat anggukan ragu
  terealisasi dengan urutan yang benar) dan kembali tegak di f239.
  **TANPA fade** (luma ekor datar 96,7 → 95,2), tanpa trim; tepat dua
  orang; tanpa subtitle terbakar. **State-out AKTUAL K6:** keduanya
  duduk tegak saling menatap diam, ponsel Vania tetap tergenggam di
  pangkuan — tableau penutup segmen. Frame rantai:
  `work/S2K6-flast.png`.

### Seg2-FULL — terakit & terverifikasi
`ep5/Seg2-FULL.mp4` — **60,000 dtk persis**, 1280×720 24 fps, AAC
48 kHz stereo, 15.673.587 byte. Metode kunci Seg1: potongan lurus
tanpa dissolve, audio tiap klip dinormalisasi WAV 48 kHz stereo tepat
10,00 dtk sebelum concat, tanpa trim di klip mana pun. **Decode penuh
bersih (nol error).** Bukti sambungan lengkap: ST-K1K2-S2 …
ST-K5K6-S2. **Whisper rakitan: SEMUA baris hadir lengkap & urut di
jendelanya, nol segmen liar** — K1 [0,24–2,94]+[5,87–7,87]; K2
[10,92–17,42] ("Butik" benar); K3 [21,44–25,48]; K4 [31,06–37,18];
K5 [40,33–47,75]; K6 [50,70–54,06]+[55,42–58,50]. **Satu variansi
bacaan tercatat:** kalimat 2 K5 terbaca "doktor" pada lari rakitan,
sedangkan sertifikasi per-klip membaca "dokter" (audio sama —
ambiguitas ASR satu fonem akhir; sertifikasi per-klip yang berlaku;
titik cek user bila perlu: rakitan 0:42–0:45). "Fan"/"gak" = artefak
normalisasi kelas preseden seperti sesi 1.

### SISA KEKURANGAN JUJUR (status akhir segmen)
1. Warisan sesi 1 tetap berlaku: K1 jeda balasan Vania panjang (5,88
   dtk; kelas jangkar segar); K2 dua deviasi (pejam singkat tengah
   kalimat 3; pijat leher menyentuh kata terakhir); K3 tepuk bahu
   tidak terverifikasi di frame sampel; K4 layar ponsel memuat ikon
   aplikasi blur (kelas artefak layar).
2. Sesi 2: K5 ponsel meja menyala berwarna (kelas artefak layar);
   K6 try2 anggukan terealisasi sebagai tundukan kepala lebih dalam
   di f216 ketimbang celupan dagu kecil (urutan benar, framing utuh,
   torso tegak); variansi bacaan "dokter/doktor" di atas.
3. Diff rantai sesi ini: K4→K5 2,83 · K5→K6 2,76 per 255 — di kelas
   rantai segmen (2,61–3,09), lolos via verifikasi visual penuh
   frame 0.
4. Segmen 2 SELESAI. Segmen 3 tidak dimasuki sesi ini (batas tugas).
