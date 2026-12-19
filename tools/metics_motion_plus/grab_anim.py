"""Découpe une animation d'une vidéo de référence pour l'étudier image par image.

Usage :
  python tools/metics_motion_plus/grab_anim.py <video.mp4> <debut> <fin> --slug <nom> [--fps 10] [--cols 5]

<debut> et <fin> en secondes (12.5) ou mm:ss (01:12.5).
Sortie dans .tmp/anims/<slug>/ :
  clip.mp4     l'extrait seul (pour le revoir)
  planche.jpg  toutes les images de l'extrait en grille, temps écrit sur chaque image
Chemin de la planche en dernière ligne. Gratuit (ffmpeg + Pillow).
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]


def to_sec(v: str) -> float:
    parts = v.split(":")
    s = 0.0
    for p in parts:
        s = s * 60 + float(p)
    return s


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("debut")
    ap.add_argument("fin")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--fps", type=float, default=10)
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--width", type=int, default=384)
    a = ap.parse_args()

    t0, t1 = to_sec(a.debut), to_sec(a.fin)
    if t1 <= t0:
        sys.exit("ERREUR : la fin doit être après le début")
    if (t1 - t0) * a.fps > 80:
        sys.exit(f"ERREUR : {int((t1 - t0) * a.fps)} images, trop pour une planche. Réduis l'extrait ou --fps.")

    out = ROOT / ".tmp" / "anims" / a.slug
    frames = out / "frames"
    if frames.exists():
        shutil.rmtree(frames)
    frames.mkdir(parents=True)

    run = lambda cmd: subprocess.run(cmd, check=True, capture_output=True)
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0}", "-to", f"{t1}", "-i", a.video,
         "-c:v", "libx264", "-crf", "20", "-an", str(out / "clip.mp4")])
    run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "clip.mp4"),
         "-vf", f"fps={a.fps},scale={a.width}:-2", str(frames / "f%04d.jpg")])

    files = sorted(frames.glob("f*.jpg"))
    if not files:
        sys.exit("ERREUR : aucune image extraite")
    w, h = Image.open(files[0]).size
    cols = min(a.cols, len(files))
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * h), "white")
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB")
        d = ImageDraw.Draw(im)
        t = t0 + i / a.fps
        label = f"{int(t // 60):02d}:{t % 60:05.2f}"
        d.rectangle([0, 0, 92, 24], fill="black")
        d.text((4, 2), label, fill="yellow", font=font)
        sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    sheet.save(out / "planche.jpg", quality=85)
    print(f"{len(files)} images, {t1 - t0:.2f} s")
    print(out / "planche.jpg")


if __name__ == "__main__":
    main()
