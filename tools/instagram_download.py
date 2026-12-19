#!/usr/bin/env python3
"""Télécharge une vidéo Instagram (Reel ou post) en MP4 ou MP3 dans Téléchargements/Instagram.

Porte d'entrée Python de tools/instagram_downloader/ : les fiches du dashboard
n'ont le droit de lancer que Python (ALLOWED_TOOLS dans agent_launcher.py).

Usage : python tools/instagram_download.py "<url>" [--format best|mp3]
Une ligne par fichier (un carrousel en donne plusieurs), la dernière est un chemin absolu.
"""
import argparse
import subprocess
import sys
from pathlib import Path

SERVER = Path(__file__).resolve().parent / "instagram_downloader" / "server.js"


def main():
    parser = argparse.ArgumentParser(description="Télécharge une vidéo Instagram (Reel ou post).")
    parser.add_argument("url")
    parser.add_argument("--format", default="best", choices=["best", "mp3"])
    args = parser.parse_args()
    return subprocess.run(["node", str(SERVER), "get", args.url, args.format]).returncode


if __name__ == "__main__":
    sys.exit(main())
