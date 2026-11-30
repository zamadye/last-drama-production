# BUILD EP04 — "Ibu Pergi Jam 5 Pagi" (Serial Ibu Pembantu)

Laporan produksi format §22 (Skill Director & Post-Production). Semua angka di bawah adalah hasil pengukuran aktual atas berkas final; tidak ada klaim QC yang tidak dilakukan.

## Berkas keluaran

| Item | Nilai |
|---|---|
| Master | `ep4/EP4-FULL.mp4` |
| Durasi final | **719,21 dtk (11:59,2)** — 17.261 frame @ 24 fps |
| Resolusi / codec | 1280×720, H.264 (CRF 19), AAC 48 kHz stereo 192 kbps |
| Ukuran berkas | 182.968.282 byte (±174,5 MiB) |
| SHA-256 | `7a544088e12b1c2d157a2202b07397ce23137f8ed8f79daea1e11fec8d7f7fc0` |
| Decode penuh | 0 error |
| Backup Google Drive | **Berhasil** — `EP4-FULL.mp4`, ukuran identik 182.968.282 byte: https://drive.google.com/file/d/1_5S9xYFGus7D10vEljf8uv44a3GWeaWI/view?usp=drivesdk |
| Status tayang | **BELUM diunggah ke mana pun** — menunggu user melihat master dulu (tahap thumbnail/caption FB/Shorts/upload terpisah) |

## 1. Klip sumber / diterima / ditolak (seluruh produksi)

- Klip terpasang di master: **72/72** (12 segmen × 6 klip).
- Segmen 2–12: **106 generate → 66 terpasang, 40 ditolak** di gerbang QC produksi (tolak karena: restage total/sambungan patah, mulut tertukar, subtitle generator terbakar, vokalisasi di luar naskah, drift kunci tokoh, fade generator, kata dialog hilang).
- Segmen 1: kampanye multi-ronde (ronde sambungan + ronde 2); terpasang K1, K2 ronde-2 try2, K3 ronde-2 try2, K4 try2, K5 try2, K6 try1. Catatan segmen tidak mencatat satu angka total generate Segmen 1, jadi angka itu **tidak dikarang di sini** — rincian per percobaan ada di `PRODUKSI-SEG1*.md`.
- Rincian try terpasang per segmen tercatat lengkap di `PRODUKSI-SEG2.md` … `PRODUKSI-SEG12.md`.

## 2. Koreksi kontinuitas pada tahap perakitan

- **Color matching terukur (hanya item yang ditandai catatan produksi; tanpa grade artistik ulang):**
  - Seg11 sambungan internal K4→K5 (pergeseran tona hangat): K5 dinaikkan `eq brightness +0,02` (dikalibrasi lewat pengukuran YAVG berulang). Hasil di master: K4-end Y 126,9 vs K5-start Y 126,9 → **ΔY 0,0** (sebelum koreksi −2,1).
  - Seg12 sambungan internal K3→K4: K4 dinaikkan `eq brightness +0,026`. Hasil di master: K3-end Y 156,5 vs K4-start Y 157,3 → **ΔY +0,8** (sebelum koreksi −4,4).
  - Kroma kedua sambungan ≤1,5/255 sebelum dan sesudah — tidak disentuh.
- Tidak ada koreksi geometri/posisi pada tahap ini; seluruh gerbang sambungan (sudut kamera + set identik) sudah diputuskan pada tahap produksi per klip.

## 3. Keputusan editing

- Gabungan 12 berkas segmen dengan **potongan lurus saja, tanpa dissolve** (concat), urutan Seg1→Seg12.
- Audio segmen tidak digabung sebagai MP4 mentah: parameter audio antar-segmen heterogen (24 kHz mono / 44,1 kHz mono / 48 kHz mono / 48 kHz stereo) dan concat demuxer terbukti merusak decoding (tingkat error 0,73 pada uji). Rute final: setiap segmen diekstrak ke WAV PCM 48 kHz stereo, dipangkas persis ke durasi videonya, lalu digabung — audio dialog master kontinu tanpa celah.
- Normalisasi fps menambah total **+6 frame** di seluruh master (719,21 vs 718,96 rencana); setiap segmen di-reset titik nolnya sehingga geser di dalam segmen ≤ ±3 frame — tidak terasa dan tidak menggeser sinkron caption secara berarti.
- **Caption terbakar**: 101 event dari `ep4/EP4.ass` (gaya sama dengan EP03: Noto Sans 42, putih, outline 3, bawah-tengah, margin aman ponsel). Waktu caption diturunkan dari penyelarasan whisper (small + word-timestamps + VAD) terhadap naskah — caption mengikuti **audio aktual**; lihat §6.
- **Penanda "SATU BULAN KEMUDIAN"** (mandat naskah Seg12): teks editing di atas gambar (bukan kartu hitam), huruf kapital putih tepi hitam, atas-tengah, tampil 659,46–662,96 dtk dengan fade in/out 0,5 dtk. Terverifikasi visual.
- **Fade-out penutup** 1,2 dtk di akhir episode (naskah: FADE OUT) pada video + audio; klip penutup Seg12K6 sendiri tidak mengandung fade generator.
- Kejadian render: render pertama terputus pada 97,8% oleh restart runtime (berkas tanpa atom moov, tidak dapat dipakai). Berkas rusak dihapus dan master **di-render ulang penuh** dari nol; berkas final di atas adalah hasil render kedua (rc 0).

## 4. Musik — daftar cue + lisensi

Bed piano kontinu di seluruh master, mengikuti desain MUS per segmen di naskah. Level relatif terhadap staging bed (lihat §5); crossfade antar-cue 2 dtk.

| Cue | Waktu master (dtk) | Level | Tema |
|---|---|---|---|
| CUE-01 | 0,00–60,12 | −5,0 dB | MUS-04 Isolation |
| CUE-02 | 60,12–110,17 | −1,0 dB | MUS-01 Mother's Theme (variasi ringan) |
| CUE-03 | 110,17–120,17 | −5,0 dB | MUS-04 Isolation |
| CUE-04 | 120,17–140,17 | −4,0 dB | MUS-05 Suspicion |
| CUE-05 | 140,17–160,21 | −3,0 dB | MUS-05 → MUS-02 |
| CUE-06 | 160,21–180,21 | −2,0 dB | MUS-02 Hidden Injustice |
| CUE-07 | 180,21–210,25 | −3,0 dB | MUS-05 Suspicion |
| CUE-08 | 210,25–240,25 | −1,0 dB | MUS-06 Truth Revealed |
| CUE-09 | 240,25–300,29 | −0,5 dB | MUS-06 (berkembang) |
| CUE-10 | 300,29–340,29 | −3,0 dB | MUS-02 Hidden Injustice |
| MUS-08b | 340,29–350,29 | bed dibungkam | MUS-08 Silence — kalimat kunci Seg6K5 |
| CUE-11 | 350,29–360,33 | −2,0 dB | MUS-03 Family Pressure |
| CUE-12 | 360,33–390,38 | −2,0 dB | MUS-03 Family Pressure |
| CUE-13 | 390,38–400,38 | −4,0 dB | MUS-04 Isolation |
| CUE-14 | 400,38–410,38 | −2,5 dB | MUS-04 → MUS-06 |
| CUE-15 | 410,38–420,38 | −1,0 dB | MUS-06 Truth Revealed |
| CUE-16 | 420,38–470,42 | 0,0 dB | MUS-06 (lepas) |
| CUE-17 | 470,42–480,42 | −1,0 dB | MUS-07 Dignity Restored |
| CUE-18 | 480,42–539,75 | 0,0 dB | MUS-01 Mother's Theme (penuh tertahan) |
| CUE-19 | 539,75–549,75 | −2,0 dB | MUS-07 (masuk) |
| CUE-20 | 549,75–589,75 | −1,0 dB | MUS-07 Dignity Restored |
| MUS-08c | 589,75–599,75 | bed −28 dB | MUS-08 (versi lembut — naskah: "musik piano sejenak", Seg10K6) |
| CUE-21 | 599,75–649,75 | −1,0 dB | MUS-07 (ringan) |
| CUE-22 | 649,75–658,96 | 0,0 dB | MUS-01 (menyatu) |
| CUE-23 | 658,96–718,96 | 0,0 dB | MUS-01 + MUS-07 menyatu; fade final ke 719 dtk |
| MUS-08a | 30,00–40,12 | bed dibungkam | MUS-08 Silence — pembacaan surat Seg1K4 |

Catatan MUS-08: yang dibungkam hanya **bed tambahan**; audio bawaan klip (nada ruang/suara) tetap berjalan, sehingga master tidak pernah hening total — pola yang sama dengan EP03 dan sudah disetujui user. Fade musik akhir mengikuti fade-out episode.

**Status lisensi bed:** bed adalah **sintesis piano generatif lokal yang dibuat untuk serial ini** — berkas `ep4/work_build/bed.wav`, dihasilkan oleh `ep4/work_build/build_bed_ep4.py` (progresi Am–F–C–G, diadaptasi dari generator EP03 `ep3/work_build/gen_bed.py`). Komposisi orisinal, tanpa rekaman pihak ketiga, **bebas lisensi**. Seluruh musik/ambience lain di master adalah **audio bawaan klip** sesuai aturan serial (keputusan user: audio bawaan, bukan VO mandiri).

## 5. Mixing — angka terukur

- **Ducking dua tingkat (aturan user 2026-11-29):** jendela dialog diturunkan dari segmen VAD whisper per segmen (padding −0,10/+0,25 dtk, rampa halus ±0,45 dtk, tanpa pumping). Di dalam jendela dialog bed turun **−8 dB** dari level cue-nya; di luar dialog bed pada level cue penuh (sedikit lebih tinggi, sesuai aturan).
- Staging: level bed terbuka disetarakan dengan RMS dialog (referensi dialog terukur −22,30 dBFS pada sampel Seg6; bed mentah −19,70 dBFS → staging −24,6 dB). Verifikasi terukur pada `bed_cues.wav`: bed di bawah dialog (sampel Seg9K1) −51,05 dBFS vs dialog −26,57 dBFS (bed ±24 dB di bawah dialog — terdengar, tidak menutupi); bed terbuka (sampel Seg8K6) −45,81 dBFS; jendela MUS-08a/b bed = nol digital; MUS-08c bed −72,56 dBFS.
- Rantai final: dialog + bed (amix normalize=0) → gain +4,75 dB → fade-out 1,2 dtk → limiter 0,86.
- **Hasil pada berkas final `EP4-FULL.mp4` (terukur): −15,87 LUFS terintegrasi, true peak −1,07 dBTP, LRA 20,30 LU** — di dalam target −14…−16 LUFS dan ≤ −1 dBTP. Dialog tetap prioritas di seluruh episode.

## 6. Verifikasi dialog master (whisper)

Metode: faster-whisper model **small + word_timestamps + VAD aktif** (venv `~/whisper-venv`) atas jalur dialog rakitan yang persis menjadi audio master, per segmen, lalu penyelarasan urutan terhadap 101 baris dialog naskah.

- **Hasil: 101/101 baris dialog hadir, lengkap, dan berurutan.** Segmen ucapan tak terjelaskan: **0** (klip hening Seg8K6, Seg10K6, Seg12K6 terkonfirmasi tanpa ucapan).
- 12 baris sempat berskor selaras <0,85; semuanya terverifikasi terhadap teks whisper mentah + catatan produksi sebagai **artefak ejaan ASR semata** (mis. "nene/mah" untuk "Nenek, Ma", "jatual" untuk "jadwal", "Na" untuk "Nak") — isi dan urutan utuh.
- **Satu ambiguitas terdokumentasi:** Seg3K4, Vania "Mak tahu Ibu mau ke mana?" — dua kali jalan whisper membaca "Mau/Matau tahu". QC lip-sync tahap produksi menyatakan baris terucap benar (artefak ASR); **caption mengikuti naskah**. Bila user mendengar lain saat menonton, titik ini yang pertama diperiksa (master 03:14–03:17).
- Titik kunci terverifikasi silang terhadap catatan produksi: kalimat kunci Seg6K5 di master **341,41–349,59**; kalimat syarat Seg9K6 **530,92–538,37**; kalimat penutup Seg12K5 **699,83–705,59**; baris surat Seg1K4 **34,17–35,83** dan **38,87–39,75**.
- Cek visual titik pada master: caption terbaca benar di t=3,5 (baris pertama), 345 (kalimat kunci), 532 (Seg9K6), 661 (Seg12K1 + penanda satu bulan), 702 (kalimat penutup). **Blackdetect:** satu-satunya ruas hitam adalah ekor fade-out akhir (718,83–719,17) — tidak ada kartu hitam di 30 detik pertama maupun di tengah. **Freezedetect (≥2 dtk): tidak ada.**
- Yang **tidak** diklaim: pemeriksaan mulut penutur frame-per-frame ulang atas master utuh tidak dilakukan pada tahap perakitan — QC lip-sync per klip adalah milik tahap produksi (catatan segmen) dan penilai akhir tetap mata user.

## 7. Keterbatasan tersisa (semua cacat tercatat dari 12 catatan segmen — tidak ada yang disembunyikan)

**A. Kelas mulut non-penutur terbuka sesaat** (bukan tertukar; penutur sebenarnya terverifikasi whisper + visual di produksi): Seg1K6 (Vania, 2 frame), Seg5K6, Seg9K4, Seg9K5, Seg10K5, Seg11K4.
**B. Teks ter-render generator di dalam gambar** (kelas artefak yang dicatat, bukan penolakan): Seg1 kalender bertuliskan "Vania"; Seg3K4 label tablet "Vang 32"; Seg4 poster berisi teks bocoran prompt "SUSTER DEWI"; Seg8 teks buku ("Kamus…", sampul "Bu Lastri", "DONOR DARAH" terbalik, "JADWAL DONOR"); Seg9K6/Seg12K2 manset tensimeter bertuliskan "Bimo"; Seg11 label toples "Kopi"/"Sasa"; jadwal kulkas sebagian terbaca "Bu Lastri" (isi tidak utuh terbaca).
**C. Drift kostum/properti minor:** Seg3 tablet berubah biru→hitam; dress bunga tipis Lastri sesaat di Seg3K3 dan Seg11K1–K2; Seg7K1 kacamata sesaat terpakai di mata; Seg9K5 duplikasi kacamata di tengah klip (keadaan keluar benar); Seg10K1 duplikasi kacamata sesaat di leher saat menunduk lalu pulih; Seg11K3 selembar kertas ketiga muncul di kulkas (magnet oranye; isi konsisten); Seg11K6 gagang telepon berubah krem menyerupai telepon rumah; Seg12K1 ikat kepang kiri Nara kemerahan sesaat; Seg11K1–K2 kumis tipis Bimo (drift wajah ringan).
**D. Sambungan lebar yang lolos hanya lewat verifikasi visual penuh** (standar rantai terkunci): Seg8 K1→K2 diff 13,89/255 (terlebar di EP04); Seg11 K4→K5 12,46 dan Seg12 K3→K4 11,31 (keduanya pergeseran tona — sudah dikoreksi terukur di master, lihat §2); Seg5 rentang 5,42–5,52; Seg6 K1→K2 6,76.
**E. Penyimpangan staging/desain yang tercatat:** Seg6 Vania di luar frame pada K2–K6 (reaksinya hanya bahu/tangan); Seg10K3 memakai push-in termotivasi menggantikan kamera statis pada desain shot; Seg2 beat telur gosong terbaca lemah secara visual (asap tipis); Seg12K5 keluarga di latar koridor tidak terbaca spesifik sebagai keluarga (pasien umum); Seg10K6 amplop wasiat berbingkai terlihat tetapi tidak terbaca sebagai amplop wasiat spesifik; Seg1K4 ±1,5 dtk pertama baris pertama terucap saat Bimo masih menoleh (profil penuh tercapai di tengah baris).
**F. Trim fade generator (sudah diterapkan di berkas segmen, terdokumentasi):** Seg9K6 dipangkas 16 frame; Seg11K6 dipangkas 19 frame (fade-ke-putih).
**G. Dokumentasi parsial:** Seg7K2 sudut kamera membatasi dokumentasi mulut Suster Dewi (baris terverifikasi whisper; risiko tercatat di catatan segmen).
**H. Master:** +6 frame normalisasi fps (§3) — tidak berdampak pada isi.

## 8. Berkas kerja

`ep4/EP4.ass` (caption), `ep4/work_build/` (bed + cue sheet `cue_sheet_ep4.json`, envelope ducking, `audio_final.wav`, hasil whisper `whisper_master.json`, penyelarasan `align_ep4.json`, peta caption `caption_map.json`, skrip render `render_master.py`, frame QC `work_build/qc/`).
