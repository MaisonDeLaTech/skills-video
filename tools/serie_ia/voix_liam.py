# -*- coding: utf-8 -*-
"""Voix Liam (ElevenLabs eleven_v4, réglages validés dans references/voices-english.md) pour un texte court.

python tools/serie_ia/voix_liam.py "<texte>" <sortie.mp3>
Usage : intro avatar des vidéos Learn English (« Learn English through a story! »), outros, récaps.
"""
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")
KEY = os.getenv("ELEVENLABS_API_KEY")
VOICE = "TX3LPaxmHKxFdv7VOQHJ"  # Liam, américain, énergique
MODEL = "eleven_v4"

text, out = sys.argv[1], Path(sys.argv[2])
if not KEY:
    sys.exit("ELEVENLABS_API_KEY manquante dans .env")
r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}",
                  headers={"xi-api-key": KEY, "Content-Type": "application/json"},
                  json={"text": text, "model_id": MODEL,
                        "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.5,
                                           "use_speaker_boost": True, "speed": 0.95}},
                  timeout=120)
if r.status_code != 200:
    sys.exit(f"TTS {r.status_code}: {r.text[:300]}")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(r.content)
print("ok", out)
