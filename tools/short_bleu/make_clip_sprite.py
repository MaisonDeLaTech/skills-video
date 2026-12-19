# -*- coding: utf-8 -*-
"""Transforme un rush face caméra en sprite pour les blocs « styles de montage » (MB.clip, editorUI, phoneClip,
frameBreak, chartClip). Tout reste dans le DOM (pas de <video>) : déterministe, juste en aperçu et au rendu.

  python tools/short_bleu/make_clip_sprite.py <rush.mp4> <sortie.webp> [--start 3] [--dur 5] [--fps 12]
         [--w 540] [--h 675] [--cutout]

--w/--h  : taille d'une case (ratio du cadre où le rush sera posé ; 540x675 = 4:5, 480x854 = 9:16, 640x640 carré).
--cutout : détoure la personne (npx hyperframes remove-background, modèle local, gratuit) → fond transparent.
           Obligatoire pour la couche « qui sort du cadre » de frameBreak (faire 2 sprites : un normal + un --cutout,
           mêmes --start/--dur/--w/--h).
Sortie : <sortie.webp> + <sortie>_apercu.png, et la ligne d'options à coller dans le storyboard.
Limite WebP : 16383 px de côté → le nombre de colonnes est calculé pour tenir.
"""
import argparse, glob, json, math, os, shutil, subprocess, tempfile
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--start', type=float, default=0); ap.add_argument('--dur', type=float, default=5)
ap.add_argument('--fps', type=int, default=12)
ap.add_argument('--w', type=int, default=540); ap.add_argument('--h', type=int, default=675)
ap.add_argument('--cutout', action='store_true')
a = ap.parse_args()

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'herk-edit-kit')
tmp = tempfile.mkdtemp()
src = os.path.join(tmp, 'src.mp4')
shutil.copy(a.src, src)                       # chemins avec « ｜ » : ffmpeg échoue sinon
crop = f"scale={a.w}:{a.h}:force_original_aspect_ratio=increase,crop={a.w}:{a.h},fps={a.fps}"
cut = os.path.join(tmp, 'cut.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.start), '-t', str(a.dur), '-i', src, '-vf', crop,
                '-an', '-c:v', 'libx264', '-crf', '14', cut], check=True)
frames = os.path.join(tmp, 'f'); os.makedirs(frames)
if a.cutout:
    webm = os.path.join(tmp, 'cut.webm')
    subprocess.run('npx hyperframes remove-background "%s" -o "%s" --quality best' % (cut, webm),
                   shell=True, check=True, cwd=os.path.abspath(KIT))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-c:v', 'libvpx-vp9', '-i', webm,
                    '-pix_fmt', 'rgba', os.path.join(frames, '%03d.png')], check=True)
else:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', cut, os.path.join(frames, '%03d.png')], check=True)
fr = sorted(glob.glob(os.path.join(frames, '*.png')))
n = len(fr)
cols = min(n, max(1, 16383 // a.w), math.ceil(math.sqrt(n * a.h / a.w))); rows = math.ceil(n / cols)
if rows * a.h > 16383:
    raise SystemExit(f'Trop d\'images ({n}) pour {a.w}x{a.h} : baisser --dur, --fps ou la taille.')
sheet = Image.new('RGBA', (a.w * cols, a.h * rows), (0, 0, 0, 0))
for i, p in enumerate(fr):
    sheet.paste(Image.open(p).convert('RGBA'), ((i % cols) * a.w, (i // cols) * a.h))
sheet.save(a.dst, quality=86, method=6)
sheet.crop((0, 0, a.w * min(3, cols), a.h)).save(os.path.splitext(a.dst)[0] + '_apercu.png')
shutil.rmtree(tmp)
opts = {"src": "assets/" + os.path.basename(a.dst), "cols": cols, "rows": rows, "n": n, "fps": a.fps, "ratio": round(a.w / a.h, 4)}
print(f'{n} images, grille {cols}x{rows}, {a.w}x{a.h} -> {a.dst}')
print('Options a passer au bloc (clip:{...}) :')
print(json.dumps(opts))
