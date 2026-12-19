# -*- coding: utf-8 -*-
"""Pose les effets sonores sur le rendu /herk-motion, tout seul, à partir de build.py. Par défaut sur chaque vidéo.
Sons et réglages repris d'Editor V1 (NextPhase, 2026-10-22), sons dans tools/herk_motion/sfx/.

  python sfx_mix.py <projet_dir> renders/<slug>_muet.mp4 renders/<slug>.mp4 [--musique assets/music.mp3]
  python sfx_mix.py <projet_dir> --bed assets/sfx-bed.wav   # sons seuls, en piste <audio> dans la composition :
                                                            # on les entend dans l'aperçu direct (review_studio --live)

--musique (option, si Zaki fournit un morceau) : posée 5,5 LU sous la voix, niveau fixe (pas de compression),
coupée net sous la punchline avec music(t0, t1, 'cut') dans le JS de la scène, baissée de 8 dB avec
music(t0, t1, 'down') et toute seule sous chaque carte noire. Fondu d'entrée 0,3 s, de sortie 1,5 s.

Lit les scènes de build.py (SCENES) et place un son sur chaque événement visuel :
  changement de scène (whip)  -> swish          slam(...)            -> impact sourd
  carrier / pop / seq / pose2 -> clic doux      popCards / negFlash  -> clic net
  mosaic(...)                 -> rafale de clics (1 par case)        dernière scène -> son de fin
  sfx(t, 'role') dans le JS   -> le son demandé (rôles : voir SND)
Pas de son sur fade, strike, typeOn, le mur 3D (règle du kit). Les clics tournent sur 4 fichiers
(pas d'effet métronome). Deux sons à moins de 70 ms : on garde le plus fort.

Volume : les gains du kit sont faits pour une voix à -20 LUFS. La voix (assets/vo.mp3) est mesurée et
tous les sons suivent, pour rester 2 à 7 dB sous la voix. Limiteur à -1 dBFS. La vidéo est copiée telle quelle.
Écrit aussi <projet>/sfx-cues.txt (trace : temps, son, gain, raison).
"""
import importlib.util
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
SFX = Path(__file__).parent / "sfx"
FR = 1 / 30
# rôle : (fichier, gain pour une voix à -20 LUFS, pré-roll = début du fichier -> attaque, en s)
SND = {
    "train_tile": ("clicktrain_1", 0.39, 0.017),
    "train_strobe": ("clicktrain_4", 0.55, 0.122),
    "click":      ("click_3", 0.42, -0.008),
    "click_soft": ("click_1", 0.30, -0.008),
    "swish":      ("swish_1", 0.20, 0.270),
    "glitch":     ("glitch_1", 0.40, 0.170),
    "riser":      ("riser_1", 0.50, 0.760),
    "subboom":    ("subboom_1", 0.10, 0.035),
    "impact":     ("impact_2", 0.36, 0.040),
    "hit":        ("impact_1", 0.24, 0.110),
    "outro":      ("outro_1", 0.55, 0.085),
}
RANK = {"train_strobe": 3, "outro": 5, "hit": 4, "impact": 4, "train_tile": 3, "swish": 3, "glitch": 3, "riser": 3, "subboom": 2, "click": 1, "click_soft": 0}
CLICKS = ["click_1", "click_2", "click_3", "click_4"]
NUM = r"([\d.]+)"
SEL = r"'[^']*'"


def load_build(proj):
    spec = importlib.util.spec_from_file_location("build_proj", proj / "build.py")
    mod = importlib.util.module_from_spec(spec)
    cwd = os.getcwd(); os.chdir(proj)
    try:
        spec.loader.exec_module(mod)  # le main() n'est pas lancé (garde __name__)
    finally:
        os.chdir(cwd)
    return mod


def norm_scenes(scenes):
    """Accepte aussi les scènes à fin explicite (sid, start, end, html, js, pose, pose2, pose_h) des vidéos YouTube."""
    return [(sc[0], sc[1], *sc[3:]) if len(sc) >= 8 and isinstance(sc[2], (int, float)) else sc for sc in scenes]


def cues_from(scenes, extra=()):
    """[(t visuel, rôle, raison)] à partir des scènes (+ extra = [(t, rôle, raison)] posés par build.py)."""
    out = list(extra)
    scenes = norm_scenes(scenes)
    for i, (sid, start, html, js, pose, pose2, *_) in enumerate(scenes):
        js = re.sub(r"//[^\n]*", "", js)
        last = i == len(scenes) - 1
        if i > 0:
            out.append((start, "outro" if last else "swish", f"{sid} entrée"))
        for fn, role in (("carrier", "click_soft"), ("pop", "click_soft"), ("slam", "hit"), ("mosaic", "train_tile")):
            for m in re.finditer(rf"\b{fn}\(\s*{SEL}\s*,\s*{NUM}", js):
                out.append((float(m.group(1)), role, f"{sid} {fn}"))
        for m in re.finditer(rf"\bnegFlash\(\s*{NUM}", js):
            out.append((float(m.group(1)), "click", f"{sid} negFlash"))
        for fn, role in (("mega", "impact"), ("blackCard", "subboom"), ("glitch", "glitch"), ("strobe", "train_strobe"),
                         ("terminal", "click_soft"), ("commentBox", "click_soft")):
            for m in re.finditer(rf"\b{fn}\(\s*{SEL}\s*,\s*{NUM}", js):
                out.append((float(m.group(1)), role, f"{sid} {fn}"))
        for m in re.finditer(rf"\bworld\(\s*{SEL}\s*,\s*\[([^\]]+)\]", js):
            for t in re.findall(r"[\d.]+", m.group(1)):
                out.append((float(t), "train_tile", f"{sid} world"))
        for m in re.finditer(rf"\bsfx\(\s*{NUM}\s*,\s*'(\w+)'", js):
            out.append((float(m.group(1)), m.group(2), f"{sid} sfx"))
        for fn, role, shift in (("popCards", "click", -FR), ("seq", "click_soft", 0)):
            for m in re.finditer(rf"\b{fn}\(\s*{SEL}\s*,\s*\[([^\]]+)\]", js):
                for t in re.findall(r"[\d.]+", m.group(1)):
                    out.append((float(t) + shift, role, f"{sid} {fn}"))
        if pose2:
            out.append((float(pose2[1]), "click_soft", f"{sid} pose2"))
    out.sort()
    kept = []  # deux sons trop proches : on garde le plus fort
    for c in out:
        if kept and c[0] - kept[-1][0] < 0.07:
            if RANK.get(c[1], 1) > RANK.get(kept[-1][1], 1):
                kept[-1] = c
            continue
        kept.append(c)
    return kept


def music_moves(scenes):
    """[(t0, t1, dB)] : music(t0, t1, 'cut'|'down') dans le JS, + baisse auto sous chaque carte noire."""
    out = []
    for sc in norm_scenes(scenes):
        js = re.sub(r"//[^\n]*", "", sc[3])
        for m in re.finditer(rf"\bmusic\(\s*{NUM}\s*,\s*{NUM}\s*,\s*'(cut|down)'", js):
            out.append((float(m.group(1)), float(m.group(2)), -70.0 if m.group(3) == "cut" else -8.0))
        for m in re.finditer(rf"\bblackCard\(\s*{SEL}\s*,\s*{NUM}\s*,\s*{NUM}", js):
            out.append((float(m.group(1)), float(m.group(2)), -8.0))
    return out


def lay_music(base, path, lv, moves, under=5.5):
    """Musique sous la voix (voix - 5,5 LU, niveau fixe, jamais de compression), coupée/baissée sur les moves."""
    n = len(base)
    mus = decode(path)
    mus = np.tile(mus, (n // len(mus) + 1, 1))[:n]
    lm = loudness(path)
    db = np.full(n, (lv - under) - lm, np.float32)
    r = int(0.03 * SR)  # rampes de 30 ms : une coupe nette mais sans clic
    for t0, t1, d in moves:
        a, b = int(t0 * SR), min(n, int(t1 * SR))
        if b <= a:
            continue
        db[a:b] += d
        db[max(0, a - r):a] += np.linspace(0, d, min(r, a), dtype=np.float32)
        db[b:min(n, b + r)] += np.linspace(d, 0, min(r, n - b), dtype=np.float32)
    env = 10 ** (db / 20)
    fi, fo = int(0.3 * SR), int(1.5 * SR)
    env[:fi] *= np.linspace(0, 1, fi); env[-fo:] *= np.linspace(1, 0, fo)
    base += mus * env[:, None]
    return (lv - under) - lm


def loudness(path):
    err = subprocess.run(["ffmpeg", "-nostdin", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    return float(m[-1]) if m else -20.0


def decode(p):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(p), "-map", "0:a:0", "-ac", "2", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def snd(name):
    x, sr = sf.read(SFX / f"{name}.wav", dtype="float32", always_2d=True)
    if x.shape[1] == 1:
        x = np.repeat(x, 2, axis=1)
    x = x[:, :2].copy()
    n = min(len(x), int(0.006 * SR))
    x[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    return x


def bed(proj, out):
    """Piste d'effets seule (WAV), même placement et mêmes gains que le mix final."""
    mod = load_build(proj)
    skip = set(getattr(mod, "SFX_SKIP", ()))  # ex. SFX_SKIP = {"swish"} dans build.py : pas de whoosh entre les scènes
    cues = [c for c in cues_from(mod.SCENES, getattr(mod, "EXTRA_CUES", ())) if c[1] not in skip]
    vo = proj / "assets" / "vo.mp3"
    lv = loudness(vo)
    k = 10 ** ((lv + 20) / 20)
    n = int((getattr(mod, "TOTAL", 0) or 0) * SR) or len(decode(vo))
    base = np.zeros((n, 2), np.float32)
    rot = 0
    for t, role, why in cues:
        if role not in SND:
            continue
        name, g, pre = SND[role]
        if role in ("click", "click_soft"):
            name = CLICKS[rot % 4]; rot += 1
        a = int(round(max(0.0, t - pre) * SR))
        if a >= n:
            continue
        x = snd(name) * g * k
        m = min(len(x), n - a)
        base[a:a + m] += x[:m]
    base = np.clip(base, -0.89, 0.89)
    if out.suffix.lower() == ".wav":
        sf.write(str(out), base, SR, subtype="PCM_16")
    else:  # .mp3 : léger pour l'aperçu direct dans le navigateur
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-c:a", "libmp3lame", "-b:a", "192k", str(out)], input=base.astype(np.float32).tobytes(), check=True)
    print(f"sfx_mix --bed : {len(cues)} sons -> {out}")


def main():
    args = sys.argv[1:]
    if "--bed" in args:
        return bed(Path(args[0]), Path(args[args.index("--bed") + 1]))
    musique = None
    if "--musique" in args:
        i = args.index("--musique"); musique = Path(args[i + 1]); del args[i:i + 2]
    proj, src, out = Path(args[0]), Path(args[1]), Path(args[2])
    mod = load_build(proj)
    skip = set(getattr(mod, "SFX_SKIP", ()))
    cues = [c for c in cues_from(mod.SCENES, getattr(mod, "EXTRA_CUES", ())) if c[1] not in skip]
    vo = proj / "assets" / "vo.mp3"
    lv = loudness(vo if vo.exists() else src)
    k = 10 ** ((lv + 20) / 20)

    base = decode(src)
    n = len(base)
    rot, lines = 0, [f"# voix {lv:.1f} LUFS -> gains x{k:.2f}", "# début_fichier  son  gain  # raison (temps visuel)"]
    for t, role, why in cues:
        if role not in SND:
            print(f"rôle inconnu ignoré : {role} ({why})"); continue
        name, g, pre = SND[role]
        if role in ("click", "click_soft"):
            name = CLICKS[rot % 4]; rot += 1
        a = int(round(max(0.0, t - pre) * SR))
        if a >= n:
            continue
        x = snd(name) * g * k
        m = min(len(x), n - a)
        base[a:a + m] += x[:m]
        lines.append(f"{max(0.0, t - pre):7.3f}  {name:<13} {g * k:.2f}  # {why} @ {t:.2f}")
    if musique:
        moves = music_moves(mod.SCENES)
        g = lay_music(base, musique, lv, moves)
        lines.insert(1, f"# musique {musique.name} : {g:+.1f} dB (voix - 5,5 LU), {len(moves)} coupe(s)/baisse(s) : "
                        + ", ".join(f"{a:.2f}-{b:.2f} {d:+.0f} dB" for a, b, d in moves))
        print(f"musique : {musique.name} posée, {len(moves)} coupe(s)/baisse(s)")
    (proj / "sfx-cues.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src),
                            "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                            "-af", "alimiter=limit=0.891:level=0:attack=2:release=40",
                            "-c:a", "aac", "-b:a", "256k", str(out)], stdin=subprocess.PIPE)
    enc.stdin.write(base.astype(np.float32).tobytes()); enc.stdin.close()
    if enc.wait():
        sys.exit("sfx_mix : ffmpeg a échoué")
    print(f"sfx_mix : {len(lines) - 2} sons posés (voix {lv:.1f} LUFS, gains x{k:.2f}) -> {out}")


if __name__ == "__main__":
    main()
