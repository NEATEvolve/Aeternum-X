#!/usr/bin/env python3
"""Extract audio and generate spectrogram diagnostics for Arcana Aeternum clips.

Reproduces the 2026-12-06 audit of @arcana.aeternum's "HEAR THE WIND." video,
including stereo-difference (L - R) check, full linear/log spectrograms,
zoomed pyramid view, broadband-subtracted view, and HE-AACv2 SBR QMF shift
verification.
"""

from __future__ import annotations

import argparse
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage, signal
from scipy.io import wavfile

QMF_BAND_HZ = 44100.0 / 64.0  # 689.0625 Hz for 44.1 kHz HE-AACv2 SBR


def find_ffmpeg(explicit: str | None) -> str:
    if explicit:
        return explicit
    on_path = shutil.which("ffmpeg")
    if on_path:
        return on_path
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError as exc:
        raise RuntimeError(
            "ffmpeg not found on PATH and imageio-ffmpeg is not installed. "
            "Pass --ffmpeg <path> or install imageio-ffmpeg."
        ) from exc


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_wav(ffmpeg: str, video: pathlib.Path, wav_out: pathlib.Path) -> tuple[int, np.ndarray]:
    cmd = [ffmpeg, "-hide_banner", "-y", "-i", str(video), "-vn", "-c:a", "pcm_s16le", str(wav_out)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed ({proc.returncode}):\n{proc.stderr}")
    return wavfile.read(wav_out)


def save_full_spectrogram(
    out_path: pathlib.Path,
    mono: np.ndarray,
    diff: np.ndarray | None,
    sr: int,
) -> None:
    has_stereo = diff is not None and float(np.max(np.abs(diff))) > 1e-4
    rows = 3 if has_stereo else 2
    fig, axes = plt.subplots(rows, 1, figsize=(16, 4 * rows), dpi=150)

    f, t, sxx = signal.spectrogram(mono, fs=sr, window="hann", nperseg=2048, noverlap=1792)
    sdb = 10.0 * np.log10(sxx + 1e-12)
    vmin = float(np.percentile(sdb, 10))
    vmax = float(np.max(sdb))

    axes[0].pcolormesh(t, f, sdb, shading="auto", cmap="magma", vmin=vmin, vmax=vmax)
    axes[0].set_title(f"Full Mono Spectrogram (Linear 0–{sr // 2} Hz | sr={sr} Hz)")
    axes[0].set_ylabel("Frequency (Hz)")
    axes[0].set_xlabel("Time (s)")

    axes[1].pcolormesh(t, f[1:], sdb[1:], shading="auto", cmap="inferno", vmin=vmin, vmax=vmax)
    axes[1].set_yscale("log")
    axes[1].set_ylim(20, sr // 2)
    axes[1].set_title("Full Mono Spectrogram (Log Hz)")
    axes[1].set_ylabel("Frequency (Hz, log)")
    axes[1].set_xlabel("Time (s)")

    if has_stereo and diff is not None:
        fd, td, sxd = signal.spectrogram(diff, fs=sr, window="hann", nperseg=2048, noverlap=1792)
        sddb = 10.0 * np.log10(sxd + 1e-12)
        axes[2].pcolormesh(
            td,
            fd,
            sddb,
            shading="auto",
            cmap="viridis",
            vmin=float(np.percentile(sddb, 10)),
            vmax=float(np.max(sddb)),
        )
        axes[2].set_title("Stereo Difference (L - R) Spectrogram — Pure Mono Drop Identifies Spliced Audio")
        axes[2].set_ylabel("Frequency (Hz)")
        axes[2].set_xlabel("Time (s)")

    plt.tight_layout()
    plt.savefig(out_path)
    plt.close(fig)


def save_zoom_and_denoised(
    closeup_path: pathlib.Path,
    denoised_path: pathlib.Path,
    mono: np.ndarray,
    sr: int,
    t_start: float,
    t_end: float,
    f_min: float,
    f_max: float,
) -> None:
    i0 = max(0, int(t_start * sr))
    i1 = min(len(mono), int(t_end * sr))
    seg = mono[i0:i1]
    if len(seg) < 1024:
        raise ValueError(f"Window [{t_start}, {t_end}] is too short ({len(seg)} samples).")

    f, tt, sxx = signal.spectrogram(seg, fs=sr, window="hann", nperseg=1024, noverlap=980)
    db = 10.0 * np.log10(sxx + 1e-12)
    mask = (f >= f_min) & (f <= f_max)
    ff = f[mask]
    z = db[mask]

    # Single clean close-up
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=160)
    ax.pcolormesh(
        tt + t_start,
        ff,
        z,
        shading="auto",
        cmap="inferno",
        vmin=float(np.percentile(z, 20)),
        vmax=float(np.percentile(z, 99.7)),
    )
    ax.set_title(f"Spectrogram Close-Up ({t_start:.1f}–{t_end:.1f} s, {f_min/1000:.1f}–{f_max/1000:.1f} kHz)")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Frequency (Hz)")
    plt.tight_layout()
    plt.savefig(closeup_path)
    plt.close(fig)

    # 3-panel comparison subtracting vertical broadband noise (e.g., paper slide SFX)
    col_bg = ndimage.percentile_filter(z, percentile=35, size=(65, 1))
    z_clean = z - col_bg
    z_local = z - ndimage.median_filter(z, size=(31, 31))

    fig, axes = plt.subplots(1, 3, figsize=(19, 6.8), dpi=160)
    axes[0].pcolormesh(
        tt + t_start,
        ff,
        z,
        shading="auto",
        cmap="gray",
        vmin=float(np.percentile(z, 22)),
        vmax=float(np.percentile(z, 99.6)),
    )
    axes[0].set_title("Raw Linear Spectrogram")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Frequency (Hz)")

    axes[1].pcolormesh(tt + t_start, ff, z_clean, shading="auto", cmap="magma", vmin=0, vmax=20)
    axes[1].set_title("Column Broadband Subtracted (Paper-Slide Removed)")
    axes[1].set_xlabel("Time (s)")

    axes[2].pcolormesh(tt + t_start, ff, z_local, shading="auto", cmap="gray", vmin=-2, vmax=15)
    axes[2].set_title("Local 2D High-Pass (Text / Symbol Check)")
    axes[2].set_xlabel("Time (s)")

    plt.tight_layout()
    plt.savefig(denoised_path)
    plt.close(fig)


def report_sbr_peaks(mono: np.ndarray, sr: int, t_a: float, t_b: float) -> None:
    i0, i1 = int(t_a * sr), int(t_b * sr)
    if i1 <= i0 or i1 > len(mono):
        return
    f, _, sxx = signal.spectrogram(mono[i0:i1], fs=sr, window="hann", nperseg=2048, noverlap=1792)
    prof = (10.0 * np.log10(sxx + 1e-12)).mean(axis=1)
    pks, _ = signal.find_peaks(prof, prominence=4.5, distance=18)
    freqs = [float(f[p]) for p in pks if f[p] > 1000]
    print(f"horizontal_peaks_{t_a:.1f}_{t_b:.1f}s:")
    for pk in pks:
        if f[pk] > 1000:
            print(f"  {f[pk]:7.1f} Hz  ({prof[pk]:6.2f} dB)")
    if sr == 44100:
        shift_8 = 8 * QMF_BAND_HZ
        shift_14 = 14 * QMF_BAND_HZ
        print(f"sbr_qmf_reference: 8_bands={shift_8:.3f} Hz, 14_bands={shift_14:.3f} Hz")
        for base in freqs:
            if base > 5500:
                continue
            for label, shift in (("+8_QMF", shift_8), ("+14_QMF", shift_14)):
                target = base + shift
                matches = [x for x in freqs if abs(x - target) <= 25.0]
                if matches:
                    print(f"  match {base:7.1f} Hz {label} -> {matches[0]:7.1f} Hz (err={matches[0]-target:+.2f} Hz)")


def save_clean_subtraction(
    panel_path: pathlib.Path,
    isolated_path: pathlib.Path,
    mixed_mono: np.ndarray,
    clean_mono: np.ndarray,
    sr: int,
    t_start: float,
    t_end: float,
    f_min: float,
    f_max: float,
) -> None:
    """Align a bare envelope-SFX clip against a mixed clip and isolate added audio."""
    i0 = max(0, int(max(0.0, t_start - 0.5) * sr))
    i1 = min(len(mixed_mono), int(t_end * sr))
    dl_win = mixed_mono[i0:i1]
    probe_len = min(len(dl_win), int(8.0 * sr))
    corr = signal.correlate(clean_mono, dl_win[:probe_len], mode="valid", method="fft")
    lag = int(np.argmax(corr))
    clean_aligned = clean_mono[lag : lag + len(dl_win)]
    n = min(len(dl_win), len(clean_aligned))
    dl_a = dl_win[:n]
    cl_a = clean_aligned[:n]

    alpha = float(np.dot(dl_a, cl_a) / (np.dot(cl_a, cl_a) + 1e-12))
    xcorr = float(np.dot(dl_a, cl_a) / (np.linalg.norm(dl_a) * np.linalg.norm(cl_a) + 1e-12))
    resid = dl_a - alpha * cl_a
    t_offset = i0 / sr
    print(
        f"clean_sub_align: clean_start_s={lag/sr:.5f} lag_vs_mixed_s={(lag-i0)/sr:+.5f} "
        f"corr={xcorr:.6f} alpha={alpha:.4f} resid_rms={float(np.sqrt(np.mean(resid**2))):.5f}"
    )

    f, tt, s_dl = signal.spectrogram(dl_a, fs=sr, window="hann", nperseg=1024, noverlap=980)
    _, _, s_cl = signal.spectrogram(cl_a, fs=sr, window="hann", nperseg=1024, noverlap=980)
    _, _, s_res = signal.spectrogram(resid, fs=sr, window="hann", nperseg=1024, noverlap=980)
    db_dl = 10.0 * np.log10(s_dl + 1e-12)
    db_cl = 10.0 * np.log10(s_cl + 1e-12)
    db_res = 10.0 * np.log10(s_res + 1e-12)
    db_ratio = db_dl - db_cl

    t_ax = tt + t_offset
    m_full = (f >= 500.0) & (f <= min(16500.0, sr / 2))
    fig, axes = plt.subplots(2, 2, figsize=(17, 11), dpi=160)
    axes[0, 0].pcolormesh(t_ax, f[m_full], db_dl[m_full], shading="auto", cmap="inferno",
                          vmin=float(np.percentile(db_dl[m_full], 18)), vmax=float(np.percentile(db_dl[m_full], 99.7)))
    axes[0, 0].set_title("Mixed Clip (Envelope SFX + Spectrogram)")
    axes[0, 0].set_xlim(t_start, t_end); axes[0, 0].set_ylabel("Hz")

    axes[0, 1].pcolormesh(t_ax, f[m_full], db_cl[m_full], shading="auto", cmap="inferno",
                          vmin=float(np.percentile(db_cl[m_full], 18)), vmax=float(np.percentile(db_cl[m_full], 99.7)))
    axes[0, 1].set_title("Aligned Clean Reference (Bare Envelope SFX)")
    axes[0, 1].set_xlim(t_start, t_end)

    axes[1, 0].pcolormesh(t_ax, f[m_full], db_res[m_full], shading="auto", cmap="inferno",
                          vmin=float(np.percentile(db_res[m_full], 20)), vmax=float(np.percentile(db_res[m_full], 99.7)))
    axes[1, 0].set_title(f"Time-Domain Residual (Mixed − {alpha:.2f} × Clean)")
    axes[1, 0].set_xlim(t_start, t_end); axes[1, 0].set_ylabel("Hz"); axes[1, 0].set_xlabel("Time (s)")

    axes[1, 1].pcolormesh(t_ax, f[m_full], db_ratio[m_full], shading="auto", cmap="magma", vmin=0, vmax=28)
    axes[1, 1].set_title("Spectral Ratio (Mixed dB − Clean dB) — Isolated Art")
    axes[1, 1].set_xlim(t_start, t_end); axes[1, 1].set_xlabel("Time (s)")

    plt.tight_layout()
    plt.savefig(panel_path)
    plt.close(fig)

    m_hero = (f >= f_min) & (f <= f_max)
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=170)
    ax.pcolormesh(t_ax, f[m_hero], db_ratio[m_hero], shading="auto", cmap="inferno", vmin=-1, vmax=28)
    ax.set_xlim(t_start, t_end)
    ax.set_title("Isolated Spectrogram via Clean-SFX Subtraction (Mixed dB − Clean dB)")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Frequency (Hz)")
    plt.tight_layout()
    plt.savefig(isolated_path)
    plt.close(fig)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=pathlib.Path, help="Path to input video or audio file")
    parser.add_argument("--out-dir", type=pathlib.Path, default=pathlib.Path("."), help="Output directory for PNG plots")
    parser.add_argument("--ffmpeg", default=None, help="Explicit path to ffmpeg executable")
    parser.add_argument("--start", type=float, default=20.5, help="Zoom start time in seconds (default: 20.5)")
    parser.add_argument("--end", type=float, default=28.9, help="Zoom end time in seconds (default: 28.9)")
    parser.add_argument("--fmin", type=float, default=1000.0, help="Zoom min frequency in Hz (default: 1000)")
    parser.add_argument("--fmax", type=float, default=13500.0, help="Zoom max frequency in Hz (default: 13500)")
    parser.add_argument("--sbr-window", nargs=2, type=float, default=[26.8, 27.8], metavar=("T0", "T1"),
                        help="Clean horizontal-bar window for HE-AACv2 SBR peak check (default: 26.8 27.8)")
    parser.add_argument("--subtract-clean", type=pathlib.Path, default=None,
                        help="Optional bare-envelope clip to align & subtract (isolates added spectrogram)")
    args = parser.parse_args()

    if not args.input.is_file():
        print(f"error: input file not found: {args.input}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    ffmpeg = find_ffmpeg(args.ffmpeg)

    print(f"input={args.input.name} bytes={args.input.stat().st_size} sha256={sha256_file(args.input)}")
    with tempfile.TemporaryDirectory() as tmp:
        wav_path = pathlib.Path(tmp) / "audio.wav"
        sr, data = extract_wav(ffmpeg, args.input, wav_path)

    if data.ndim == 2:
        left = data[:, 0].astype(np.float64) / 32768.0
        right = data[:, 1].astype(np.float64) / 32768.0
        mono = 0.5 * (left + right)
        diff = left - right
    else:
        mono = data.astype(np.float64) / 32768.0
        diff = None

    dur = len(mono) / sr
    print(f"audio_sr={sr} channels={data.shape[1] if data.ndim == 2 else 1} duration_s={dur:.3f}")

    if diff is not None:
        i_split = min(len(diff), int(args.start * sr))
        pre_diff = float(np.sqrt(np.mean(diff[:i_split] ** 2))) if i_split > 0 else 0.0
        post_diff = float(np.sqrt(np.mean(diff[i_split:] ** 2))) if i_split < len(diff) else 0.0
        print(f"stereo_diff_rms_before_{args.start:.1f}s={pre_diff:.5f} after_{args.start:.1f}s={post_diff:.5f}")

    full_png = args.out_dir / "spec_full.png"
    closeup_png = args.out_dir / "spec_pyramid_closeup.png"
    denoised_png = args.out_dir / "spec_pyramid_denoised.png"

    save_full_spectrogram(full_png, mono, diff, sr)
    t_end = min(dur, args.end)
    save_zoom_and_denoised(closeup_png, denoised_png, mono, sr, args.start, t_end, args.fmin, args.fmax)

    for p in (full_png, closeup_png, denoised_png):
        print(f"wrote={p} bytes={p.stat().st_size} sha256={sha256_file(p)}")

    if args.subtract_clean is not None:
        if not args.subtract_clean.is_file():
            print(f"error: clean reference not found: {args.subtract_clean}", file=sys.stderr)
            return 1
        with tempfile.TemporaryDirectory() as tmp2:
            cwav = pathlib.Path(tmp2) / "clean.wav"
            sr_c, cdata = extract_wav(ffmpeg, args.subtract_clean, cwav)
        if sr_c != sr:
            print(f"error: sample rate mismatch ({sr_c} != {sr})", file=sys.stderr)
            return 1
        c_mono = (
            0.5 * (cdata[:, 0].astype(np.float64) + cdata[:, 1].astype(np.float64)) / 32768.0
            if cdata.ndim == 2
            else cdata.astype(np.float64) / 32768.0
        )
        panel_png = args.out_dir / "spec_diff_4panel.png"
        isolated_png = args.out_dir / "spec_pyramid_isolated.png"
        save_clean_subtraction(panel_png, isolated_png, mono, c_mono, sr, args.start, t_end, args.fmin, args.fmax)
        for p in (panel_png, isolated_png):
            print(f"wrote={p} bytes={p.stat().st_size} sha256={sha256_file(p)}")

    report_sbr_peaks(mono, sr, args.sbr_window[0], args.sbr_window[1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
