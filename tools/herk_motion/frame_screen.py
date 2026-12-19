"""Pose un enregistrement d'écran déjà monté dans une fenêtre propre sur fond crème M.TECH.

Coupe les onglets, la barre d'adresse et la barre des tâches (crop), garde le son tel quel.

    python frame_screen.py in.mp4 out.mp4 --crop x,y,w,h [--size 1920x1080] [--preview 12]

--crop : zone utile en pixels de la source (ex. 4K Chrome plein écran : 0,222,3816,1814).
--preview t : écrit seulement l'image à t secondes (out = .png) pour vérifier le cadre.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

CREAM = (242, 240, 235)
INK = (20, 20, 20)
GRID = (20, 20, 20, 18)
YELLOW = (240, 225, 11)


def layout(W, H, cw, ch):
    """Rectangle de la vidéo dans le cadre (x, y, w, h) + hauteur de la barre de fenêtre."""
    bar = round(H * 0.042)
    margin = round(H * 0.075)
    vh = H - 2 * margin - bar
    vw = round(vh * cw / ch)
    if vw > W - 2 * margin:
        vw = W - 2 * margin
        vh = round(vw * ch / cw)
    vw -= vw % 2
    vh -= vh % 2
    x = (W - vw) // 2
    y = (H - vh - bar) // 2 + bar
    return x, y, vw, vh, bar


def draw_layers(W, H, x, y, vw, vh, bar, out_dir):
    r = round(H * 0.018)
    b = max(3, round(H / 360))
    sh = round(H * 0.012)
    top = y - bar

    # Fond : crème + grille + ombre dure.
    bg = Image.new("RGBA", (W, H), CREAM + (255,))
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(grid)
    step = round(H / 13.5)
    for gx in range(W // 2 % step, W, step):
        g.line([(gx, 0), (gx, H)], fill=GRID, width=1)
    for gy in range(H // 2 % step, H, step):
        g.line([(0, gy), (W, gy)], fill=GRID, width=1)
    bg = Image.alpha_composite(bg, grid)
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle([x - b + sh, top - b + sh, x + vw + b + sh, y + vh + b + sh], r + b, fill=INK)

    # Avant-plan opaque : fond + fenêtre (barre blanche + bordure), avec un trou arrondi pour la vidéo.
    fg = bg
    d = ImageDraw.Draw(fg)
    d.rounded_rectangle([x - b, top - b, x + vw + b, y + vh + b], r + b, fill=INK)
    d.rounded_rectangle([x, top, x + vw, y + vh], r, fill=(255, 255, 255, 255))
    d.rounded_rectangle([x, y - b // 2, x + vw, y + vh], r, fill=INK, corners=(False, False, True, True))
    dot = round(bar * 0.30)
    cy = top + bar // 2
    for i, col in enumerate([INK, INK, YELLOW]):
        cx = x + round(bar * 0.7) + i * round(dot * 2.4)
        d.ellipse([cx - dot // 2, cy - dot // 2, cx + dot // 2, cy + dot // 2], fill=col, outline=INK, width=2)
    hole = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hole).rounded_rectangle([x, y, x + vw - 1, y + vh - 1], r, fill=255)
    # Coins du haut droits (collés à la barre), coins du bas arrondis.
    ImageDraw.Draw(hole).rectangle([x, y, x + vw - 1, y + r], fill=255)
    alpha = fg.getchannel("A")
    alpha.paste(0, mask=hole)
    fg.putalpha(alpha)
    fg.save(out_dir / "fg.png")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--crop", required=True)
    ap.add_argument("--size", default="1920x1080")
    ap.add_argument("--preview", type=float)
    a = ap.parse_args()

    W, H = map(int, a.size.split("x"))
    cx, cy, cw, ch = map(int, a.crop.split(","))
    x, y, vw, vh, bar = layout(W, H, cw, ch)
    tmp = Path(tempfile.mkdtemp())
    draw_layers(W, H, x, y, vw, vh, bar, tmp)

    fc = (f"[0:v]crop={cw}:{ch}:{cx}:{cy},scale={vw}:{vh}:flags=lanczos,setsar=1[v];"
          f"[1:v][v]overlay={x}:{y}[a];[a][2:v]overlay=0:0,format=yuv420p[out]")
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if a.preview is not None:
        cmd += ["-ss", str(a.preview)]
    cmd += ["-i", a.src, "-f", "lavfi", "-i", f"color=black:s={W}x{H}:r=30", "-loop", "1", "-i", str(tmp / "fg.png"),
            "-filter_complex", fc, "-map", "[out]"]
    if a.preview is not None:
        cmd += ["-frames:v", "1", a.out]
    else:
        cmd += ["-map", "0:a?", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)
    print(f"cadre {W}x{H}, video {vw}x{vh} @ {x},{y} -> {a.out}")


if __name__ == "__main__":
    main()
