# -*- coding: utf-8 -*-
"""Resserre la voix d'un projet short-bleu DÉJÀ storyboardé et recale tout le montage, sans toucher aux temps du storyboard.

  python tools/short_bleu/tighten_retime.py <projet> [--gap 0.10] [--tempo 1.10] [--lead 0.05]

1. Coupe les silences entre les mots (transcript.json) : tout trou > gap est ramené à gap ; début ramené à lead.
2. Accélère l'ensemble (atempo, sans changer la hauteur de la voix).
3. Écrit une carte du temps (ancien → nouveau, linéaire par morceaux) dans assets/timewarp.js et timewarp.json.
4. index.html : le timeline GSAP passe par un « warp » qui convertit chaque position et chaque durée
   (tl.to / fromTo / set / call). Le storyboard garde ses temps d'origine : tout tombe toujours sur le mot dit.
5. sfx_build.py : ev() convertit aussi ses temps. Relancer `python sfx_build.py` ensuite.
Relançable : repart toujours de assets/vo_orig.mp3 et transcript_orig.json (sauvegardés au 1er passage).
"""
import argparse, json, re, shutil, subprocess
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("projet"); ap.add_argument("--gap", type=float, default=0.10)
ap.add_argument("--tempo", type=float, default=1.10); ap.add_argument("--lead", type=float, default=0.05)
a = ap.parse_args()
P = Path(a.projet); A = P / "assets"
if not (A / "vo_orig.mp3").exists():
    shutil.copy(A / "vo.mp3", A / "vo_orig.mp3"); shutil.copy(P / "transcript.json", P / "transcript_orig.json")
words = json.load(open(P / "transcript_orig.json", encoding="utf-8"))
dur0 = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                             str(A / "vo_orig.mp3")], capture_output=True, text=True).stdout)

# segments de parole (on fusionne les mots séparés de moins de gap)
segs = []
for w in words:
    s, e = w["start"], w["end"]
    if segs and s - segs[-1][1] <= a.gap:
        segs[-1][1] = max(segs[-1][1], e)
    else:
        segs.append([s, e])
segs[0][0] = max(0.0, segs[0][0] - a.lead)
segs[-1][1] = min(dur0, segs[-1][1] + 0.25)
# chaque segment garde gap secondes de silence après lui (sauf le dernier)
keep = [[s, min(e + (a.gap if i < len(segs) - 1 else 0), segs[i + 1][0] if i < len(segs) - 1 else e)] for i, (s, e) in enumerate(segs)]

# carte du temps
kn, c = [[0.0, 0.0]], 0.0
if keep[0][0] > 0:
    kn.append([keep[0][0], 0.0])
for i, (s, e) in enumerate(keep):
    if kn[-1][0] < s:
        kn.append([s, c])
    c += e - s
    kn.append([e, c])
    if i < len(keep) - 1:
        kn.append([keep[i + 1][0], c])
kn.append([dur0 + 5, c + 0.01])
kn = [[round(o, 4), round(n / a.tempo, 4)] for o, n in kn]
new_dur = round(c / a.tempo, 3)

# audio
flt = "".join(f"[0:a]atrim={s:.4f}:{e:.4f},asetpts=PTS-STARTPTS[s{i}];" for i, (s, e) in enumerate(keep))
flt += "".join(f"[s{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,atempo={a.tempo}[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(A / "vo_orig.mp3"), "-filter_complex", flt, "-map", "[o]",
                "-b:a", "192k", str(A / "vo.mp3")], check=True)

def M(t):
    for (o0, n0), (o1, n1) in zip(kn, kn[1:]):
        if t <= o1:
            return n0 + (n1 - n0) * (t - o0) / (o1 - o0) if o1 > o0 else n1
    return kn[-1][1]

json.dump([{**w, "start": round(M(w["start"]), 3), "end": round(M(w["end"]), 3)} for w in words],
          open(P / "transcript.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(kn, open(P / "timewarp.json", "w"))
(A / "timewarp.js").write_text(
    "/* généré par tools/short_bleu/tighten_retime.py : ancien temps -> nouveau temps */\n"
    f"window.__KN={json.dumps(kn)};\n"
    "window.__M=t=>{const K=window.__KN;if(typeof t!=='number')return t;for(let i=1;i<K.length;i++){const a=K[i-1],b=K[i];"
    "if(t<=b[0])return b[0]>a[0]?a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]):b[1]}return K[K.length-1][1]};\n"
    "window.__warp=tl=>{const M=window.__M,D=(p,v)=>{if(typeof p==='number'&&v&&typeof v.duration==='number'){v.duration=Math.max(.001,M(p+v.duration)-M(p))}};\n"
    " return {to:(x,v,p)=>{D(p,v);return tl.to(x,v,M(p))},fromTo:(x,f,v,p)=>{D(p,v);return tl.fromTo(x,f,v,M(p))},\n"
    "  set:(x,v,p)=>tl.set(x,v,M(p)),call:(f,ar,p)=>tl.call(f,ar,M(p)),raw:tl}};\n", encoding="utf-8")

h = (P / "index.html").read_text(encoding="utf-8")
if "timewarp.js" not in h:
    h = h.replace('<script src="assets/blocks.js"></script>', '<script src="assets/timewarp.js"></script>\n<script src="assets/blocks.js"></script>', 1)
    h = re.sub(r"const T=([0-9.]+), tl=gsap\.timeline\(\{paused:true\}\)",
               r"const T=\1, TL0=gsap.timeline({paused:true}), tl=window.__warp(TL0)", h, count=1)
    h = h.replace("window.__timelines[", "window.__timelines&&(window.__timelines[", 1) if False else h
    h = re.sub(r"(window\.__timelines\['[^']+'\]=)tl;", r"\1TL0;", h)
h = re.sub(r'data-duration="[0-9.]+"', f'data-duration="{new_dur + 0.4}"', h)
(P / "index.html").write_text(h, encoding="utf-8")

sb = P / "sfx_build.py"
if sb.exists():
    s = sb.read_text(encoding="utf-8")
    if "timewarp.json" not in s:
        s = s.replace("def ev(t, s, g=1.0): E.append((t, s, g))",
                      "import json as _j\n_KN = _j.load(open('timewarp.json'))\n"
                      "def _M(t):\n    for (o0, n0), (o1, n1) in zip(_KN, _KN[1:]):\n"
                      "        if t <= o1: return n0 + (n1 - n0) * (t - o0) / (o1 - o0) if o1 > o0 else n1\n    return _KN[-1][1]\n"
                      "def ev(t, s, g=1.0): E.append((_M(t), s, g))", 1)
    s = re.sub(r"^T = [0-9.]+", f"T = {new_dur + 0.4}", s, count=1, flags=re.M)
    sb.write_text(s, encoding="utf-8")
print(f"OK voix {dur0:.2f}s -> {new_dur:.2f}s ({len(keep)} segments, gap {a.gap}s, tempo x{a.tempo})")
