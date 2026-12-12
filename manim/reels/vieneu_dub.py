"""Offline VieNeu-TTS v3turbo (48kHz) + ambient_bg (-22dB) muxer & VTT generator for math-junior."""
import importlib.util
import re
import subprocess
import sys
import wave
from pathlib import Path
import numpy as np
from vieneu import Vieneu

REELS_DIR = Path(__file__).resolve().parent
REPO_DIR = REELS_DIR.parent.parent
OUT_DIR = REPO_DIR / "public" / "videos" / "reels"
sys.path.insert(0, str(REELS_DIR))
import ambient_bg


def ffprobe_dur(path):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip())


def fmt_vtt(sec):
    ms = int(round(sec * 1000))
    return f"{ms//3600000:02d}:{(ms%3600000)//60000:02d}:{(ms%60000)//1000:02d}.{ms%1000:03d}"


def clean_norm(wav, sr):
    pcm = np.asarray(wav, dtype=np.float64).flatten()
    if len(pcm) == 0:
        return pcm
    pcm = pcm - np.mean(pcm)
    nz = np.where(np.abs(pcm) > 0.004)[0]
    if len(nz) > 0:
        pcm = pcm[max(0, nz[0] - int(0.02 * sr)):min(len(pcm), nz[-1] + int(0.04 * sr))]
    peak = float(np.max(np.abs(pcm))) if len(pcm) > 0 else 0.0
    if peak > 1e-6:
        pcm = pcm * (0.82 / peak)
    fade_n = min(int(0.012 * sr), len(pcm) // 4)
    if fade_n > 0:
        pcm[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
        pcm[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return pcm


def dub_reel(raw_mp4, slug, cues):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    raw_mp4 = Path(raw_mp4).resolve()
    out_mp4 = (OUT_DIR / f"{slug}.mp4").resolve()
    out_vtt = (OUT_DIR / f"{slug}.vtt").resolve()
    tmp_mp4 = (REELS_DIR / f"_tmp_out_{slug}.mp4").resolve()

    vid_dur = ffprobe_dur(raw_mp4)
    tts = Vieneu(mode="v3turbo")
    sr = int(getattr(tts, "sample_rate", 48000))
    voice = tts.get_preset_voice("Hải Đăng")

    placed = []
    prev_end = 0.0
    for idx, (t_start, text) in enumerate(cues, 1):
        pcm = clean_norm(tts.infer(text=text, voice=voice), sr)
        dur = len(pcm) / sr
        eff_start = t_start if idx == 1 else max(t_start, prev_end + 0.35)
        eff_end = eff_start + dur
        placed.append((eff_start, eff_end, text, pcm))
        prev_end = eff_end

    # Ensure full voiceover finishes with >= 1.4s tail breathing room
    final_dur = max(vid_dur, prev_end + 1.4)
    pad_dur = max(0.0, final_dur - vid_dur)

    buf = np.zeros(int(round(final_dur * sr)) + sr, dtype=np.float64)
    vtt_cues = []
    for eff_start, eff_end, text, pcm in placed:
        i0 = int(round(eff_start * sr))
        i1 = min(len(buf), i0 + len(pcm))
        buf[i0:i1] = pcm[:i1 - i0]
        vtt_cues.append((eff_start, eff_end, text))

    vo_m = REELS_DIR / f"_vo_m_{slug}.wav"
    vo_s = REELS_DIR / f"_vo_s_{slug}.wav"
    amb = REELS_DIR / f"_amb_{slug}.wav"

    pcm16 = np.clip(buf[:int(round(final_dur * sr))] * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(str(vo_m), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm16.tobytes())

    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(vo_m), "-ar", "44100", "-ac", "2", str(vo_s)], check=True)
    ambient_bg.make_ambient_wav(str(amb), final_dur, sr=44100)

    fade_out_st = max(0.5, final_dur - 2.0)
    if pad_dur > 0.05:
        v_fc = f"[0:v]tpad=stop_mode=clone:stop_duration={pad_dur:.3f}[vout];"
        v_map = "[vout]"
    else:
        v_fc = ""
        v_map = "0:v:0"

    fc = (
        f"{v_fc}"
        "[1:a]volume=1.0[vo];"
        f"[2:a]volume=-22dB,afade=t=in:st=0:d=1.8,afade=t=out:st={fade_out_st:.2f}:d=2.0[bg];"
        "[vo][bg]amix=inputs=2:duration=first:normalize=0[aout]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(raw_mp4), "-i", str(vo_s), "-i", str(amb),
        "-filter_complex", fc, "-map", v_map, "-map", "[aout]",
        "-c:v", "libx264", "-crf", "23", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k", "-ar", "44100", "-ac", "2",
        "-movflags", "+faststart", "-t", f"{final_dur:.3f}", str(tmp_mp4),
    ], check=True)
    tmp_mp4.replace(out_mp4)

    for p in (vo_m, vo_s, amb):
        if p.exists():
            p.unlink()

    vtt_lines = ["WEBVTT", ""]
    for idx, (s, e, txt) in enumerate(vtt_cues, 1):
        vtt_lines += [str(idx), f"{fmt_vtt(s)} --> {fmt_vtt(e)}", txt, ""]
    out_vtt.write_text("\n".join(vtt_lines), encoding="utf-8")

    tot_chars = sum(len(t) for _, _, t in vtt_cues)
    tot_dur = sum(e - s for s, e, _ in vtt_cues)
    cps = tot_chars / tot_dur if tot_dur > 0 else 0
    proc = subprocess.run(["ffmpeg", "-i", str(out_mp4), "-af", "volumedetect", "-f", "null", "/dev/null"], capture_output=True, text=True, check=True)
    m_max = re.search(r"max_volume:\s*([-\d.]+)\s*dB", proc.stderr)
    m_mean = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", proc.stderr)
    print(f"OK {slug}: dur={final_dur:.2f}s (pad={pad_dur:.2f}s), cues={len(vtt_cues)}, cps={cps:.1f}, mean={m_mean.group(1)}dB, max={m_max.group(1)}dB", flush=True)


if __name__ == "__main__":
    # Usage: python3 vieneu_dub.py <raw_mp4> <slug> <script_py>
    raw_mp4, slug, script_py = sys.argv[1], sys.argv[2], sys.argv[3]
    spec = importlib.util.spec_from_file_location("scene_mod", script_py)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    dub_reel(raw_mp4, slug, mod.VO_CUES)
