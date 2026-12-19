# -*- coding: utf-8 -*-
"""Monte un épisode de série IA (images Flow + voix par réplique) en projet HyperFrames 9:16.

python tools/serie_ia/build_episode.py <dossier_episode>
Lit : lines.json (répliques + voix), montage.json (plans), voix/<id>-<who>.mp3, images/<img>.jpg
Écrit : <dossier_episode>/hf/ (index.html, assets/, transcript.json, meta.json, hyperframes.json)
Aperçu : python tools/herk_motion/review_studio.py <dossier_episode>/hf --live

Plans (montage.json) : img, fx (in / out / drift / punch), origin, lines [ids] ou card + dur.
Sous-titres : 1 à 3 mots en majuscules, le mot clé de la réplique (keys) en couleur.
Coupes franches entre les plans (comme les séries TikTok), fin coupée net puis carton end_card.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "videos" / "what-if-hooks" / "khabib" / "assets"   # gsap + polices déjà en place
GAP, LEAD, TAIL, END_CARD = 0.30, 0.25, 0.35, 2.4

ep = Path(sys.argv[1]).resolve()
L = json.loads((ep / "lines.json").read_text(encoding="utf-8"))
M = json.loads((ep / "montage.json").read_text(encoding="utf-8"))
lines = {ln["id"]: ln for ln in L["lines"]}
mp3 = {i: ep / "voix" / f"{i}-{ln['who'].lower()}.mp3" for i, ln in lines.items()}


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout)


# Début / fin de parole réels de chaque réplique (Whisper, mis en cache)
cache = ep / "voix" / "speech.json"
speech = json.loads(cache.read_text()) if cache.exists() else {}
todo = [i for i in lines if i not in speech]
if todo:
    from faster_whisper import WhisperModel
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    for i in todo:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3[i]), "-f", "f32le", "-ar", "16000", "-ac", "1", "-"],
                             capture_output=True).stdout
        segs, _ = wm.transcribe(np.frombuffer(raw, np.float32).copy(), word_timestamps=True)
        ws = [w for s in segs for w in s.words]
        speech[i] = [ws[0].start, ws[-1].end] if ws else [0, dur(mp3[i])]
    cache.write_text(json.dumps(speech, indent=1))

ncache_f = ep / "clips" / "words.json"
ncache = json.loads(ncache_f.read_text()) if ncache_f.exists() else {}


def native_words(src):
    """Mots + temps de la voix d'origine d'un clip (Whisper, cache clips/words.json)."""
    if src.name not in ncache:
        from faster_whisper import WhisperModel
        wm = WhisperModel("base.en", device="cpu", compute_type="int8")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-f", "f32le", "-ar", "16000", "-ac", "1", "-"],
                             capture_output=True).stdout
        segs, _ = wm.transcribe(np.frombuffer(raw, np.float32).copy(), word_timestamps=True, vad_filter=True)
        ncache[src.name] = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
        ncache_f.write_text(json.dumps(ncache, indent=1))
    return ncache[src.name]


# Timeline
t, shots, audios, caps = 0.0, [], [], []
for si, sh in enumerate(M["shots"]):
    start = t
    if sh.get("native"):
        # son d'origine du clip Veo (voix + lèvres synchro) : le plan dure jusqu'à la fin de la parole
        src = ep / "clips" / f"{sh['img']}.mp4"
        ws = [(sh.get("fix", {}).get(w, w), x, y) for w, x, y in native_words(src)] if sh.get("caps", True) else []
        d = sh.get("dur") or (min(dur(src) - 0.05, ws[-1][2] + 0.35) if ws else 3.0)
        audios.append((f"n_{sh['img']}", t, d))
        cur = []
        for k, (w, a, b) in enumerate(ws):
            if a >= d:
                break
            cur.append((w, a, b))
            if len(cur) == 3 or w[-1] in ".?!," or k == len(ws) - 1:
                caps.append(dict(t=round(t + cur[0][1], 3), d=round(max(cur[-1][2] - cur[0][1], 0.25), 3),
                                 w=[x[0] for x in cur], who=sh.get("who", ""), key=sh.get("key", "")))
                cur = []
        t += d
    elif sh.get("card"):
        t += sh.get("dur", 2.0)
    else:
        t += LEAD
        for k, i in enumerate(sh["lines"]):
            if k:
                t += GAP
            d = dur(mp3[i])
            audios.append((i, t, d))
            s0, s1 = speech[i]
            text = lines[i]["text"]
            words = [w for w in " ".join(p.split("]")[-1] for p in text.split("[")).split() if w]
            # morceaux de 1 à 3 mots, temps au prorata des lettres
            chunks, cur = [], []
            for w in words:
                cur.append(w)
                if len(cur) == 3 or w[-1] in ".?!,—":
                    chunks.append(cur)
                    cur = []
            if cur:
                chunks.append(cur)
            tot = sum(len(" ".join(c)) for c in chunks)
            ct = t + s0
            for c in chunks:
                cd = (s1 - s0) * len(" ".join(c)) / tot
                caps.append(dict(t=round(ct, 3), d=round(cd, 3), w=c, who=lines[i]["who"], key=M["keys"].get(i, "")))
                ct += cd
            t += d
        last = si == len(M["shots"]) - 1
        t += 0.0 if (last and M.get("cut_end")) else TAIL
    shots.append(dict(sh, start=round(start, 3), dur=round(t - start, 3)))
TOTAL = round(t + (END_CARD if M.get("end_card") else 0), 3)

# Projet HyperFrames
hf = ep / "hf"
(hf / "assets" / "img").mkdir(parents=True, exist_ok=True)
(hf / "assets" / "vo").mkdir(parents=True, exist_ok=True)
shutil.copy(KIT / "gsap.min.js", hf / "assets")
if not (hf / "assets" / "fonts").exists():
    shutil.copytree(KIT / "fonts", hf / "assets" / "fonts")
(hf / "assets" / "clips").mkdir(parents=True, exist_ok=True)
for s in shots:
    shutil.copy(ep / "images" / f"{s['img']}.jpg", hf / "assets" / "img")
    src = ep / "clips" / f"{s['img']}.mp4"
    s["clip"] = src.exists()
    if s["clip"]:
        # muet, 1080x1920, ralenti si le plan dure plus que le clip (jamais d'image figée)
        k = max(1.0, (s["dur"] + 0.1) / dur(src))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-an", "-vf",
                        f"setpts={k:.4f}*PTS,scale=1080:1920:flags=lanczos,fps=30", "-c:v", "libx264", "-crf", "18",
                        "-pix_fmt", "yuv420p", str(hf / "assets" / "clips" / f"{s['img']}.mp4")], check=True)
        if s.get("native"):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-t", f"{s['dur']:.3f}", "-vn", "-af",
                            f"afade=t=out:st={max(s['dur'] - 0.12, 0):.3f}:d=0.12", "-b:a", "192k",
                            str(hf / "assets" / "vo" / f"n_{s['img']}.mp3")], check=True)
for a in audios:
    if a[0] in lines:
        shutil.copy(mp3[a[0]], hf / "assets" / "vo" / f"{a[0]}.mp3")
(hf / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
    "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
    "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
(hf / "meta.json").write_text(json.dumps({"id": M["id"], "name": M["id"], "width": 1080, "height": 1920, "fps": 30}, indent=2))
(hf / "transcript.json").write_text(json.dumps(
    [{"text": w, "start": c["t"] + c["d"] * k / len(c["w"]), "end": c["t"] + c["d"] * (k + 1) / len(c["w"])}
     for c in caps for k, w in enumerate(c["w"])], indent=1))

video_html = "\n".join(
    f'<video class="vid" id="v{n:02d}" src="assets/clips/{s["img"]}.mp4" muted playsinline data-start="{s["start"]:.3f}" '
    f'data-duration="{s["dur"]:.3f}" data-media-start="0" data-track-index="{20 + n}" style="transform-origin:{s.get("origin", "50% 50%")}"></video>'
    for n, s in enumerate(shots) if s["clip"])
shot_html = "\n".join(
    f'  <div data-layout-allow-overflow class="shot{" tr" if s["clip"] else ""}" id="s{n:02d}">'
    + ("" if s["clip"] else f'<img src="assets/img/{s["img"]}.jpg" style="transform-origin:{s.get("origin", "50% 50%")}">')
    + (f'<div class="card"><span>{s["card"]}</span></div>' if s.get("card") else "") + "</div>"
    for n, s in enumerate(shots))
audio_html = "\n".join(
    f'<audio id="a{i}" src="assets/vo/{i}.mp3" data-start="{st:.3f}" data-duration="{d:.3f}" data-track-index="{10 + n % 2}" data-volume="1"></audio>'
    for n, (i, st, d) in enumerate(audios))

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{M['id']}</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:"Inter";src:url("assets/fonts/Inter-Var.woff2") format("woff2");font-weight:100 900}}
*{{box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Inter,sans-serif;color:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#000}}
.shot{{position:absolute;inset:0;overflow:hidden;opacity:0;visibility:hidden;background:#000}}
.shot.tr{{background:transparent}}
.vid{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;opacity:0;visibility:hidden}}
.shot img{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;will-change:transform}}
.card{{position:absolute;left:0;right:0;top:700px;text-align:center}}
.card span{{display:inline-block;font-size:128px;font-weight:900;line-height:1.02;letter-spacing:-2px;max-width:900px;
  background:linear-gradient(180deg,#FFF6C8 0%,#F7C948 45%,#B7791F 100%);-webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 6px 0 #5a3a08) drop-shadow(0 18px 30px rgba(0,0,0,.8))}}
#tag{{position:absolute;left:50px;top:70px;background:rgba(0,0,0,.55);border:3px solid #fff;border-radius:18px;padding:8px 26px;
  font-size:44px;font-weight:900;letter-spacing:2px}}
#caps{{position:absolute;left:50px;right:50px;top:1240px;height:240px}}
.c{{position:absolute;left:0;right:0;top:0;text-align:center;font-size:92px;font-weight:900;line-height:1.05;letter-spacing:-1px;
  text-transform:uppercase;opacity:0;visibility:hidden;color:#fff;
  -webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 8px 22px rgba(0,0,0,.7)}}
#end{{position:absolute;inset:0;background:#000;opacity:0;visibility:hidden}}
#end span{{position:absolute;left:0;right:0;top:820px;text-align:center;font-size:170px;font-weight:900;letter-spacing:-3px}}
</style></head><body>
<div id="root" data-composition-id="{M['id']}" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{audio_html}
{video_html}
<div id="stg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1">
{shot_html}
  <div id="tag">{M.get('title', '')}</div>
  <div id="caps"></div>
  <div id="end"><span>{M.get('end_card', '')}</span></div>
</div>
</div>
<script>
const SH={json.dumps([dict(id=f"s{n:02d}", start=s["start"], dur=s["dur"], fx=s.get("fx", "in"), card=bool(s.get("card")), clip=s["clip"]) for n, s in enumerate(shots)])};
const CAPS={json.dumps(caps)}, COL={json.dumps(M.get("colors", {}))}, T={TOTAL}, ENDC={END_CARD if M.get("end_card") else 0};
const M=gsap.timeline({{paused:true}}), $=s=>document.querySelector(s);
SH.forEach(s=>{{
  const el=$('#'+s.id), im=s.clip?$('#v'+s.id.slice(1)):el.querySelector('img');
  M.set(el,{{opacity:1,visibility:'visible'}},s.start).set(el,{{opacity:0,visibility:'hidden'}},s.start+s.dur);
  if(s.clip){{M.set(im,{{opacity:1,visibility:'visible'}},s.start).set(im,{{opacity:0,visibility:'hidden'}},s.start+s.dur);
    if(s.fx==='punch'){{M.fromTo(im,{{scale:1.0}},{{scale:1.12,duration:.3,ease:'power3.out'}},s.start);}}
    else M.fromTo(im,{{scale:1.0}},{{scale:1.04,duration:s.dur,ease:'none'}},s.start);}}
  else {{
  if(s.fx==='in') M.fromTo(im,{{scale:1.0}},{{scale:1.13,duration:s.dur,ease:'none'}},s.start);
  else if(s.fx==='out') M.fromTo(im,{{scale:1.18}},{{scale:1.0,duration:s.dur,ease:'none'}},s.start);
  else if(s.fx==='drift') M.fromTo(im,{{scale:1.1,x:-35}},{{scale:1.12,x:35,duration:s.dur,ease:'none'}},s.start);
  else if(s.fx==='punch'){{M.fromTo(im,{{scale:1.0}},{{scale:1.17,duration:.35,ease:'power3.out'}},s.start)
     .to(im,{{scale:1.23,duration:Math.max(s.dur-.35,.1),ease:'none'}},s.start+.35);}}
  }}
  if(s.card){{const c=el.querySelector('.card span');
    M.fromTo(c,{{scale:.4,opacity:0,y:60}},{{scale:1,opacity:1,y:0,duration:.55,ease:'back.out(1.7)'}},s.start+.15)
     .to(c,{{scale:1.06,duration:s.dur-.7,ease:'none'}},s.start+.7);}}
}});
const box=$('#caps');
CAPS.forEach(c=>{{
  const d=document.createElement('div'); d.className='c';
  d.innerHTML=c.w.map(w=>{{const k=c.key&&w.replace(/[^A-Za-z']/g,'').toLowerCase()===c.key.toLowerCase();
    return k?`<span style="color:${{COL[c.who]||'#FF4FA3'}}">${{w}}</span>`:w}}).join(' ');
  box.appendChild(d);
  M.set(d,{{opacity:1,visibility:'visible'}},c.t).fromTo(d,{{scale:.82}},{{scale:1,duration:.12,ease:'back.out(2)'}},c.t)
   .set(d,{{opacity:0,visibility:'hidden'}},c.t+c.d);
}});
M.set('#tag',{{opacity:0}},T-ENDC);
if(ENDC){{M.set('#end',{{opacity:1,visibility:'visible'}},T-ENDC)
  .fromTo('#end span',{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:'back.out(1.8)'}},T-ENDC+.25);}}
M.set({{}},{{}},T);
window.__timelines=window.__timelines||{{}};window.__timelines['{M['id']}']=M;
</script></body></html>
"""
(hf / "index.html").write_text(html, encoding="utf-8")
print("ok", hf, "durée", TOTAL, "s,", len(shots), "plans,", len(audios), "répliques")
