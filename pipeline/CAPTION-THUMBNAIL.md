# Template Caption FB + Thumbnail (wajib tiap render selesai)

## GERBANG KEMASAN YOUTUBE (amendemen 2026-11-30 — mandat bangun channel user + adopsi rencana audit 13:29; metode yt-package)

Berlaku untuk judul & thumbnail video YouTube mulai EP05, MENDAHULUI resep thumbnail lama di bawah bila bertabrakan (resep visual 3 baris tetap dipakai; batas katanya kini ≤3 kata untuk teks utama):

1. Judul ≤60 karakter (subjek utama harus selamat dalam ±40 karakter pertama untuk feed mobile).
2. Maksimal 2 kata all-caps per judul.
3. Judul TIDAK membocorkan twist/payoff episode.
4. Thumbnail: ≤3 kata, kata BERBEDA dari judul (tidak mengulang janji yang sama), satu wajah emosi.
5. Alur wajib tiap rilis: 10 kandidat judul+pasangan thumbnail → lint `title.py` (yt-package) → 3 terbaik diajukan ke user → user memilih final.
6. Cold open 15 detik pertama dinilai `hookscore.py` (yt-script) sebelum master dikunci.
7. Skor lint dicatat di paket rilis episode.

Keputusan user 2026-11-25 16:16: setiap render selesai, Muse membuat (1) caption FB dan (2) thumbnail yang "mencabik-cabik perasaan". Berlaku untuk semua episode berikutnya.

## Caption FB — format TETAP: Judul + 1 paragraf saja

- Judul: 1 kalimat pendek yang menusuk (pengakuan, penyesalan, atau kalimat ikonik tokoh yang dibalik maknanya). Maks ±10 kata.
- Paragraf: SATU paragraf, 3–5 kalimat pendek. Pola psikologi:
  1. Cermin: mulai dari kebiasaan/kesalahan penonton ("Kita sering…", "Kita malu…").
  2. Tusukan: fakta pengorbanan yang tidak terlihat (kalimat reversal episode itu).
  3. Pelajaran singkat dalam 1 kalimat.
  4. Tutup dengan pertanyaan reflektif yang personal dan mudah dijawab di komentar (memancing interaksi tanpa memaksa).
- Tidak panjang, tanpa hashtag berlebihan (maks 3 di akhir bila perlu), tanpa emoji berderet.

### Contoh terisi

**BEKAL-01 — Bekal Jam Empat Pagi**
Judul: Ibu Bilang Sudah Makan. Piringnya Selalu Kosong.
Paragraf: Kita malu membawa bekal sederhana, padahal di rumah ada ibu yang menahan lapar supaya kita kenyang. Ia bangun jam empat pagi, tersenyum, dan berkata sudah makan — padahal piringnya tak pernah terisi. Cinta terbesar memang sering terlihat paling biasa. Hari ini, sudahkah kamu bertanya: "Bu, sudah makan?"

**BEKAL-02 — Tangan Ibu**
Judul: "Nanti Ya, Nak" — Kalimat Paling Jujur dari Seorang Ibu
Paragraf: Setiap kita meminta sesuatu, ibu menjawab "nanti ya" sambil tersenyum — lalu diam-diam bekerja sampai tangannya pecah-pecah. "Nanti" dari ibu bukanlah penundaan; itu perjuangan yang tidak mau ia tunjukkan kepada anaknya. Ia tidak pernah bilang tidak punya, karena ia sedang berusaha mengubahnya menjadi punya. Masih ingat permintaan terakhirmu yang dijawab ibu dengan "nanti ya"?

## Thumbnail — resep TETAP

- Basis: frame adegan PAYOFF (paling emosional, wajah menangis terlihat jelas). Jangan pakai frame pembuka.
- Teks besar 3 baris di bagian atas, huruf tebal putih dengan garis tepi hitam; baris terakhir (pukulan emosinya) berwarna kuning. Awali dengan bilah aksen merah kecil di atas teks.
- Pola teks: [fakta ikonik] / [kondisi yang menyakitkan]… / [pukulan: akibatnya bagi "aku"/penonton]. Contoh: "IBU BILANG / SUDAH MAKAN… / PIRINGNYA KOSONG" dan "TANGAN IBU / PECAH-PECAH… / DEMI AKU".
- Gelapkan gradasi di belakang teks supaya terbaca di ukuran kecil; wajah dan objek kunci episode harus tetap terlihat.
- Ukuran 720×1280 JPG (<2 MB), dibuat dengan skrip PIL (font DejaVuSans-Bold); teks SELALU ditambah saat editing, tidak pernah di dalam klip.
