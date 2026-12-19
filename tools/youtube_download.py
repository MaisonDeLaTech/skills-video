#!/usr/bin/env python3
"""Télécharge une vidéo YouTube en MP4 ou MP3 dans Téléchargements/YouTube.

Porte d'entrée Python de tools/youtube_downloader/ : les fiches du dashboard
n'ont le droit de lancer que Python (ALLOWED_TOOLS dans agent_launcher.py).

Usage : python tools/youtube_download.py "<url>" [--format best|1080|720|480|mp3]
Dernière ligne de sortie = chemin absolu du fichier.
"""
import argparse
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parent / "youtube_downloader" / "server.js"


def main():
    parser = argparse.ArgumentParser(description="Télécharge une vidéo YouTube.")
    parser.add_argument("url")
    parser.add_argument("--format", default="best", choices=["best", "1080", "720", "480", "mp3"])
    args = parser.parse_args()
    return subprocess.run(["node", str(SERVER), "get", args.url, args.format]).returncode


if __name__ == "__main__":
    sys.exit(main())
