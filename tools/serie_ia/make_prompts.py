# -*- coding: utf-8 -*-
"""Série IA : vérifie le plan d'un épisode et fabrique TOUS les prompts (images + Veo) à partir des blocs fixes.

python tools/serie_ia/make_prompts.py <dossier_episode>
Lit   : plan.json (bible + scènes, format dans .claude/skills/serie-ia/SKILL.md)
Écrit : prompts_images.txt, prompts_veo.txt, script_lisible.md
Sort en code 1 si une règle bloquante casse : on ne génère RIEN dans Flow tant que ce script n'est pas vert.

Pourquoi : épisode test raté (2026-12-04) = Veo a inventé les répliques (dialogue absent des prompts),
personnages et lieux qui changent d'un plan à l'autre. Ici les prompts sont assemblés par code :
même bloc perso, même bloc lieu, mot pour mot, dans chaque plan où ils apparaissent.
"""
import json
import re
import sys
from pathlib import Path

ep = Path(sys.argv[1]).resolve()
P = json.loads((ep / "plan.json").read_text(encoding="utf-8"))
CH, LOC, SC = P["characters"], P["locations"], P["scenes"]
STYLE = P.get("style", "3D animated movie in the style of a modern Pixar film, expressive big eyes, cinematic lighting, rich colors")
LANG = P.get("lang", "French")
err, warn = [], []

for k, c in CH.items():
    for f in ("look", "voice", "tag"):
        if not c.get(f):
            err.append(f"perso {k} : champ '{f}' manquant")
for s in SC:
    sid = s["id"]
    if s.get("card"):
        continue
    if s.get("loc") not in LOC:
        err.append(f"{sid} : lieu '{s.get('loc')}' absent de la bible")
    for w in s.get("chars", []):
        if w not in CH:
            err.append(f"{sid} : perso '{w}' absent de la bible")
    lines = s.get("lines", [])
    if not lines and not s.get("silent_ok"):
        err.append(f"{sid} : aucune réplique (un plan muet doit être marqué silent_ok et justifié)")
    words = sum(len(l["text"].split()) for l in lines)
    if words > 20:
        err.append(f"{sid} : {words} mots, max 20 dans 8 s (sinon Veo coupe ou bâcle)")
    if len({l['who'] for l in lines}) > 2:
        err.append(f"{sid} : plus de 2 personnes parlent dans un plan de 8 s")
    for l in lines:
        if l["who"] not in s.get("chars", []):
            err.append(f"{sid} : {l['who']} parle mais n'est pas dans chars")
    if not s.get("action"):
        err.append(f"{sid} : il faut une action (ce qui bouge pendant le clip)")
if SC and not (SC[-1].get("cliff") or SC[-1].get("cta")):
    err.append("dernière scène : cliff=true (série, coupe en pleine phrase) ou cta=true (conte : question / mot en commentaire)")


# Jamais de prénom dans un prompt : l'IA ne sait pas qui est "NATHAN". Chaque perso a un `tag`
# visuel court ("the little boy in the red hoodie") qui remplace son nom partout (retour Zaki 2026-12-04).
def tag(n, cap=False):
    t = CH[n]["tag"]
    return t[0].upper() + t[1:] if cap else t


def sub(txt):
    for n in sorted(CH, key=len, reverse=True):
        txt = re.sub(r"(^|(?<=[.!?] ))" + n + r"(?![A-Za-z])", lambda m: m.group(1) + tag(n, True), txt)
        txt = re.sub(r"(?<![A-Za-z])" + n + r"(?![A-Za-z])", tag(n), txt)
    return txt


def look(names):
    return "Characters: " + " ".join(f"{tag(n, True)}: {CH[n]['look']}." for n in names)


img, veo, lis = [], [], [f"# {P.get('title', '')} — script lisible\n"]
for s in SC:
    sid = s["id"]
    if s.get("card"):
        lis.append(f"**{sid}** carton « {s['card']} » ({s.get('dur', 2)} s)\n")
        img.append(f"## {sid}\n{STYLE}, vertical 9:16. {s.get('image', '')} No text, no letters.\n")
        continue
    L = LOC[s["loc"]]
    place = f"{L['look']}, {s.get('time', L.get('time', ''))}, {L.get('light', '')}".strip(", ")
    img.append(f"## {sid}  [{s['loc']}]\n{STYLE}, vertical 9:16. Setting: {place}. {look(s['chars'])} "
               f"Scene: {sub(s.get('image', s['action']))}. " + (f"Facial expressions: {sub(s['emotion'])}. " if s.get("emotion") else "") + f"No text, no letters, no logos.\n")
    dia = " Then ".join(f'{tag(l["who"])} ({CH[l["who"]]["voice"]}{", " + l["tone"] if l.get("tone") else ""}) says: "{l["text"]}"' for l in s.get("lines", []))
    dia = dia[:1].upper() + dia[1:]
    veo.append(f"## {sid}  (image de début = {sid})\n{STYLE}. Setting: {place}. {look(s['chars'])} "
               f"Action: {sub(s['action'])}. " + (f"Emotions: {sub(s['emotion'])}. " if s.get("emotion") else "") + (f"Camera: {sub(s['camera'])}. " if s.get("camera") else "")
               + (f"Dialogue, lip-synced, in {LANG}, spoken exactly as written and nothing else: {dia} " if dia else "No dialogue. ")
               + "Same faces, outfits and room as the start image. No subtitles, no text on screen, no music.\n")
    lis.append(f"**{sid}** [{s['loc']}] {s['action']}\n" + "".join(f"- {l['who']} ({l.get('tone', '')}) : {l['text']}\n" for l in s.get("lines", [])))

# Fiches personnages : une image de référence par perso, à générer avant les scènes.
persos = [f"## {k}\n{STYLE}, vertical 9:16. Character reference sheet, full body, front view, neutral standing pose, plain light grey background. {tag(k, True)}: {c['look']}. No text, no letters, no logos.\n"
          for k, c in CH.items() if c.get("voice") != "none"]
(ep / "prompts_persos.txt").write_text("\n".join(persos), encoding="utf-8")
(ep / "prompts_images.txt").write_text("\n".join(img), encoding="utf-8")
(ep / "prompts_veo.txt").write_text("\n".join(veo), encoding="utf-8")
(ep / "script_lisible.md").write_text("\n".join(lis), encoding="utf-8")
for w in warn:
    print("⚠", w)
for e in err:
    print("✗", e)
print(f"{len(SC)} scènes, {sum(1 for s in SC if not s.get('card'))} clips Veo = {10 * sum(1 for s in SC if not s.get('card'))} crédits (Lite)")
sys.exit(1 if err else 0)
