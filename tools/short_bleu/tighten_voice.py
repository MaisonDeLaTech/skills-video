"""Resserre une voix ElevenLabs : coupe les pauses longues, puis accélère légèrement.
Usage : python tighten_voice.py <voix.mp3> <sortie.mp3> [--keep 0.09] [--speed 1.08] [--db -40]
- keep  : silence gardé de chaque côté d'une coupe (pause max = 2*keep, 0,18 s par défaut)
- speed : atempo appliqué après coupe (1.08 validé par Zaki le 2026-11-12 ; 1 = pas d'accélération)
Fondu de 10 ms sur chaque coupe (pas de clic). Affiche durée avant / après."""
import argparse, os, re, subprocess, tempfile

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--keep', type=float, default=0.09)
ap.add_argument('--speed', type=float, default=1.08)
ap.add_argument('--db', type=float, default=-40)
a = ap.parse_args()

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout)

out = subprocess.run(['ffmpeg', '-i', a.src, '-af', f'silencedetect=noise={a.db}dB:d=0.15', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
D = dur(a.src)
segs, cur = [], 0.0
for s, e in zip(st, en):
    if e - s <= 2 * a.keep:
        continue
    cut_a = 0.0 if s < 0.05 else s + a.keep          # silence de tête : tout couper
    if cut_a > cur:
        segs.append((cur, cut_a))
    cur = e - a.keep if e < D - 0.05 else D            # silence de fin : tout couper
if cur < D:
    segs.append((cur, D))
segs = [(x, y) for x, y in segs if y - x > 0.02]

f = ''.join(f'[0:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={y-x-0.01:.3f}:d=0.01[s{i}];'
            for i, (x, y) in enumerate(segs))
f += ''.join(f'[s{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=0:a=1'
if abs(a.speed - 1) > 1e-3:
    f += f',atempo={a.speed}'
f += '[o]'
fd, fp = tempfile.mkstemp(suffix='.txt'); os.close(fd)
open(fp, 'w').write(f)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.src, '-filter_complex_script', fp, '-map', '[o]',
                '-ar', '44100', '-b:a', '192k', a.dst], check=True)
os.remove(fp)
print(f'{D:.1f} s -> {dur(a.dst):.1f} s ({len(segs)} morceaux, pauses max {2*a.keep:.2f} s, x{a.speed})')
