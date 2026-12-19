# -*- coding: utf-8 -*-
"""Série IA : monte un épisode HyperFrames 9:16 à partir de plan.json + clips Veo vérifiés (voix d'origine).

python tools/serie_ia/build_serie.py <dossier_episode>
Lit   : plan.json, clips/<id>.mp4, clips/check.json (verify_clips.py), images/<id>.jpg (cartons), music.mp3 (option)
Options plan.json :
- intro {img, vo, text, sub} : avatar plein écran + voix (ex. Liam « Learn English through a story! ») avant la 1re scène
- recap {title, words:[{w, def}], per} : « Do you remember? » après la dernière scène, chaque mot puis son sens
  (façon quiz : le mot d'abord, le sens 1 s après). Ne pas y mettre le mot du quiz final.
Écrit : <dossier_episode>/hf/  → aperçu : python tools/herk_motion/review_studio.py <ep>/hf --live

Règles tirées de l'épisode 1 raté (2026-12-04) :
- son = celui du clip Veo (lèvres synchro), jamais une autre voix par-dessus ;
- chaque clip est coupé autour de la parole (pas de temps mort, pas de fin de clip qui « reset ») ;
- enchaînement en fondu 0,3 s comme les références (clips IA « en fondu continu ») ; coupe franche seulement si cut=true ;
- sous-titres = texte du script (pas Whisper), couleur du perso qui parle, mot clé surligné.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "videos" / "what-if-hooks" / "khabib" / "assets"
XF, PRE, POST = 0.30, 0.30, 0.35
END_CARD = P_END = None

ep = Path(sys.argv[1]).resolve()
P = json.loads((ep / "plan.json").read_text(encoding="utf-8"))
chk_f = ep / "clips" / "check.json"
CHK = json.loads(chk_f.read_text(encoding="utf-8")) if chk_f.exists() else {}
COL = {k: v.get("color", "#FFD23F") for k, v in P["characters"].items()}


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


bad = [s["id"] for s in P["scenes"] if not s.get("card") and not CHK.get(s["id"], {}).get("ok") and not s.get("force")]
if bad:
    sys.exit(f"✗ clips non vérifiés ou KO : {bad}. Lancer verify_clips.py, montrer à Zaki, ou mettre force=true s'il valide.")

hf = ep / "hf"
for d in ("clips", "vo", "img"):
    (hf / "assets" / d).mkdir(parents=True, exist_ok=True)
shutil.copy(KIT / "gsap.min.js", hf / "assets")
if not (hf / "assets" / "fonts").exists():
    shutil.copytree(KIT / "fonts", hf / "assets" / "fonts")

INTRO = P.get("intro")
ID = 0.0
if INTRO:
    for k in ("img", "vo"):
        shutil.copy(ep / INTRO[k], hf / "assets" / "img" / Path(INTRO[k]).name)
    ID = round(max(2.4, dur(ep / INTRO["vo"]) + 0.5), 3)
t, shots, caps, prev_loc = ID, [], [], None
for s in P["scenes"]:
    sid = s["id"]
    if s.get("card"):
        d = s.get("dur", 2.2)
        shots.append(dict(id=sid, start=round(t, 3), dur=d, card=s["card"], clip=False, tr="cut", punch=False))
        t += d
        prev_loc = None
        continue
    src = ep / "clips" / f"{sid}.mp4"
    L = dur(src)
    c = CHK.get(sid, {})
    if c.get("end"):
        a, b = max(0.0, c["start"] - PRE), min(L - 0.05, c["end"] + POST)
    else:
        a, b = 0.0, min(L - 0.05, s.get("dur", 3.0))
    a, b = s.get("trim", [a, b])
    d = round(b - a, 3)
    fade = bool(shots) and not s.get("cut") and prev_loc is not None
    start = round(t - XF, 3) if fade else round(t, 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", str(src), "-t", f"{d:.3f}", "-an",
                    "-vf", "scale=1080:1920:flags=lanczos,fps=30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                    str(hf / "assets" / "clips" / f"{sid}.mp4")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", str(src), "-t", f"{d:.3f}", "-vn", "-af",
                    f"afade=t=in:d=0.05,afade=t=out:st={max(d - 0.12, 0):.3f}:d=0.12", "-b:a", "192k",
                    str(hf / "assets" / "vo" / f"{sid}.mp3")], check=True)
    # sous-titres : texte du script réparti sur la fenêtre de parole, au prorata des lettres
    lines = s.get("lines", [])
    if lines and c.get("end"):
        s0, s1 = start + (c["start"] - a), start + (c["end"] - a)
        chunks = []
        for l in lines:
            cur = []
            for w in l["text"].split():
                cur.append(w)
                if len(cur) == 4 or (len(cur) >= 2 and w[-1] in ".?!,—"):
                    chunks.append((cur, l))
                    cur = []
            if cur:
                chunks.append((cur, l))
        tot = sum(len(" ".join(x)) for x, _ in chunks)
        ct = s0
        for x, l in chunks:
            cd = (s1 - s0) * len(" ".join(x)) / tot
            caps.append(dict(t=round(ct, 3), d=round(max(cd, 0.3), 3), w=x, who=l["who"], key=l.get("key", ""), fr=l.get("fr", "")))
            ct += cd
    shots.append(dict(id=sid, start=start, dur=d, clip=True, tr="fade" if fade else "cut",
                      punch=bool(s.get("cliff") or s.get("punch")), card=None))
    t = start + d
    prev_loc = s["loc"]
END_CARD = 2.0 if P.get("end_card") else 0
QUIZ = P.get("quiz")  # {q, options:[...], cta, dur} : écran quiz avant le carton de fin
QD = QUIZ.get("dur", 5.0) if QUIZ else 0
if QUIZ:
    last = [x for x in shots if x["clip"]][-1]["id"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", str(hf / "assets" / "clips" / f"{last}.mp4"),
                    "-frames:v", "1", str(hf / "assets" / "img" / "quiz_bg.jpg")], check=True)
RECAP = P.get("recap")
R_T = round(t, 3)
RPER = RECAP.get("per", 1.9) if RECAP else 0
RD = round(1.0 + RPER * len(RECAP["words"]) + 0.4, 3) if RECAP else 0
if RECAP:
    last = [x for x in shots if x["clip"]][-1]["id"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", str(hf / "assets" / "clips" / f"{last}.mp4"),
                    "-frames:v", "1", str(hf / "assets" / "img" / "quiz_bg.jpg")], check=True)
t += RD
Q_T = round(t, 3)
TOTAL = round(t + QD + END_CARD, 3)

(hf / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
    "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
    "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
(hf / "meta.json").write_text(json.dumps({"id": P["id"], "name": P["id"], "width": 1080, "height": 1920, "fps": 30}, indent=2))
(hf / "transcript.json").write_text(json.dumps(
    [{"text": w, "start": c["t"] + c["d"] * k / len(c["w"]), "end": c["t"] + c["d"] * (k + 1) / len(c["w"])}
     for c in caps for k, w in enumerate(c["w"])], indent=1))

media = []
for n, s in enumerate(shots):
    if s["clip"]:
        media.append(f'<video class="vid" id="v_{s["id"]}" src="assets/clips/{s["id"]}.mp4" muted playsinline data-start="{s["start"]:.3f}" '
                     f'data-duration="{s["dur"]:.3f}" data-media-start="0" data-track-index="{20 + n % 2}"></video>')
        media.append(f'<audio id="a_{s["id"]}" src="assets/vo/{s["id"]}.mp3" data-start="{s["start"]:.3f}" data-duration="{s["dur"]:.3f}" '
                     f'data-track-index="{10 + n % 2}" data-volume="1"></audio>')
if INTRO:
    media.append(f'<audio id="a_intro" src="assets/img/{Path(INTRO["vo"]).name}" data-start="0.2" data-duration="{ID - 0.2:.3f}" '
                 f'data-track-index="12" data-volume="1"></audio>')
if (ep / "music.mp3").exists():
    shutil.copy(ep / "music.mp3", hf / "assets" / "music.mp3")
    media.append(f'<audio id="music" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="9" data-volume="0.14"></audio>')
quiz_html = (f'<div id="quiz"><img src="assets/img/quiz_bg.jpg"><div class="qq">{QUIZ["q"]}</div><div class="qs">'
             + "".join(f'<div class="qo"><b>{chr(65 + i)}</b>{o}</div>' for i, o in enumerate(QUIZ["options"]))
             + f'</div><div class="qc">{QUIZ.get("cta", "")}</div><div class="qbar"><i></i></div></div>') if QUIZ else ""
intro_html = (f'<div id="intro"><img src="assets/img/{Path(INTRO["img"]).name}"><div class="it">{INTRO.get("text", "")}</div>'
              f'<div class="is">{INTRO.get("sub", "")}</div></div>') if INTRO else ""
recap_html = (f'<div id="recap"><img src="assets/img/quiz_bg.jpg"><div class="rt">{RECAP.get("title", "Do you remember?")}</div><div class="rs">'
              + "".join(f'<div class="rw"><b>{w["w"]}</b><span>{w["def"]}</span></div>' for w in RECAP["words"])
              + '</div></div>') if RECAP else ""
cards = "\n".join(f'<div class="card" id="c_{s["id"]}"><span>{s["card"]}</span></div>' for s in shots if s["card"])

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{P['id']}</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Inter";src:url("assets/fonts/Inter-Var.woff2") format("woff2");font-weight:100 900}}
*{{box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Inter,sans-serif;color:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.vid{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;opacity:0;visibility:hidden;will-change:transform,opacity}}
.card{{position:absolute;inset:0;background:#000;opacity:0;visibility:hidden}}
.card span{{position:absolute;left:0;right:0;top:880px;text-align:center;font-family:Georgia,'Times New Roman',serif;font-size:96px;font-weight:400;font-style:italic;color:#fff}}
#tag{{position:absolute;left:50px;top:70px;background:rgba(0,0,0,.55);border:3px solid #fff;border-radius:18px;padding:8px 26px;font-size:44px;font-weight:900;letter-spacing:2px}}
#caps{{position:absolute;left:60px;right:60px;top:1150px;height:260px}}
.c{{position:absolute;left:0;right:0;top:0;text-align:center;font-size:80px;font-weight:900;line-height:1.15;letter-spacing:-1px;text-transform:uppercase;
  opacity:0;visibility:hidden;color:#fff;-webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.7)}}
.c .k{{background:{P.get('key_color', '#FF2E88')};color:#fff;-webkit-text-stroke:0;border-radius:12px;padding:0 14px;box-decoration-break:clone}}
#quiz{{position:absolute;inset:0;opacity:0;visibility:hidden;background:#000}}
#quiz img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(18px) brightness(.38);transform:scale(1.1)}}
#quiz .qq{{position:absolute;left:70px;right:70px;top:420px;text-align:center;font-size:84px;font-weight:900;line-height:1.15}}
#quiz .qq em{{font-style:normal;background:{P.get('key_color', '#FF2E88')};color:#000;border-radius:14px;padding:0 16px}}
#quiz .qs{{position:absolute;left:90px;right:90px;top:800px;display:flex;flex-direction:column;gap:40px}}
#quiz .qo{{display:flex;align-items:center;gap:34px;background:rgba(255,255,255,.12);border:4px solid rgba(255,255,255,.85);border-radius:30px;padding:26px 38px;font-size:66px;font-weight:800;opacity:0}}
#quiz .qo b{{display:inline-flex;align-items:center;justify-content:center;width:92px;height:92px;border-radius:50%;background:#fff;color:#000;font-size:56px;flex:none}}
#quiz .qc{{position:absolute;left:0;right:0;top:1480px;text-align:center;font-size:66px;font-weight:800;color:{P.get('key_color', '#FF2E88')}}}
#quiz .qbar{{position:absolute;left:90px;right:90px;top:1620px;height:18px;border-radius:9px;background:rgba(255,255,255,.25);overflow:hidden}}
#quiz .qbar i{{position:absolute;left:0;top:0;bottom:0;width:100%;background:#fff;transform-origin:left}}
#end{{position:absolute;inset:0;background:#000;opacity:0;visibility:hidden}}
#intro{{position:absolute;inset:0;background:#0b1428;opacity:0;visibility:hidden;overflow:hidden}}
#intro img{{position:absolute;left:0;top:170px;width:1080px;height:1920px;object-fit:cover;transform-origin:50% 75%}}
#intro .it{{position:absolute;left:60px;right:60px;top:230px;text-align:center;font-size:118px;font-weight:900;line-height:1.05;letter-spacing:-2px;text-transform:uppercase}}
#intro .it em{{font-style:normal;background:{P.get('key_color', '#FF2E88')};color:#000;border-radius:16px;padding:0 18px}}
#intro .is{{position:absolute;left:0;right:0;top:520px;text-align:center;font-size:72px;font-weight:800;color:{P.get('key_color', '#FF2E88')}}}
#recap{{position:absolute;inset:0;opacity:0;visibility:hidden;background:#000}}
#recap img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(18px) brightness(.32);transform:scale(1.1)}}
#recap .rt{{position:absolute;left:60px;right:60px;top:300px;text-align:center;font-size:96px;font-weight:900;line-height:1.1}}
#recap .rs{{position:absolute;left:80px;right:80px;top:560px;display:flex;flex-direction:column;gap:46px}}
#recap .rw{{opacity:0}}
#recap .rw b{{display:inline-block;background:{P.get('key_color', '#FF2E88')};color:#000;border-radius:18px;padding:4px 24px;font-size:76px;font-weight:900;text-transform:uppercase}}
#recap .rw span{{display:block;margin-top:12px;padding-left:8px;font-size:56px;font-weight:700;opacity:0}}
.c .fr{{display:block;margin-top:14px;font-size:46px;font-weight:700;text-transform:none;letter-spacing:0;color:{P.get('key_color', '#FF2E88')};-webkit-text-stroke:6px #000}}
#end .sub{{top:1080px;font-size:64px;font-weight:700;letter-spacing:0}}
#end span{{position:absolute;left:0;right:0;top:820px;text-align:center;font-size:170px;font-weight:900;letter-spacing:-3px}}
</style></head><body>
<div id="root" data-composition-id="{P['id']}" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(media)}
<div id="stg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1">
{cards}
{intro_html}
{recap_html}
{quiz_html}
  <div id="tag">{P.get('title', '')}</div>
  <div id="caps"></div>
  <div id="end"><span>{P.get('end_card') or ''}</span><span class="sub">{P.get('end_sub', '')}</span></div>
</div>
</div>
<script>
const SH={json.dumps(shots)}, CAPS={json.dumps(caps)}, COL={json.dumps(COL)}, T={TOTAL}, ENDC={END_CARD}, XF={XF}, QT={Q_T}, QD={QD}, ID={ID}, RT={R_T}, RD={RD}, RPER={RPER};
const M=gsap.timeline({{paused:true}}), $=s=>document.querySelector(s);
SH.forEach((s,i)=>{{
  const v=$('#v_'+s.id), end=s.start+s.dur;
  if(s.card){{const c='#c_'+s.id;M.set(c,{{opacity:1,visibility:'visible'}},s.start).set(c,{{opacity:0,visibility:'hidden'}},end)
     .fromTo(c+' span',{{opacity:0}},{{opacity:1,duration:.3,ease:'none'}},s.start+.1);return;}}
  if(s.tr==='fade'&&i) M.set(v,{{visibility:'visible'}},s.start).fromTo(v,{{opacity:0}},{{opacity:1,duration:XF,ease:'none'}},s.start);
  else M.set(v,{{opacity:1,visibility:'visible'}},s.start);
  M.set(v,{{opacity:0,visibility:'hidden'}},end);
  if(s.punch) M.fromTo(v,{{scale:1.0}},{{scale:1.14,duration:.35,ease:'power3.out'}},s.start).to(v,{{scale:1.2,duration:Math.max(s.dur-.35,.1),ease:'none'}},s.start+.35);
  else if(!s.card) M.fromTo(v,{{scale:1.0}},{{scale:1.03,duration:s.dur,ease:'none'}},s.start);
}});
const box=$('#caps');
CAPS.forEach(c=>{{
  const d=document.createElement('div'); d.className='c';
  d.innerHTML=c.w.map(w=>{{const k=c.key&&w.replace(/[^\\p{{L}}']/gu,'').toLowerCase()===c.key.toLowerCase();
    return k?`<span class="k">${{w}}</span>`:w}}).join(' ')+(c.fr&&c.key&&c.w.some(w=>w.replace(/[^\\p{{L}}']/gu,'').toLowerCase()===c.key.toLowerCase())?`<span class="fr">${{c.key.toLowerCase()}} = ${{c.fr}}</span>`:'');
  box.appendChild(d);
  M.set(d,{{opacity:1,visibility:'visible'}},c.t).fromTo(d,{{scale:.8}},{{scale:1,duration:.12,ease:'back.out(2)'}},c.t)
   .set(d,{{opacity:0,visibility:'hidden'}},c.t+c.d);
}});
if(ID){{M.set('#tag',{{opacity:0}},0).set('#tag',{{opacity:1}},ID).set('#intro',{{opacity:1,visibility:'visible'}},0)
 .fromTo('#intro img',{{scale:1.15,y:80}},{{scale:1,y:0,duration:.6,ease:'back.out(1.6)'}},0)
 .to('#intro img',{{scale:1.06,duration:ID-.6,ease:'none'}},.6)
 .fromTo('#intro .it',{{y:-60,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'back.out(2)'}},.15)
 .fromTo('#intro .is',{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}},.6)
 .to('#intro',{{opacity:0,duration:.25,ease:'none'}},ID-.25).set('#intro',{{visibility:'hidden'}},ID);}}
if(RD){{M.set('#tag',{{opacity:0}},RT).set('#recap',{{opacity:1,visibility:'visible'}},RT)
 .fromTo('#recap .rt',{{y:40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:'power3.out'}},RT);
 document.querySelectorAll('#recap .rw').forEach((w,i)=>{{const a=RT+1+i*RPER;
  M.fromTo(w,{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.3,ease:'power3.out'}},a)
   .fromTo(w.querySelector('span'),{{opacity:0,y:10}},{{opacity:1,y:0,duration:.3}},a+1.0);}});
 M.set('#recap',{{opacity:0,visibility:'hidden'}},RT+RD);}}
if(QD){{M.set('#tag',{{opacity:0}},QT).set('#quiz',{{opacity:1,visibility:'visible'}},QT)
 .fromTo('#quiz .qq',{{y:40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:'power3.out'}},QT)
 .fromTo('#quiz .qo',{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.3,stagger:.35,ease:'power3.out'}},QT+.5)
 .fromTo('#quiz .qc',{{opacity:0}},{{opacity:1,duration:.3}},QT+1.7)
 .fromTo('#quiz .qbar i',{{scaleX:1}},{{scaleX:0,duration:QD-1.7,ease:'none'}},QT+1.7)
 .set('#quiz',{{opacity:0,visibility:'hidden'}},QT+QD);}}
if(ENDC){{M.set('#tag',{{opacity:0}},T-ENDC);
M.set('#end',{{opacity:1,visibility:'visible'}},T-ENDC).fromTo('#end span',{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:'back.out(1.8)'}},T-ENDC+.2);}}
M.set({{}},{{}},T);
window.__timelines=window.__timelines||{{}};window.__timelines['{P['id']}']=M;
</script></body></html>
"""
(hf / "index.html").write_text(html, encoding="utf-8")
print("ok", hf, "durée", TOTAL, "s,", len(shots), "plans")
