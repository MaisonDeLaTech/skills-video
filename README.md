# Skills vidéo pour Claude Code

Mes skills pour faire des vidéos (shorts, YouTube, anglais) avec Claude Code + HyperFrames. 100 % code, montage local.

## Installation (10 min)

1. Installe [Claude Code](https://claude.com/claude-code), Python 3.11+, Node 20+ et ffmpeg.
2. Clone ce dépôt **dans ton dossier perso** sous le nom `skills-video` :
   ```
   cd ~
   git clone https://github.com/bibarschalabi-code/skills-video.git
   ```
3. Clone le kit de montage de Nate Herk (licence MIT) **à côté** :
   ```
   git clone https://github.com/nateherkai/herk-edit-kit.git
   cd herk-edit-kit && npm install
   ```
4. Outils Python :
   ```
   cd ~/skills-video
   pip install -r requirements.txt
   playwright install chromium
   ```
5. Copie `.env.example` en `.env` et mets ta clé ElevenLabs (voix off).
6. Installe les skills HyperFrames : `npx skills add heygen-com/hyperframes` (ou depuis Claude Code : demande-lui d'installer HyperFrames).
7. Ouvre Claude Code **dans `~/skills-video`** : les skills se chargent tout seuls. Tape `/short-bleu`, `/metics-motion`, etc.

Les chemins attendus : `~/skills-video` (ce dépôt) et `~/herk-edit-kit` (le kit). Si tu les mets ailleurs, dis-le à Claude.

## Les skills

| Skill | Ce qu'il fait | A besoin de |
|---|---|---|
| [`/short-bleu`](.claude/skills/short-bleu) | Short 9:16 « tuto en étapes sur une timeline », fond blanc à grille, tête qui parle, cartes UI | `tools/short_bleu`, `tools/herk_motion` (studio), ta tête dans `tools/short_bleu/assets` |
| [`/metics-motion`](.claude/skills/metics-motion) | Vidéo YouTube 16:9 style Metics (cartes 3D, bleu et lavande, volet diagonal). Version basique | `tools/metics_motion`, `tools/herk_motion`, `references/styles/metics-ai-agent` |
| [`/metics-motion-plus`](.claude/skills/metics-motion-plus) | Même style, version développée + bibliothèque d'animations + montage long | `tools/metics_motion_plus`, `tools/herk_motion`, `tools/short_bleu/sfx_lib` |
| [`/video-youtube`](.claude/skills/video-youtube) | Démarche complète d'une vidéo YouTube longue : référence, script, tournage OBS, montage, miniature | **`/metics-motion` ou `/metics-motion-plus`** + `/herk-motion` pour le montage, `workflows/video-youtube-outil.md` |
| [`/herk-motion`](.claude/skills/herk-motion) | Motion design style Herk (typo cinétique, titres chrome), utilisé par video-youtube | `tools/herk_motion`, le kit `herk-edit-kit` |
| [`/apprendre-anglais`](.claude/skills/apprendre-anglais) | Chaîne Learn English : 4 formats (What if, Say it right, Race English, Histoire virale) | `tools/serie_ia`, `tools/herk_motion`, `/anglais_format_sombre` |
| [`/anglais_format_sombre`](.claude/skills/anglais_format_sombre) | Conte moral en anglais, fond noir à la craie, héros stickman | `tools/herk_motion`, `references/viral-library/recode-mind.md` |

### Qui dépend de qui

```
video-youtube ──> metics-motion  (basique)
              └─> metics-motion-plus (développée)
              └─> herk-motion
apprendre-anglais ──> anglais_format_sombre (format « sagesse noir et or »)
tous ──> tools/herk_motion (studio de montage, transcription, vérif du rendu)
```

## Le studio de montage

`tools/herk_motion/review_studio.py` + `review_studio.html` : aperçu de la vidéo en direct, tu entoures une zone, tu écris ton commentaire à un instant précis, et il te donne le prompt à coller dans Claude.

```
cd ~/herk-edit-kit/video-projects/<ma-video>
python ~/skills-video/tools/herk_motion/review_studio.py . --live --port 3020
```
Puis ouvre http://localhost:3020.

Rendu final : `npx hyperframes render --quality high --fps 30 --output renders/<nom>.mp4`, puis `python ~/skills-video/tools/herk_motion/verify_render.py . renders/<nom>.mp4`.

## À savoir

- **Pas de clés dans ce dépôt.** Mets les tiennes dans `.env` (jamais publié, il est dans `.gitignore`).
- **Pas de visage.** Les images de ma tête ne sont pas incluses : ajoute la tienne (voir `tools/short_bleu/assets/A-AJOUTER.md`).
- Les skills parlent de « Zaki » : c'est moi. Remplace par ton prénom si tu veux, ou laisse, ça marche pareil.
- Les règles perso (Drive, voix ElevenLabs précises, réseaux) sont des exemples : adapte-les.
- `tools/livraison_drive.py` (envoi dans Google Drive) est optionnel : il te faut ton propre `credentials/youtube_client_secret.json` Google OAuth.
