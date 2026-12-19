"""Bibliothèque d'effets sonores UI générés par ElevenLabs (Sound Effects), gardés pour toutes les vidéos.

python tools/short_bleu/sfx_eleven.py                 -> génère les sons manquants dans tools/short_bleu/sfx_lib/
python tools/short_bleu/sfx_eleven.py --only whoosh   -> (re)génère un seul son (écrase)
Chaque son : <nom>.mp3 (brut ElevenLabs) + <nom>.wav (44,1 kHz mono, prêt pour sfx_build.py).
Coût : crédits ElevenLabs, environ proportionnel à la durée. Un son déjà présent n'est jamais regénéré sans --only.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")
LIB = Path(__file__).resolve().parent / "sfx_lib"

# nom : (prompt, durée en s)
SOUNDS = {
    "whoosh": ("Soft clean UI whoosh transition, fast airy swipe, modern app motion design, no music", 0.7),
    "click":  ("Single crisp soft mouse click, modern UI button press, clean, close mic", 0.5),
    "pop":    ("Soft bubbly UI pop, small element appearing, friendly app interface sound", 0.5),
    "tick":   ("Very short soft tick, subtle UI counter tick, clean digital", 0.5),
    "ding":   ("Bright soft success notification ding, modern app confirmation chime, short", 0.8),
    "key":    ("Single soft mechanical keyboard key press, clean close mic", 0.5),
    "typing": ("Fast soft keyboard typing burst on a laptop, clean, no background noise", 1.2),
    "err":    ("Soft short UI error buzz, gentle negative alert tone, modern app", 0.6),
    "unplug": ("Electrical cable unplugged with a small spark crackle, short", 0.8),
    "plug":   ("Plug clicking into a socket with a small electric zap, satisfying connect sound", 0.8),
    "crack":  ("Glass card cracking and snapping in two, short sharp crack", 0.8),
    "slot":   ("Slot machine digits rolling fast then locking, mechanical counter spin, short", 1.4),
    "drop":   ("Soft light plastic tiles dropping and landing on a table, quick cascade", 1.2),
    "stamp":  ("Heavy rubber stamp slam on paper, short punchy thud", 0.6),
    "chime":  ("Gentle two-note outro chime, warm and bright, modern app ending", 1.2),
}


def gen(name, prompt, dur, key):
    r = requests.post(
        "https://api.elevenlabs.io/v1/sound-generation",
        headers={"xi-api-key": key, "Content-Type": "application/json"},
        json={"text": prompt, "duration_seconds": dur, "prompt_influence": 0.6},
        timeout=120,
    )
    if r.status_code != 200:
        print(f"  ! {name} : ElevenLabs {r.status_code} {r.text[:300]}")
        return False
    mp3 = LIB / f"{name}.mp3"
    mp3.write_bytes(r.content)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ac", "1", "-ar", "44100", str(LIB / f"{name}.wav")], check=True)
    print(f"  ok {name} ({dur} s)")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    a = ap.parse_args()
    key = os.getenv("ELEVENLABS_API_KEY")
    if not key:
        sys.exit("ELEVENLABS_API_KEY manquant dans .env")
    LIB.mkdir(exist_ok=True)
    todo = {a.only: SOUNDS[a.only]} if a.only else {k: v for k, v in SOUNDS.items() if not (LIB / f"{k}.wav").exists()}
    if not todo:
        print("Rien à générer, la bibliothèque est complète.")
    for k, (p, d) in todo.items():
        gen(k, p, d, key)


if __name__ == "__main__":
    main()
