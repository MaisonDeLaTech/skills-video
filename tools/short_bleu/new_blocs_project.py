# -*- coding: utf-8 -*-
"""Crée un projet short-bleu « à blocs » (nouveaux formats B à G, ou A épuré) prêt à storyboarder.

  python tools/short_bleu/new_blocs_project.py <slug> <voix.mp3> [--titre "Mon titre"] [--caps-bas]
         [--cles "mot1,mot2"] [--gras "mot3,mot4"] [--lime "mot5"] [--accent violet|#HEX]

Fait tout le mécanique, sans rien demander :
  1. crée herk-edit-kit/video-projects/<slug>/ (meta.json 1080x1920 30 fps, hyperframes.json, assets/)
  2. copie gsap, polices, head.png, talk.webp, logos, blocks.js/.css, la voix en assets/vo.mp3
  3. transcrit la voix mot à mot (tools/herk_motion/transcribe_words.py) → transcript.json
  4. écrit index.html depuis tools/short_bleu/gabarit_blocs.html, avec la durée et le bloc CAPS
     déjà rempli (groupes de 3 à 6 mots coupés à la ponctuation ; --cles = mots en serif encadré,
     --gras = mots en gras, --lime = mots surlignés vert fluo ; --accent violet = accent #4B2FE6
     au lieu du bleu, style « 4 styles de montage »). Le storyboard reste à écrire (marqueur __STORYBOARD__ → vide).
Ensuite : écrire le storyboard dans index.html avec MB.<bloc>(…) aux temps de transcript.json,
puis `npx hyperframes check` et les snapshots (voir SKILL.md étapes 7 à 10).
"""
import argparse, json, os, re, shutil, subprocess, sys, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]            # AIS-OS
SB = ROOT / "tools" / "short_bleu"
KIT = ROOT.parent / "herk-edit-kit" / "video-projects"
REF = KIT / "monteur-ia"


def duration(mp3):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
                         capture_output=True, text=True).stdout.strip()
    return round(float(out) + 0.6, 2)


def build_caps(words, keys, bold, lime=()):
    keys = {k.lower() for k in keys}; bold = {b.lower() for b in bold}; lime = {l.lower() for l in lime}
    lines, cur = [], []
    for i, w in enumerate(words):
        txt = w["text"].strip()
        if not txt:
            continue
        bare = re.sub(r"[^\wÀ-ÿ'’-]", "", txt).lower()
        pref = "*" if bare in keys else ("!" if bare in bold else ("~" if bare in lime else ""))
        cur.append(f'{w["start"]:.2f}|{pref}{txt.replace(" ", "_")}')
        end_punct = re.search(r"[.!?…,:;]$", txt)
        if len(cur) >= 6 or (len(cur) >= 3 and end_punct) or (re.search(r"[.!?…]$", txt) and cur):
            lines.append(" ".join(cur)); cur = []
    if cur:
        lines.append(" ".join(cur))
    return "\n".join(lines).replace("`", "'")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug"); ap.add_argument("voix")
    ap.add_argument("--titre", default=None)
    ap.add_argument("--caps-bas", action="store_true")
    ap.add_argument("--cles", default=""); ap.add_argument("--gras", default="")
    ap.add_argument("--lime", default=""); ap.add_argument("--accent", default="bleu")
    a = ap.parse_args()
    dst = KIT / a.slug
    (dst / "assets").mkdir(parents=True, exist_ok=True)
    for f in ["gsap.min.js", "claude.png", "chatgpt.png", "instagram.jpg"]:
        if (REF / "assets" / f).exists():
            shutil.copy(REF / "assets" / f, dst / "assets" / f)
    for f in (SB / "assets").iterdir():
        if f.is_file():
            shutil.copy(f, dst / "assets" / f.name)
    if not (dst / "assets" / "fonts").exists():
        shutil.copytree(REF / "assets" / "fonts", dst / "assets" / "fonts")
    for f in ["blocks.js", "blocks.css"]:
        shutil.copy(SB / "blocks" / f, dst / "assets" / f)
    shutil.copy(REF / "hyperframes.json", dst / "hyperframes.json")
    json.dump({"id": a.slug, "name": a.slug, "width": 1080, "height": 1920, "fps": 30},
              open(dst / "meta.json", "w"), indent=2)
    shutil.copy(a.voix, dst / "assets" / "vo.mp3")
    dur = duration(dst / "assets" / "vo.mp3")
    tr = dst / "transcript.json"
    if not tr.exists():
        subprocess.run([sys.executable, str(ROOT / "tools" / "herk_motion" / "transcribe_words.py"),
                        str(dst / "assets" / "vo.mp3"), str(dst)], check=True)
    words = json.load(open(tr, encoding="utf-8"))
    caps = build_caps(words, [k for k in a.cles.split(",") if k], [b for b in a.gras.split(",") if b],
                      [l for l in a.lime.split(",") if l])
    accent = {"bleu": "#2F66F0", "violet": "#4B2FE6"}.get(a.accent, a.accent)
    html = (SB / "gabarit_blocs.html").read_text(encoding="utf-8")
    html = (html.replace("__SLUG__", a.slug).replace("__DUR__", str(dur)).replace("__TITLE__", a.titre or a.slug).replace("__ACCENT__", accent)
                .replace("__CAPPOS__", "bottom" if a.caps_bas else "").replace("__CAPS__", caps)
                .replace("__STORYBOARD__", "/* storyboard à écrire ici */"))
    out = dst / "index.html"
    if out.exists():
        print("index.html existe déjà : non écrasé. Nouveau gabarit dans index.new.html")
        out = dst / "index.new.html"
    out.write_text(html, encoding="utf-8")
    print(f"OK {dst}  durée {dur}s  {len(caps.splitlines())} lignes de sous-titres")


if __name__ == "__main__":
    main()
