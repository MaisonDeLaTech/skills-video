"""Voix d'un épisode de série IA : un MP3 par réplique, une voix ElevenLabs par personnage.

python tools/serie_ia/voices.py <dossier_episode>   (lit lines.json, écrit voix/<id>-<who>.mp3 + voix/durees.json)
--force pour régénérer une réplique déjà faite. --only 07,11 pour ne refaire que celles-là.
Modèle eleven_v4 (balises d'émotion [whispering], [sad]… acceptées).
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")
ap = argparse.ArgumentParser()
ap.add_argument("ep")
ap.add_argument("--model", default="eleven_v4")
ap.add_argument("--force", action="store_true")
ap.add_argument("--only", default="")
a = ap.parse_args()

ep = Path(a.ep)
cfg = json.loads((ep / "lines.json").read_text(encoding="utf-8"))
out = ep / "voix"
out.mkdir(exist_ok=True)
key = os.getenv("ELEVENLABS_API_KEY") or sys.exit("ELEVENLABS_API_KEY manquant")
only = set(filter(None, a.only.split(",")))
durees = {}
for ln in cfg["lines"]:
    f = out / f"{ln['id']}-{ln['who'].lower()}.mp3"
    if (only and ln["id"] not in only) or (f.exists() and not a.force and not only):
        pass
    else:
        r = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{cfg['voices'][ln['who']]}",
            headers={"xi-api-key": key, "Content-Type": "application/json"},
            json={"text": ln["text"], "model_id": a.model},
            timeout=180,
        )
        if r.status_code != 200:
            sys.exit(f"{ln['id']} ElevenLabs {r.status_code}: {r.text[:300]}")
        f.write_bytes(r.content)
        print("ok", f.name)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True).stdout.strip()
    durees[ln["id"]] = round(float(d), 2)
(out / "durees.json").write_text(json.dumps(durees, indent=1), encoding="utf-8")
print("total", round(sum(durees.values()), 1), "s")
