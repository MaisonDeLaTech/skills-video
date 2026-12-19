# -*- coding: utf-8 -*-
"""
Bibliothèque de logos pour avatar-motion (library/logos/ + logos.json).

  python logos.py import "<dossier>"   # importe les logos de Zaki (noms de fichiers -> slug)
  python logos.py get <slug> [...]     # absent ? télécharge depuis Simple Icons (SVG officiel, gratuit)
  python logos.py list

Dans storyboard.json : "prop": {"type": "logo", "logo": "gemini", "nom": "Gemini 4", "label": "Google"}
compose.py résout "logo" -> fichier de la bibliothèque, le copie dans le projet.
"""
import json
import re
import shutil
import sys
import unicodedata
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
LOGOS = HERE / "library" / "logos"
INDEX = LOGOS / "logos.json"

# fichiers sans nom parlant dans le dossier de Zaki (identifiés à l'oeil le 2026-10-08)
RENAME = {
    "2fe77c40e6ab4b44b8fe4f9e0334f403": "whatsapp",
    "67e6555e1181d5a20276037695a6fd1f": "x",
    "eca7b32552f609484e7cf226de7b4375": "google",
}
ALIAS = {"chat gpt": "chatgpt", "chatgpt logo": "chatgpt", "claude ai": "claude", "wattsap": "whatsapp",
         "midjournee": "midjourney", "eleven labs": "elevenlabs", "suno ai": "suno", "kimi ai": "kimi",
         "grok ai": "grok", "after effect": "after-effects", "speakly genspark": "genspark", "google maps": "google-maps"}


def slug(name: str) -> str:
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(logo)\b", "", s).strip()
    s = re.sub(r"\s+\d+$", "", s).strip()          # "gemini logo 2" -> variante
    s = ALIAS.get(s, s)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def load():
    return json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {}


def save(idx):
    LOGOS.mkdir(parents=True, exist_ok=True)
    INDEX.write_text(json.dumps(idx, ensure_ascii=False, indent=2), encoding="utf-8")


def cmd_import(folder):
    idx = load()
    for f in sorted(Path(folder).iterdir()):
        if f.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".svg"}:
            continue
        s = RENAME.get(f.stem) or slug(f.stem)
        variante = re.search(r"\s(\d+)$", f.stem)
        key = f"{s}-{variante.group(1)}" if variante else s
        if key in idx and not variante:
            key = f"{s}-{f.suffix.lower().strip('.')}"
        dest = LOGOS / f"{key}{f.suffix.lower()}"
        LOGOS.mkdir(parents=True, exist_ok=True)
        shutil.copy(f, dest)
        idx[key] = {"file": dest.name, "source": "zaki"}
        print(f"OK {key:<16} <- {f.name}")
    save(idx)


def get(s):
    idx = load()
    if s in idx:
        return LOGOS / idx[s]["file"]
    url = f"https://cdn.simpleicons.org/{s}"
    dest = LOGOS / f"{s}.svg"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=20).read()
    except Exception as e:
        print(f"!! {s} introuvable (local + Simple Icons) : {e}")
        return None
    LOGOS.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    idx[s] = {"file": dest.name, "source": "simpleicons"}
    save(idx)
    print(f"OK {s} <- Simple Icons")
    return dest


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "import":
        cmd_import(sys.argv[2])
    elif c == "get":
        for s in sys.argv[2:]:
            print(get(s))
    elif c == "list":
        for k, v in sorted(load().items()):
            print(f"{k:<18} {v['file']:<28} {v['source']}")
