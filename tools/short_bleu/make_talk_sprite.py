"""Transforme une vidéo d'avatar qui parle (tête noir et blanc sur fond blanc) en sprite détouré.
Usage : python make_talk_sprite.py <avatar.mp4> <sortie.webp> [--fps 12] [--frames 72]
Sortie : grille 12 colonnes x 6 lignes de cases 380x500, fond transparent, intérieur du visage blanc.
Dans la composition : .talk{background:url(...) 0 0/1200% 600%} + fonction talk(sel,t0,t1) du gabarit.
Choisir une vidéo où la tête est ENTIÈRE (oreilles comprises) et fixe : le cadrage est calculé sur la 1re image."""
import argparse, glob, os, shutil, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--fps', type=int, default=12)
ap.add_argument('--frames', type=int, default=72)
a = ap.parse_args()

tmp = tempfile.mkdtemp()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.src, '-vf', f'fps={a.fps}', os.path.join(tmp, '%03d.png')], check=True)
fr = sorted(glob.glob(os.path.join(tmp, '*.png')))[:a.frames]

# cadrage : boîte des traits noirs sur quelques images, ratio 380x500, marge 4 %
boxes = [Image.open(p).convert('L').point(lambda v: 255 if v < 110 else 0).getbbox() for p in fr[::6]]
x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes); x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
W, H = 380, 500
h = max(y1 - y0, (x1 - x0) * H / W) * 1.08; w = h * W / H
box = (int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))

cols = 12; rows = (len(fr) + cols - 1) // cols
sheet = Image.new('RGBA', (W * cols, H * rows), (0, 0, 0, 0))
for i, p in enumerate(fr):
    g = Image.open(p).convert('L').crop(box).resize((W, H), Image.LANCZOS)
    b = g.point(lambda v: 255 if v > 205 else 0).convert('RGB')
    for c in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1), (W // 2, 0), (W // 2, H - 1)]:
        if b.getpixel(c) == (255, 255, 255):
            ImageDraw.floodfill(b, c, (255, 0, 0))
    arr = np.array(b); outside = (arr[:, :, 0] == 255) & (arr[:, :, 1] == 0)
    m = Image.fromarray(np.where(outside, 0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))
    sheet.paste(Image.merge('RGBA', (g, g, g, m)), ((i % cols) * W, (i // cols) * H))
sheet.save(a.dst, quality=88, method=6)
sheet.crop((0, 0, W * 3, H)).save(os.path.splitext(a.dst)[0] + '_apercu.png')
shutil.rmtree(tmp)
print(f'{len(fr)} images, grille {cols}x{rows} -> {a.dst} (apercu : *_apercu.png)')
if len(fr) != 72:
    print('ATTENTION : le gabarit suppose 72 images (12x6). Adapter talk() : %72, /11, /5.')
