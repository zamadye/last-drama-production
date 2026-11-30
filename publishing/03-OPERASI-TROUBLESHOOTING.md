# 03 — Operasi, Verifikasi, Troubleshooting

## Verifikasi pasca-terbit (wajib setiap kirim)

1. Baca kembali status lewat helper read-only: `zernio_api.py posts` — cocokkan ID post, platform, dan status dengan respons saat kirim.
2. Buka URL YouTube/TikTok hasil post dan pastikan video yang terbit adalah master yang benar (judul + durasi + isi).
3. Pastikan entri baru tercatat di `~/workspace/oddchapter/published.json` (episode, SHA-256, zernio_post_id, status, platform).
4. Laporkan ke user dengan link — jangan pernah mengklaim terbit hanya dari respons POST.

## Insiden yang pernah terjadi (dan aturan yang lahir darinya)

| Tanggal | Insiden | Aturan sekarang |
|---|---|---|
| 2026-11-24 | PUT presigned gagal dengan klien HTTP bawaan | PUT wajib streaming via `curl --http1.1`; selalu HEAD-verify publicUrl sesudahnya |
| 2026-11-25 | Dua API key salah berturut-turut: akun billing-paused (402) dan akun orang lain (RameFrame) | Key hanya lewat secure flow; verifikasi `accounts` sebelum kirim pertama; diagnosis di `ZERNIO-403-DIAGNOSIS.md` |
| 2026-11-29 | Potongan EP02 terbit di TikTok dari **file yang salah** (master pra-V4); user yang menangkapnya | Sebelum `--send`: cocokkan SHA-256 request dengan master final yang sudah dilihat user. **Zernio API tidak bisa menarik/menghapus post TikTok yang sudah terbit** — pengganti diterbitkan sebagai post baru |
| 2026-11-29 | Facebook isActive=false (password Page berubah) | Cek status akun FB sebelum menyiapkan potongan FB; reconnect hanya oleh user di dashboard Zernio |
| Berjalan | Thumbnail PNG rawan error di Zernio | Thumbnail selalu JPG ≤2 MB |

## Gejala → tindakan

- **401/403**: pertama cek request (apakah lewat helper/surrogate, host terdaftar, penempatan Bearer benar). Bila request terbukti benar dan tetap ditolak → reconnect key via secure flow (lihat 01). Jangan mengulang kirim membabi buta.
- **402 (billing)**: berhenti. Itu wilayah user; tawarkan pekerjaan lain yang tidak menyentuh Zernio.
- **Kirim gagal/timeout di tengah**: JANGAN langsung kirim ulang. Baca state dulu (`posts` + `published.json`) — request pertama mungkin sebenarnya berhasil. Idempotency-Key membuat retry POST /posts aman dalam 24 jam untuk master+judul yang sama.
- **Status post "publishing"**: tunggu dan verifikasi ulang lewat `posts`; jangan buat post kedua.
- **Duplikat ditolak gerbang**: itu gerbang bekerja. `--force` hanya bila user memang menyengaja (mis. versi perbaikan resmi menggantikan versi lama).

## Batas-batas yang diketahui

- Zernio **tidak bisa** unpublish post TikTok yang sudah live, dan tidak bisa menyetel **Related Video** Shorts maupun **pin komentar** — keduanya manual di YouTube Studio oleh user (uploader hanya bisa mengirim firstComment saat post dibuat).
- Satu `POST /posts` bisa multi-platform, tetapi aturan distribusi channel ini membatasi video penuh ke YouTube saja.
- Helper `zernio_api.py` read-only; semua penulisan hanya lewat uploader.
- Catatan basi yang harus diabaikan: CONNECTOR.md menyebut ID akun YouTube lama dan kalimat "uploader belum teruji ke API live" (itu ditulis sebelum terbitan pertama 2026-11-25; sejak itu belasan post terbit ujung-ke-ujung — BEKAL-01/02/03, EP01–EP04 + Shorts-nya, Geng Sebelah Part 1).

## Keamanan

- Kredensial hanya di koneksi terdaftar (surrogate) atau env; tidak pernah dicetak, tidak pernah di file/chat/log.
- Request terautentikasi: redirect mati. PUT presigned: tanpa kredensial secara desain.
- Akses akun bersifat sesuai tugas: membaca daftar akun/post untuk verifikasi adalah bagian workflow; menerbitkan hanya atas paket rilis yang sudah dilihat user.
