#!/usr/bin/env python3
"""
verify_video.py — gerbang verifikasi video ALA PEMUTAR (player-experience gate).

Lahir dari audit 2026-12-02 (lihat pipeline/AUDIT-TOOLS-CHECK.md): rakitan
BABAK01-PILOT stream-copy LOLOS semua QC lama (decode sekuensial 3.120 frame,
durasi format 130,256 dtk, SHA-256 cocok) padahal stream videonya hanya
66,67 dtk — pts runtuh sesudah ±50 dtk sehingga pemutar membekukan gambar
sementara suara jalan. Pemeriksa lama membaca file seperti DECODER; script
ini membaca file seperti PEMUTAR: per-stream, berbasis timestamp, dan
seek ke titik-titik di garis waktu.

Pemeriksaan:
  1. Stream video & audio ada.
  2. Durasi per-stream konsisten: |video - audio| <= 0,5 dtk dan
     |video - format| <= 0,5 dtk. (Durasi format diambil dari stream
     terpanjang — file rusak bisa "berdurasi" 130 dtk dari audionya saja.)
  3. pts video monoton naik (penurunan > 1 ms = GAGAL), pts frame terakhir
     ~= durasi stream video, dan tidak ada lompatan pts > 3x interval frame.
  4. Jumlah frame konsisten dengan durasi stream video x fps (±2%).
     (File rusak: 3.120 frame dimampatkan ke 66,67 dtk -> rasio 46,8 fps
     melawan fps nominal 24 -> GAGAL.)
  5. Probe seek ala pemutar: frame diekstrak pada 10%/50%/90% garis waktu
     format; ketiganya harus ADA dan SALING BERBEDA (MAD piksel abu-abu
     >= 1,0 antar pasangan berurutan) — ekor yang beku menghasilkan frame
     yang sama / tidak ada frame.
  6. Faststart: box `moov` harus muncul SEBELUM `mdat` (pengiriman chat /
     streaming progresif). File rusak stream-copy menaruh moov di akhir.

Keluar: ringkasan per-pemeriksaan [LOLOS]/[GAGAL] + VERDICT akhir.
Exit code 0 = LOLOS semua, 1 = ada GAGAL, 2 = error alat.

Pemakaian:
  python3 verify_video.py <file.mp4> [--json]
Hanya stdlib + ffprobe/ffmpeg lewat subprocess.
"""
import json, math, struct, subprocess, sys, tempfile
from pathlib import Path

TOL_STREAM = 0.5      # dtk, toleransi selisih durasi antar stream
TOL_COUNT = 0.02      # 2% toleransi jumlah frame vs durasi*fps
MAD_MIN = 1.0         # MAD minimum antar frame probe (skala 0-255)
EPS_PTS = 0.001       # dtk, penurunan pts di atas ini = tidak monoton


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe_json(path):
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
             "-of", "json", str(path)])
    if r.returncode != 0:
        raise RuntimeError(f"ffprobe gagal: {r.stderr[:300]}")
    return json.loads(r.stdout)


def frame_pts(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "frame=pts_time", "-of", "csv=p=0", str(path)])
    vals = []
    for line in r.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            vals.append(float(line))
        except ValueError:
            pass
    return vals


def extract_gray(path, t, w=160, h=90):
    """Ekstrak satu frame pada detik t (seek ala pemutar) sebagai raw abu-abu."""
    with tempfile.NamedTemporaryFile(suffix=".raw", delete=False) as tf:
        out = tf.name
    try:
        r = run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path),
                 "-frames:v", "1", "-vf", f"scale={w}:{h},format=gray",
                 "-f", "rawvideo", "-y", out])
        data = Path(out).read_bytes()
        if r.returncode != 0 or len(data) < w * h:
            return None
        return data[: w * h]
    finally:
        Path(out).unlink(missing_ok=True)


def mad(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def moov_before_mdat(path):
    with open(path, "rb") as f:
        data = f.read(1 << 20)
    pos = 0
    order = []
    while pos + 8 <= len(data):
        size = struct.unpack(">I", data[pos:pos + 4])[0]
        typ = data[pos + 4:pos + 8].decode("latin1", "replace")
        order.append(typ)
        if typ in ("moov", "mdat"):
            break
        if size < 8:
            break
        pos += size
    return order, ("moov" in order and ("mdat" not in order or order.index("moov") < order.index("mdat")))


def parse_fps(stream):
    # r_frame_rate dulu: avg_frame_rate dihitung DARI stream (nb_frames/durasi)
    # sehingga ikut rusak pada file ber-timestamp runtuh (kontrol negatif:
    # avg=46,77 padahal r_frame_rate=24 jujur). Urutan ini disengaja.
    for key in ("r_frame_rate", "avg_frame_rate"):
        v = stream.get(key) or ""
        if "/" in v:
            num, den = v.split("/", 1)
            try:
                num, den = float(num), float(den)
                if den and 5 <= num / den <= 120:
                    return num / den
            except ValueError:
                pass
    return None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if not args:
        print("pemakaian: verify_video.py <file.mp4> [--json]")
        return 2
    path = Path(args[0])
    if not path.exists():
        print(f"[GAGAL] file tidak ditemukan: {path}")
        return 2

    checks = []  # (nama, lolos: bool, detail)

    try:
        info = probe_json(path)
    except Exception as e:
        print(f"[GAGAL] {e}")
        return 2
    fmt_dur = float(info.get("format", {}).get("duration") or 0)
    streams = info.get("streams", [])
    vids = [s for s in streams if s.get("codec_type") == "video"]
    auds = [s for s in streams if s.get("codec_type") == "audio"]
    checks.append(("Stream video & audio ada", bool(vids) and bool(auds),
                   f"video={len(vids)} audio={len(auds)}"))
    if not vids:
        return report(path, checks, as_json)
    vs = vids[0]
    v_dur = float(vs.get("duration") or 0)
    a_dur = float(auds[0].get("duration") or 0) if auds else None
    fps = parse_fps(vs)

    # 2. Konsistensi durasi per-stream
    ok = abs(v_dur - fmt_dur) <= TOL_STREAM and (a_dur is None or abs(v_dur - a_dur) <= TOL_STREAM)
    det = f"format={fmt_dur:.3f} video={v_dur:.3f}" + (f" audio={a_dur:.3f}" if a_dur is not None else "")
    checks.append(("Durasi per-stream konsisten (±0,5 dtk)", ok, det))

    # 3. pts monoton + pts terakhir + lompatan
    pts = frame_pts(path)
    if pts:
        drops = [i for i in range(1, len(pts)) if pts[i] < pts[i - 1] - EPS_PTS]
        last = pts[-1]
        last_ok = abs(last - (v_dur - (1.0 / fps if fps else 0))) <= max(0.25, 2.0 / (fps or 24))
        max_gap = max((pts[i] - pts[i - 1] for i in range(1, len(pts))), default=0)
        gap_ok = (not fps) or max_gap <= 3.0 / fps
        ok = not drops and last_ok and gap_ok
        det = (f"frame={len(pts)} penurunan_pts={len(drops)}"
               + (f" (pertama di frame {drops[0]}: {pts[drops[0]-1]:.3f}->{pts[drops[0]]:.3f})" if drops else "")
               + f" pts_terakhir={last:.3f} lompatan_maks={max_gap:.3f}")
        checks.append(("pts monoton, pts terakhir ≈ durasi, tanpa lompatan liar", ok, det))
    else:
        checks.append(("pts monoton, pts terakhir ≈ durasi, tanpa lompatan liar", False, "tidak ada pts terbaca"))

    # 4. Jumlah frame vs durasi x fps
    n_frames = int(vs.get("nb_frames") or (len(pts) if pts else 0))
    if fps and v_dur:
        expected = v_dur * fps
        ratio = (len(pts) / v_dur) if v_dur else 0
        ok = abs(n_frames - expected) <= max(2, TOL_COUNT * expected)
        det = f"nb_frames={n_frames} durasi_video={v_dur:.2f} fps_nominal={fps:.2f} harapan={expected:.0f} rasio_aktual={ratio:.1f}fps"
        checks.append(("Jumlah frame konsisten dengan durasi × fps (±2%)", ok, det))
    else:
        checks.append(("Jumlah frame konsisten dengan durasi × fps (±2%)", False, "fps/durasi tidak terbaca"))

    # 5. Probe seek 10/50/90%
    probes = {}
    for pct in (10, 50, 90):
        probes[pct] = extract_gray(path, fmt_dur * pct / 100.0)
    missing = [p for p, d in probes.items() if d is None]
    if missing:
        checks.append(("Probe seek 10/50/90% — frame ada & bergerak", False,
                       f"frame tidak dapat diekstrak pada {missing}% garis waktu"))
    else:
        m1 = mad(probes[10], probes[50])
        m2 = mad(probes[50], probes[90])
        ok = m1 >= MAD_MIN and m2 >= MAD_MIN
        checks.append(("Probe seek 10/50/90% — frame ada & bergerak", ok,
                       f"MAD 10%~50%={m1:.2f} MAD 50%~90%={m2:.2f} (min {MAD_MIN})"))

    # 6. Faststart
    order, fs_ok = moov_before_mdat(path)
    checks.append(("Faststart (moov sebelum mdat)", fs_ok, f"urutan box: {'/'.join(order[:4])}"))

    return report(path, checks, as_json)


def report(path, checks, as_json):
    passed = all(c[1] for c in checks)
    if as_json:
        print(json.dumps({"file": str(path),
                          "checks": [{"nama": n, "lolos": ok, "detail": d} for n, ok, d in checks],
                          "verdict": "LOLOS" if passed else "GAGAL"}, indent=2, ensure_ascii=False))
    else:
        print(f"== verify_video: {path}")
        for n, ok, d in checks:
            print(f"[{'LOLOS' if ok else 'GAGAL'}] {n} — {d}")
        print(f"VERDICT: {'LOLOS' if passed else 'GAGAL'} ({sum(1 for c in checks if c[1])}/{len(checks)} pemeriksaan)")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
