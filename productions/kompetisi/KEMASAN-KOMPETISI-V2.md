# KEMASAN — KOMPETISI MASAK V2 (CERITA LUAR INTI, TAMAT)

**Naskah:** `NASKAH-KOMPETISI-MASAK-V2.md` (72 klip, status: menunggu persetujuan user,
disampaikan 2026-12-01 12:59 Kuching). Dokumen ini disiapkan 2026-12-01 13:40+ Kuching
supaya begitu naskah disetujui, pilihan kemasan sudah ada di meja — bukan keputusan rilis.
Judul final tetap diputuskan user saat rilis, mengikuti gerbang kemasan terkunci.

**Metode (gerbang kemasan, `pipeline/CAPTION-THUMBNAIL.md` amendemen 2026-11-30):**
10 pasangan judul+thumbnail → lint skrip resmi skill yt-package
(`~/workspace/custom-skills/yt-package/title.py`), dijalankan 2026-12-01.
Aturan yang dijaga: judul ≤60 karakter, maks 2 kata all-caps, TIDAK membocorkan
twist/payoff, thumbnail ≤3 kata dan BERBEDA dari judul. Semua angka di judul
(62, 29, 7) diambil dari naskah V2 — usia Lastri 62, usia Vania 29, stan nomor
tujuh — bukan angka karangan.

**Audit spoiler (diperiksa terhadap aturan rahasia V2):** TIDAK ADA satu pun judul
di bawah yang menyebut Lastri = Lasmini, chef legendaris yang hilang, atau
Brama yang membungkuk dan memanggilnya "Guru". Itu twist Segmen 11 dan tetap
tertutup. Dua catatan jujur:
- #6 mengungkap premis awal (resep viral Vania bukan miliknya) — itu informasi
  Segmen 1–4, bukan twist klimaks; tetap TIDAK masuk 3 besar karena paling
  dekat ke bocoran.
- #7 menyinggung "lidah tertua" yang mencicipi — arah klimaks, tanpa menyebut
  pengenalan; juga TIDAK masuk 3 besar.

## Hasil lint (terverifikasi dengan title.py, bukan perkiraan)

| # | Judul (karakter) | Thumbnail | Skor | Catatan lint |
|---|---|---|---|---|
| 1 | Di Usia 62 Tahun, Ia Ikut Lomba Masak Terakhir (46) | TAK MAU KALAH | 98/100 | Judul kerja dari dokumen konsep; subjek selamat di feed mobile ("Di Usia 62 Tahun, Ia Ikut Lomba Masak...") |
| 2 | Di Usia 62, Orang Kampung Diejek di Lomba Masak (47) | SEISI AULA TERTAWA | 98/100 | Subjek selamat di mobile; thumbnail 3 kata, tanpa kata berulang |
| 3 | Chef 29 Tahun Ejek Masakan Kampung, Lalu Mencicipi (50) | TERDIAM | 98/100 | Subjek selamat di mobile; "TERDIAM" satu kata, wajah Vania membeku jadi kuncinya |
| 4 | 62 Tahun, Stan Nomor Tujuh, Semua Meremehkannya (47) | SIAPA DIA? | 98/100 | Angka + stan di 40 karakter pertama |
| 5 | Vania, 29 Tahun, Ejek Masakan Nenek Kampung (43) | DIREMEHKAN | 98/100 | Nama Vania di depan; thumbnail satu kata |
| 6 | Resep Viral Itu Bukan Miliknya, Kata Stan 7 (43) | ASALNYA DICURI | 98/100 | Lihat catatan spoiler di atas — premis awal, bukan twist |
| 7 | 62 Tahun Diremehkan, Lidah Tertua yang Mencicipi (48) | SATU Cicipan | 98/100 | Arah klimaks, tanpa menyebut pengenalan |
| 8 | Sendok Kayu Tua Melawan Chef 29 Tahun (37) | TANGAN TAK BISA | 100/100 | Tanpa catatan lint sama sekali; thumbnail menggema pepatah "Sendok bisa diganti, Nak. Tangan tidak bisa." tanpa mengutipnya penuh |
| 9 | Di Usia 62, Ia Ikut Lomba Demi Satu Stan (40) | WARUNG TETAP BUKA | 100/100 | Tanpa catatan lint sama sekali; motif stan permanen, bukan piala |
| 10 | Dihina di Usia 62, Ia Tetap Memasak Tenang (42) | TANPA MEMBELA DIRI | 98/100 | Subjek selamat di mobile |

Satu draf yang DIBUANG sebelum lint final: "Orang Kampung Ini Diejek di
Lomba Masak Besar" + "DIHINA DI PANGGUNG" (62/100 — tanpa angka, dan thumbnail
mengulang kata "di" dari judul; linter menghitung "di" sebagai kata berulang).

## 3 terbaik yang diajukan ke user

1. **#8 — "Sendok Kayu Tua Melawan Chef 29 Tahun" + "TANGAN TAK BISA" (100/100).**
   Paling pendek (37 karakter, utuh di feed mobile), duel paling visual
   (properti ikonik Lastri vs chef muda), thumbnail-nya pepatah yang penonton
   kenal dari cerita tanpa membocorkan apa pun.
2. **#9 — "Di Usia 62, Ia Ikut Lomba Demi Satu Stan" + "WARUNG TETAP BUKA" (100/100).**
   Motif paling jujur dari naskah (stan permanen, bukan piala); utuh di mobile.
3. **#1 — "Di Usia 62 Tahun, Ia Ikut Lomba Masak Terakhir" + "TAK MAU KALAH" (98/100).**
   Judul kerja yang sudah user kenal sejak dokumen konsep; paling aman bila
   user mau konsistensi dengan pilihan konsepnya.

**Langkah berikut (menunggu persetujuan naskah V2 dulu):** kunci visual +
desain shot penuh — sudah dijanjikan di chat sebagai tahap setelah naskah
disetujui, mengikuti pelajaran Api & Es (bible visual disetujui user sebelum
satu klip pun dibuat). Cold open 15 detik pertama dinilai `hookscore.py`
sebelum master dikunci, sesuai gerbang.
