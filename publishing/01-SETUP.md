# 01 — Setup: Koneksi, Kredensial, Akun

## Koneksi API

- Base URL: `https://zernio.com/api/v1`
- Konektor terdaftar: `custom.zernio` (dokumen: `~/workspace/custom-connectors/custom.zernio/CONNECTOR.md`)
- Skema autentikasi: `api_key` ditempatkan sebagai **Bearer header**; host terdaftar: `zernio.com` dan `media.zernio.com`.
- Mekanisme aman: helper mengimpor `dynamic_credentials.py` dari skill custom-connector-setup, yang memberi *surrogate* `hsurr:`; kredensial asli hanya ditukar masuk oleh sistem pada request yang disetujui ke host terdaftar. **API key tidak pernah ada di file, argumen perintah, env yang dicetak, atau log.**
- Uploader juga menerima env `ZERNIO_API_KEY` (fallback `ZERNIO_KEY`), `ZERNIO_YOUTUBE_ACCOUNT_ID`, opsional `ZERNIO_PLAYLIST_ID` dan `ZERNIO_API_BASE` — nilai tidak pernah dicetak.
- Redirect dinonaktifkan pada request terautentikasi.

## Riwayat API key (kenapa setup sekarang seperti ini)

Pada 2026-11-25 dua key salah masuk lebih dulu: key pertama menunjuk akun yang **ter-pause billing (HTTP 402)**, key kedua menunjuk akun orang lain (RameFrame/@jamady56). User memasukkan key yang benar lewat secure flow pukul 16:51; sejak itu akun di bawah ini yang sah. Diagnosis lengkap: `~/workspace/oddchapter/ZERNIO-403-DIAGNOSIS.md`.

## Akun terhubung (terverifikasi via GET /accounts, 2026-11-25 — sumber: `zernio-account.json`)

| Platform | Akun | ID akun Zernio | Status / izin |
|---|---|---|---|
| YouTube | **Last Drama** — @lastdrama-id, channel `UCsAOGcYHy7yO4WyOQSnNslA` | `6b06515792a922d567bca77b` | Aktif; `youtube.upload` OK |
| TikTok | **last drama** — @last_dramai | `6b06a136798a52380097232d` | Aktif; `video.publish`, `video.upload` |
| Facebook | Page **last drama** — page `1478292595370221` | `6b06e964f197de51405f90ad` | **TERPUTUS** (isActive=false sejak 2026-11-29; password berubah) — hanya user yang bisa reconnect di dashboard Zernio |

Catatan: CONNECTOR.md masih menyebut ID YouTube lama `6ae9fd7d6035f96af3cefd8c` dari set akun sebelum key benar — **jangan dipakai**. Yang berlaku adalah tabel di atas.

## Verifikasi koneksi (read-only, aman kapan saja)

```bash
python3 ~/workspace/custom-connectors/custom.zernio/bin/zernio_api.py accounts   # daftar akun + status aktif
python3 ~/workspace/custom-connectors/custom.zernio/bin/zernio_api.py posts      # daftar post terakhir
python3 ~/workspace/oddchapter/tools/upload_zernio_muse.py --check-accounts      # GET /accounts lewat uploader
```

Output helper diawali baris `HTTP 200` sebelum JSON.

## Reconnect

- **API key ditolak (401/403) padahal request benar**: panggil `credentials.request_api_access` dengan detail konektor di CONNECTOR.md + `"reconnect": true`, user memasukkan key baru lewat secure flow. Jangan pernah minta key ditempel di chat.
- **Facebook terputus**: bukan urusan API key — user reconnect manual di dashboard Zernio (login Page). Setelah itu verifikasi ulang dengan perintah `accounts` di atas sebelum mengirim potongan FB apa pun.
- **Billing Zernio (402)**: urusan user sepenuhnya; Muse tidak membayar.
