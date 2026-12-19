# -*- coding: utf-8 -*-
"""MODÈLE DU SKILL /anglais_format_sombre (validé par Zaki le 2026-12-18 sur And Then What?).
Copier dans videos/<slug>/build.py puis changer seulement : PROJ (slug), VO, SHOTS, BEATS. Lancer : python videos/<slug>/build.py
Entrées : herk-edit-kit/video-projects/<slug>/assets/img/NN.png, assets/vo.mp3, transcript.json (temps mot à mot).
Sorties : index.html, assets/tick-bed.wav, snap-times.json (instants des snaps).

Caméra snap (étape 7 du skill) :
- snap zoom / snap-out / pan : expo.out 1 s vers la chose dite, à chaque morceau de phrase ;
- micro-tilt 0 -> +0,4° (0,3 s, power2.out) -> 0 (0,7 s, sine.inOut) sur chaque snap, calque à l'échelle 1,015 ;
- Ken Burns linéaire sur les plans calmes, liste vide = plan fixe ;
- son : tic très léger sur chaque snap (clics du kit, passe-bas 4,5 kHz, 24 dB sous la voix), jamais de whoosh ;
- fondu de 0,1 s entre images ; rendu 60 i/s.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJ = ROOT.parent / "herk-edit-kit" / "video-projects" / "and-then-fisherman-v2"
words = json.loads((PROJ / "transcript.json").read_text(encoding="utf-8"))

VO = 80.64
T = round(VO + 0.3, 2)
W, H = 1080, 1920

# (image, début en s, points d'intérêt (fx, fy) visités par la caméra, dans l'ordre)
SHOTS = [
    ("01", 0.00, [(.25, .45)]),
    ("02", 1.56, [(.55, .55)]),
    ("03", 3.92, [(.40, .70)]),
    ("04", 5.28, [(.50, .60)]),
    ("05", 7.52, [(.30, .40)]),
    ("06", 10.48, [(.40, .45)]),
    ("07", 13.92, [(.50, .50)]),
    ("08", 15.88, [(.50, .55)]),
    ("09", 18.40, [(.45, .35)]),
    ("10", 20.16, [(.45, .40)]),
    ("11", 24.08, [(.45, .40)]),
    ("12", 26.24, [(.50, .55)]),
    ("13", 28.08, [(.55, .25)]),
    ("14", 29.60, [(.55, .35)]),
    ("15", 30.56, [(.50, .55)]),
    ("16", 32.48, [(.50, .40)]),
    ("17", 34.80, [(.50, .45)]),
    ("18", 35.84, [(.42, .32)]),
    ("19", 37.68, [(.50, .45)]),
    ("20", 41.92, [(.45, .45)]),
    ("21", 43.12, [(.55, .30)]),
    ("22", 46.12, [(.60, .25)]),
    ("23", 47.84, [(.45, .25)]),
    ("24", 50.08, [(.45, .40)]),
    ("25", 53.12, [(.40, .55)]),
    ("26", 55.68, [(.50, .40)]),
    ("27", 57.84, [(.50, .55)]),
    ("28", 60.80, [(.50, .60)]),
    ("29", 62.96, [(.55, .45)]),
    ("30", 66.48, [(.55, .50)]),
    ("31", 68.68, [(.45, .55)]),
    ("32", 71.60, [(.50, .55)]),
    ("33", 75.88, [(.45, .45)]),
    ("34", 78.72, [(.50, .60)]),
]
FILES = [s[0] for s in SHOTS]
STARTS = [s[1] for s in SHOTS]
ENDS = STARTS[1:] + [T]


def place(s, fx, fy):
    """Translation (px) qui amène le point (fx, fy) vers le centre à l'échelle s, sans montrer le bord."""
    m_x, m_y = (s - 1) * W / 2, (s - 1) * H / 2
    x = max(-m_x, min(m_x, (0.5 - fx) * W * s))
    y = max(-m_y, min(m_y, (0.5 - fy) * H * s))
    return round(x, 1), round(y, 1)


MOVES = {}   # n° image -> [(t, durée, scale, x, y, ease)]


# ==== caméra snap (étape 7 du skill) : un beat par morceau de phrase, choisi selon le texte ====
# snap  = Snap Zoom / Punch-In : part d'un coup et freine (expo.out, 1 s), +6 à +15 %, avec recadrage vers la cible ;
#         le même avec une échelle plus petite = Snap Zoom-Out ; même échelle = Smooth Pan.
#         Chaque snap : micro-tilt 0 -> +0,4° en 0,3 s puis retour à 0° en 0,7 s, + tic très léger (retour de Zaki : pas de whoosh).
# ken   = Ken Burns : zoom lent linéaire (+4 à +7 % sur ~2 s), sans tilt ni son (moments calmes ou émotionnels).
# image sans beat après l'entrée = plan fixe (tension).
# BEATS[image] = (état de départ (s, fx, fy), [(t, kind, s, fx, fy[, durée ken])])
BEATS = {
 1: ((1.06, .5, .5), [(0.00, "snap", 1.14, .25, .45)]),
 2: ((1.06, .5, .5), [(1.56, "snap", 1.12, .50, .55), (2.48, "snap", 1.20, .45, .35)]),
 3: ((1.10, .40, .80), [(4.56, "snap", 1.15, .50, .15)]),
 4: ((1.06, .5, .5), [(5.28, "ken", 1.12, .50, .60, 2.2)]),
 5: ((1.06, .5, .5), [(7.52, "snap", 1.14, .30, .35), (8.24, "snap", 1.14, .65, .60), (8.96, "snap", 1.06, .50, .50)]),
 6: ((1.06, .5, .5), [(10.48, "snap", 1.12, .40, .40), (11.20, "snap", 1.18, .65, .30), (12.76, "snap", 1.06, .45, .45)]),
 7: ((1.08, .50, .50), [(13.92, "ken", 1.14, .50, .50, 1.9)]),
 8: ((1.06, .50, .55), [(15.88, "ken", 1.12, .50, .55, 2.45)]),
 9: ((1.06, .5, .5), [(18.40, "snap", 1.15, .45, .25)]),
 10: ((1.06, .5, .5), [(20.16, "snap", 1.12, .40, .35), (21.28, "snap", 1.18, .70, .30), (22.40, "snap", 1.04, .80, .45)]),
 11: ((1.06, .5, .5), [(24.08, "snap", 1.16, .45, .30), (25.04, "snap", 1.08, .45, .40)]),
 12: ((1.06, .5, .5), [(26.24, "snap", 1.12, .50, .40), (27.36, "snap", 1.12, .50, .65)]),
 13: ((1.06, .5, .5), [(28.08, "snap", 1.14, .55, .20)]),
 14: ((1.06, .5, .5), [(29.60, "snap", 1.16, .55, .20)]),
 15: ((1.10, .5, .7), [(31.44, "snap", 1.02, .50, .50)]),
 16: ((1.06, .5, .5), [(32.48, "snap", 1.12, .50, .45), (33.36, "snap", 1.12, .50, .20)]),
 17: ((1.06, .5, .5), [(34.80, "snap", 1.15, .50, .30)]),
 18: ((1.06, .5, .5), [(35.84, "snap", 1.18, .38, .30)]),
 19: ((1.06, .5, .5), [(37.68, "snap", 1.10, .50, .70), (39.84, "snap", 1.18, .50, .30), (40.72, "snap", 1.06, .50, .45)]),
 20: ((1.06, .5, .5), [(41.92, "snap", 1.15, .40, .40)]),
 21: ((1.06, .5, .5), [(43.12, "snap", 1.12, .50, .40), (44.92, "snap", 1.16, .70, .15)]),
 22: ((1.06, .5, .5), [(46.12, "snap", 1.15, .70, .15)]),
 23: ((1.06, .45, .25), [(47.84, "ken", 1.12, .45, .20, 2.2)]),
 24: ((1.06, .45, .35), [(50.08, "ken", 1.12, .45, .35, 3.0)]),
 25: ((1.06, .5, .5), [(53.12, "snap", 1.12, .30, .55), (54.40, "snap", 1.16, .62, .30)]),
 26: ((1.08, .50, .40), []),
 27: ((1.04, .50, .55), [(57.84, "ken", 1.10, .50, .55, 2.9)]),
 28: ((1.06, .5, .5), [(60.80, "snap", 1.12, .50, .60), (62.08, "snap", 1.14, .70, .75)]),
 29: ((1.06, .5, .5), [(62.96, "snap", 1.12, .50, .40), (63.84, "snap", 1.14, .70, .60), (64.64, "snap", 1.18, .22, .60)]),
 30: ((1.06, .5, .5), [(66.48, "snap", 1.12, .60, .40), (67.76, "snap", 1.06, .50, .50)]),
 31: ((1.06, .5, .5), [(68.68, "snap", 1.12, .25, .15), (69.96, "snap", 1.16, .82, .20)]),
 32: ((1.04, .50, .55), [(71.60, "ken", 1.10, .50, .55, 2.4), (74.08, "snap", 1.18, .50, .50)]),
 33: ((1.06, .5, .5), [(75.88, "snap", 1.12, .45, .45), (77.76, "snap", 1.04, .50, .50)]),
 34: ((1.04, .50, .60), [(78.72, "ken", 1.10, .50, .60, 2.2)]),
}
SNAP, TILT, TILT_UP, TILT_DOWN = 1.0, 0.4, 0.3, 0.7
TILTS, SNAPS = {}, []
for n, (f, s0, pts) in enumerate(SHOTS):
    i, e = n + 1, ENDS[n]
    (b_s, b_x, b_y), beats = BEATS[i]
    mv, tl_ = [(round(s0, 2), 0, b_s, *place(b_s, b_x, b_y), "")], []
    for k, bt in enumerate(beats):
        t, kind, sc, fx, fy = bt[:5]
        nxt = beats[k + 1][0] if k + 1 < len(beats) else e + 0.1
        if kind == "snap":
            d = round(min(SNAP, nxt - t - 0.02), 2)
            mv.append((t, d, sc, *place(sc, fx, fy), "expo.out"))
            tl_.append(t)
            SNAPS.append(t)
        else:
            d = round(min(bt[5], nxt - t - 0.05), 2)
            mv.append((t, d, sc, *place(sc, fx, fy), "none"))
    MOVES[i], TILTS[i] = mv, tl_

# ---- sous-titres : groupes de 1 à 3 mots, coupés à la ponctuation ----
chunks, cur = [], []
for w in words:
    cur.append(w)
    if w["text"][-1] in ".?!," or len(cur) >= 3:
        chunks.append(cur)
        cur = []
if cur:
    chunks.append(cur)
CAPS = [[[round(w["start"], 2), w["text"]] for w in c] for c in chunks]
CAPS_END = round(words[-1]["end"] + 0.15, 2)

imgs = "\n".join(
    f'<div class="wr" id="w{n+1}" style="z-index:{n+1}"><img class="im" id="i{n+1}" src="assets/img/{FILES[n]}.png"></div>'
    for n in range(len(SHOTS)))

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>And Then What?</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Inter";src:url("assets/fonts/Inter-Var.woff2") format("woff2");font-weight:100 900}}
*{{box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Inter,sans-serif}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
#stage{{position:absolute;inset:0}}
.wr{{position:absolute;inset:0;opacity:0;transform-origin:50% 50%}}
.im{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;transform-origin:50% 50%}}
#vig{{position:absolute;inset:0;z-index:50;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.55) 100%);pointer-events:none}}
#caps{{position:absolute;left:60px;right:60px;top:1340px;height:200px;z-index:60}}
.chunk{{position:absolute;inset:0;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:0 18px;opacity:0;visibility:hidden}}
.w{{font-size:64px;font-weight:700;color:#fff;letter-spacing:-.5px;opacity:0;display:inline-block;
   text-shadow:0 0 10px rgba(0,0,0,.95),0 3px 8px rgba(0,0,0,.95),0 0 3px #000;-webkit-text-stroke:2px rgba(0,0,0,.65);paint-order:stroke fill}}
#fade{{position:absolute;inset:0;z-index:90;background:#000;opacity:0;pointer-events:none}}
</style></head><body>
<div id="root" data-composition-id="and-then-fisherman-v2" data-start="0" data-duration="{T}" data-width="1080" data-height="1920" data-fps="60">
<audio id="vo" src="assets/vo.mp3" data-start="0" data-duration="{VO}" data-track-index="10" data-volume="1"></audio>\n<audio id="sfx" src="assets/tick-bed.wav" data-start="0" data-duration="{T}" data-track-index="11" data-volume="1"></audio>
<div id="stg" class="clip" data-start="0" data-duration="{T}" data-track-index="1"><div id="stage">
{imgs}
</div></div>
<div id="vgl" class="clip" data-start="0" data-duration="{T}" data-track-index="2"><div id="vig"></div></div>
<div id="capl" class="clip" data-start="0" data-duration="{T}" data-track-index="3"><div id="caps"></div></div>
<div id="fdl" class="clip" data-start="0" data-duration="{T}" data-track-index="4"><div id="fade"></div></div>
</div>
<script>
const T={T}, tl=gsap.timeline({{paused:true}});
const STARTS={json.dumps(STARTS)}, ENDS={json.dumps(ENDS)}, MOVES={json.dumps(MOVES)};
const TILTS={json.dumps(TILTS)};
/* caméra snap : snaps expo.out + micro-tilt, Ken Burns linéaires, plans fixes ; fondu de 0,1 s entre images */
STARTS.forEach((s,n)=>{{
  const w='#w'+(n+1), im='#i'+(n+1), e=ENDS[n];
  tl.set(w,{{opacity:1,scale:1.015}},s);  /* 1,015 : couvre les coins pendant le micro-tilt de 0,4° */
  if(n>0) tl.fromTo(w,{{opacity:0}},{{opacity:1,duration:.1,ease:'none'}},s);
  MOVES[n+1].forEach(m=>m[1]===0?tl.set(im,{{scale:m[2],x:m[3],y:m[4]}},0):tl.to(im,{{scale:m[2],x:m[3],y:m[4],duration:m[1],ease:m[5]}},m[0]));
  tl.set(w,{{rotation:0}},s);
  TILTS[n+1].forEach(t=>{{tl.to(w,{{rotation:{TILT},duration:{TILT_UP},ease:'power2.out'}},t);tl.to(w,{{rotation:0,duration:{TILT_DOWN},ease:'sine.inOut'}},t+{TILT_UP});}});
  if(n<STARTS.length-1) tl.set(w,{{opacity:0}},e+.12);
}});
/* sous-titres mot à mot */
const CAPS={json.dumps(CAPS)};
const capsEl=document.getElementById('caps');
const chunks=CAPS.map((c,i)=>{{
  const el=document.createElement('div');el.className='chunk';el.id='c'+i;
  const ids=c.map((tk,j)=>{{const s=document.createElement('span');s.className='w';s.id='c'+i+'w'+j;s.textContent=tk[1];el.appendChild(s);return {{t:tk[0],id:s.id}}}});
  capsEl.appendChild(el);return {{el:'#c'+i,toks:ids}};
}});
chunks.forEach((c,i)=>{{
  tl.set(c.el,{{autoAlpha:1}},Math.max(0,c.toks[0].t-.04));
  c.toks.forEach(k=>tl.fromTo('#'+k.id,{{opacity:0,y:14,scale:.92}},{{opacity:1,y:0,scale:1,duration:.18,ease:'power2.out'}},Math.max(0,k.t-.04)));
  const nx=chunks[i+1];
  tl.set(c.el,{{autoAlpha:0}},nx?nx.toks[0].t-.05:{CAPS_END});
}});
tl.to('#fade',{{opacity:1,duration:.3,ease:'none'}},T-.3);
window.__timelines=window.__timelines||{{}};window.__timelines['and-then-fisherman-v2']=tl;
</script></body></html>
"""
(PROJ / "index.html").write_text(html, encoding="utf-8")
(PROJ / "snap-times.json").write_text(json.dumps(SNAPS), encoding="utf-8")


def tick_bed():
    """Piste de tics très légers (clics du kit, passe-bas 4,5 kHz, 24 dB sous la voix en RMS), un par snap."""
    import subprocess, numpy as np, soundfile as sf, tempfile
    sfx = ROOT / "tools" / "herk_motion" / "sfx"
    tmp = Path(tempfile.mkdtemp())
    for k in range(1, 5):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(sfx / f"click_{k}.wav"), "-af", "lowpass=f=4500", "-ac", "1", "-ar", "48000", str(tmp / f"t{k}.wav")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(PROJ / "assets" / "vo.mp3"), "-ac", "1", "-ar", "48000", str(tmp / "vo.wav")], check=True)
    v, sr = sf.read(tmp / "vo.wav")
    rms = lambda x: np.sqrt((x[np.abs(x) > 1e-4] ** 2).mean())
    ticks = [sf.read(tmp / f"t{k}.wav")[0] for k in range(1, 5)]
    bed = np.zeros(int(T * sr) + sr)
    for k, t in enumerate(SNAPS):
        w = ticks[k % 4]
        st = max(0, int((t - 0.004) * sr))
        bed[st:st + len(w)] += w * rms(v) * 10 ** (-24 / 20) / rms(w)
    bed = bed[:int(T * sr)]
    sf.write(PROJ / "assets" / "tick-bed.wav", np.stack([bed, bed], 1), sr)


tick_bed()
nm = sum(len(v) for v in MOVES.values())
print(len(SNAPS), "snaps (tics),", "index.html écrit,", len(chunks), "groupes de sous-titres,", len(SHOTS), "images,", nm, "mouvements, durée", T)
