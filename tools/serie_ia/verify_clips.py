# -*- coding: utf-8 -*-
"""Série IA : contrôle chaque clip Veo téléchargé contre le script (avant tout montage).

python tools/serie_ia/verify_clips.py <dossier_episode> [scene_id ...]
Lit   : plan.json + clips/<id>.mp4
Écrit : clips/check.json  {id: {said, expected, score, start, end, ok}}  (utilisé par build_serie.py)
Un clip est OK si ce que Whisper entend ressemble au texte prévu (score >= 0.7).
Un clip KO = on le montre à Zaki, on ne régénère PAS sans son accord (crédits).
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

ep = Path(sys.argv[1]).resolve()
only = set(sys.argv[2:])
P = json.loads((ep / "plan.json").read_text(encoding="utf-8"))
out_f = ep / "clips" / "check.json"
out = json.loads(out_f.read_text()) if out_f.exists() else {}
LANG = {"french": "fr", "english": "en", "arabic": "ar"}.get(P.get("lang", "French").lower(), "fr")
wm = WhisperModel("small", device="cpu", compute_type="int8")
norm = lambda t: re.sub(r"[^\w' ]", "", t.lower()).split()

for s in P["scenes"]:
    sid, f = s["id"], ep / "clips" / f"{s['id']}.mp4"
    if s.get("card") or not f.exists() or (only and sid not in only):
        continue
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ar", "16000", "-ac", "1", "-"],
                         capture_output=True).stdout
    segs, _ = wm.transcribe(np.frombuffer(raw, np.float32).copy(), word_timestamps=True, vad_filter=True, language=LANG)
    ws = [w for sg in segs for w in sg.words]
    said = " ".join(w.word.strip() for w in ws)
    exp = " ".join(l["text"] for l in s.get("lines", []))
    score = difflib.SequenceMatcher(None, norm(said), norm(exp)).ratio() if exp else (1.0 if not ws else 0.5)
    out[sid] = dict(said=said, expected=exp, score=round(score, 2),
                    start=round(ws[0].start, 2) if ws else 0, end=round(ws[-1].end, 2) if ws else 0,
                    ok=score >= 0.7)
    print(("OK " if out[sid]["ok"] else "KO ") + f"{sid} {score:.2f} | prévu: {exp} | entendu: {said}")
out_f.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
