# Last Drama — Production System

Sistem produksi lengkap channel YouTube **Last Drama** (drama AI-video: serial anime "Ibu Pembantu" + film standalone anime "Di Usia 62 Tahun, Ia Ikut Lomba Masak Terakhir" [Revisi 3, target aktif]), disusun agar bisa dijalankan **multi-agen**: setiap agen mengambil pekerjaan dari log produksi dan titik resume yang tersimpan di repo ini.

**Agen yang mengambil alih: baca [`AGENTS.md`](AGENTS.md) dulu.** Di sana ada urutan baca wajib, standar rantai klip (jangkar frame-awal + gerbang angle/set terukur piksel, agar potongan frame masuk/keluar mulus tanpa terlihat terpotong), protokol QC, ritme batch, dan batas keras.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/` | Semua skill produksi: screenwriting (`sw-*`), `cinematic-director`, `cinematic-shot-direction` (angle & desain shot), `last-drama-director-post` (editing, musik, mixing), format `ai_anime_drama_*`, riset & pengelolaan YouTube (`yt-*`, TubeLab) |
| `pipeline/` | `PIPELINE.md` (standar produksi terkunci, termasuk cap roll 6/klip + gerbang verifikasi rakitan) + `CAPTION-THUMBNAIL.md` (gerbang kemasan: judul ≤60 karakter, thumbnail ≤3 kata, lint wajib) + `AUDIT-TOOLS-CHECK.md` (audit metode cek 2026-12-02) |
| `setup/` | Setup niche terkunci channel |
| `tools/` | `verify_video.py` — gerbang verifikasi rakitan (WAJIB exit 0 sebelum file ditunjukkan/diunggah/dikirim) |
| `productions/api-es/` | Eksperimen live-action realistis "Api & Es" — **ARSIP LOKAL, TIDAK DISINKRONKAN** (keputusan user 2026-12-02: "api es tidak perlu"; folder ini hanya berisi salinan lama sinkronisasi 2026-11-30, dokumen Api & Es yang lebih baru sengaja tidak di-push dan tetap di mesin produksi) |
| `productions/ibu-pembantu/` | Naskah EP1–EP4 + naskah cadangan Panti (basis EP5), log produksi & desain EP5, paket rilis EP4, kandidat EP05 Bimo–Vania |
| `productions/kompetisi/` | Film Kompetisi Masak V1–V4 (DIARSIPKAN — digantikan Revisi 3): naskah, bible visual, desain Seg1–12, log produksi Seg1–3 |
| `productions/stan-nomor-tujuh/` | Serial Stan Nomor Tujuh 54 episode (DIARSIPKAN — digantikan Revisi 3): naskah Musim 1, breakdown, bible visual, rencana + jadwal, desain & log pilot Ep01 |
| `productions/revisi3/` | **Target produksi aktif** — film standalone "Di Usia 62 Tahun, Ia Ikut Lomba Masak Terakhir": breakdown, bible visual, log produksi Babak 1–3. Naskah master PDF disimpan lokal (biner, tidak masuk repo) |
| `publishing/` | Uploader Zernio (`upload_zernio_muse.py`) + set dokumen setup/workflow/troubleshooting + `CARA-UPLOAD-KE-ZERNIO.md` (dok khusus cara upload) + template request |

## Status produksi saat repo dibuat (2026-11-30)

- **Ibu Pembantu EP1–EP4**: selesai & terbit di YouTube. EP5 berhenti di 24/72 klip (Segmen 1–4 selesai), DITUNDA user untuk memantau pertumbuhan channel; titik resume persis ada di log Segmen 5.
- **Api & Es** (short realistis 72 klip, uji audiens): sejak 2026-12-02 proyek ini DITUTUP user dan dokumennya tidak lagi disinkronkan ke repo ini — arsip lengkapnya tetap lokal di mesin produksi.

## Pembaruan sinkronisasi (2026-12-02)

- **Revisi 3 — TARGET AKTIF**: film standalone "Di Usia 62 Tahun, Ia Ikut Lomba Masak Terakhir" (12 babak, 111 klip). Babak 1 lolos gerbang user 2026-12-02 (pilot 130 dtk, teks in-video terbukti persis); Babak 2 tuntas; Babak 3 terpasang 3/10 saat sinkronisasi ini (menunggu jendela kuota generator). Aturan mengikat film ini: SEMUA teks dalam dunia video harus dihasilkan AI di dalam video dan terbaca benar (plakat, foto chef + keterangannya, spanduk, papan stan, sulaman celemek) — satu-satunya teks pascaproduksi yang boleh hanya SUBTITLE; urutan klip terkunci mengikuti naskah.
- **EP05 Panti terbit apa adanya** 2026-12-02 (Segmen 1–4 saja, ±4 menit, "BERSAMBUNG — Bagian 1").
- **Kompetisi V1–V4 dan Stan Nomor Tujuh DIARSIPKAN** — keduanya digantikan Revisi 3; dokumennya tetap di repo sebagai riwayat.
- **Api & Es DITUTUP** (user, 2026-12-02: "api es tidak perlu"): Segmen 1 V2 selesai tetapi user menilai visualnya tidak nyambung; proyek dihentikan dan dokumen Api & Es dikeluarkan dari sinkronisasi repo ini — berkas lokal tetap arsip, tidak dihapus.
- **Gerbang verifikasi baru**: `tools/verify_video.py` WAJIB exit 0 sebelum file apa pun ditunjukkan/diunggah/dikirim (lahir dari audit 2026-12-02: 13 metode cek lama, nol yang bisa melihat cacat timestamp rakitan).

File state yang sengaja TIDAK disimpan di repo: kredensial & ID akun Zernio, ledger terbit, file media (klip/master video), dan venv peralatan lokal.
