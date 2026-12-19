
# Format 1 : What if (hook célèbre + histoire en anglais)

Ancien skill `/what-if`, archivé dans `archives/skills/what-if/` le 2026-12-05 et intégré ici.

> **Règle du 2026-12-05 :** la chaîne vise le monde entier. Sur les nouvelles vidéos, les 3 mots clés sont expliqués **en anglais simple**, pas traduits en français. Les vidéos déjà publiées gardent leur traduction. Durée totale visée : **plus de 60 s** (monétisation TikTok), alors que les 4 premières faisaient 41 à 55 s. Il faut allonger l'histoire ou ajouter le quiz de fin.

Projet test anglais-stories (depuis le 2026-11-28). Modèles validés le 2026-11-30 : `videos/what-if-dagestan` (premier, hook Islam Makhachev) et `videos/what-if-hooks/` (Khabib, Goggins, Kobe).

**Le format, en une ligne** : hook réel de 2-3 s, puis « What if you … one year with X? » en 40 à 55 s de voix, une image par phrase clé, puis « Three words you learned today », puis « Follow for the next story ».

## Ce qui est figé (validé par Zaki)

- **Hook** : vrai clip de la star, 2-3 s, sa phrase culte. Sous-titres jaunes 96 px (pas si le clip a déjà des sous-titres incrustés).
- **Perso** : silhouette noire mate sans visage, deux yeux blancs lumineux. **Papakha blanche seulement si l'histoire se passe au Dagestan.** Sinon : tête lisse, pas de chapeau.
- **Style image** : `vivid digital comic book illustration, bold clean black outlines, rich saturated colors, crisp cel shading, webtoon panel, 9:16, no text, no logos`. Images vives, jamais ternes. Les célébrités nommées passent dans Flow.
- **Caméra** : zooms lents, fondus fantôme, coups de zoom + secousse sur les chocs. **Pas de coupes vives en série** (refusé). Exception : les cartes « 6 MONTHS / 1 YEAR / DAY 3 » sur image assombrie.
- **Ouverture** : l'image du coach serrée sur le visage de la star, en zoom arrière. On la revoit en entier plus tard.
- **Mots clés** : 3 par vidéo, en jaune, avec leur traduction française en dessous **pendant** la vidéo.
- **Récap de fin** : 3 cartes images tirées de la vidéo, le mot anglais seul. **Jamais de français dans le récap.**
- **Son** : voix seule, normalisée à -14 LUFS. Pas de musique.

## Étapes

### 1. Hooks (si Zaki n'a pas donné la star)
Proposer 3 stars avec une phrase culte (sport, discipline, business). Avant de choisir, **vérifier que le clip se télécharge** :
```
yt-dlp --flat-playlist --print "%(id)s | %(duration)s | %(view_count)s | %(title)s" "ytsearch4:<star> <phrase>"
yt-dlp -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 -o "clips/%(id)s.%(ext)s" <url>
```
Contrôles : `ffprobe` (codec, résolution, `color_transfer` = bt709). **Un clip HDR (arib-std-b67, bt2020) fait planter le rendu** : le convertir en SDR (`zscale` + `tonemap=hable`) avant tout. Vérifier que c'est **la vraie voix** de la star (transcrire, `transcribe_words.py --lang en`). Couper le hook : `ffmpeg -ss <début-0.1> -to <fin+0.1> … hooks/<slug>.mp4`.

### 2. Script
- Anglais simple (B1), phrases courtes, 2e personne, arc jour 1 → mois → 1 an.
- 40 à 55 s de voix, environ 110 mots.
- **Chiffres et heures en toutes lettres** (« four in the morning », pas « 4 A.M. »), sinon la voix ElevenLabs les lit en français.
- Finir par : `Three words you learned today. W1, W2, W3. Follow for the next story.`
- Le mettre dans un Claude Doc (Zaki génère la voix depuis là). Voix utilisée : Tariq (Commanding and Resolute), ElevenLabs.

### 3. Images dans Google Flow (0 crédit)
Pilotage Claude in Chrome : `https://labs.google/fx/tools/flow` → Nouveau projet. Réglages : Image, **9:16, Nano Banana Pro, x3**. Vérifier « 0 crédits ».
- Référence : importer une image du perso (Dagestan : `what-if-dagestan/assets/img/01.jpg` ; hors Dagestan : `what-if-hooks/images/b08.jpg`, sans chapeau). Import : patcher `HTMLInputElement.prototype.click` pour capturer l'input file, puis `file_upload`.
- Pour chaque scène : `+` du prompt → recherche de la référence → la sélectionner → « Ajouter au prompt » → taper le prompt → envoyer.
- **20 s d'écart entre deux envois.** Plus vite, Flow répond « activité inhabituelle » et tout échoue.
- 10 à 13 scènes par vidéo, nommées par code (k01, g05, b09…). Prompt = SCÈNE + « the same faceless matte pitch-black figure with two glowing white eyes as the reference » (+ « bald smooth head with no hat » hors Dagestan) + STYLE.
- Téléchargement : ouvrir l'image → icône Télécharger → **1K**. Zaki a donné son accord pour que Claude télécharge lui-même.
- Ranger en `images/<code>.jpg` et faire une planche (une image par scène) pour vérifier : bon perso, pas de chapeau hors Dagestan, pas de logo lisible.

### 4. Montage
Copier un dossier modèle et adapter la config dans `videos/what-if-hooks/build_wi.py` (dict `CFG`) :
- `voice`, `tr` (transcript de la voix), `hook`, `hookpos` (cadrage du hook en object-position), `hookwords` (mots + temps dans le clip, vide si sous-titres incrustés).
- `fix` (noms mal transcrits : Habib → Khabib), `merge` (take + down → takedown).
- `key` (3 mots → traduction FR), `recap` (mot, image, cadrage).
- `shots` : (début de phrase, image, effet, options). Effets : `in`, `out`, `drift`, `punch`, `flash`, `big` (carton texte).

```
python tools/herk_motion/transcribe_words.py voix/vN.mp3 voix/tN --lang en
python videos/what-if-hooks/build_wi.py <slug>
cd videos/what-if-hooks/<slug> && npx hyperframes check && npx hyperframes snapshot --frames 16
```
Lire les planches de contrôle avant de montrer quoi que ce soit.

### 5. Aperçu, puis rendu
- Aperçu : `python tools/herk_motion/review_studio.py videos/what-if-hooks/<slug> --live --port <libre>`. **Vérifier le port avant** (`netstat -ano | grep :<port>`) : 3020 et 3040 sont souvent pris par d'anciennes vidéos. Donner les liens à Zaki (il ne voit pas le panneau navigateur de l'app).
- Après son OK seulement :
```
npx hyperframes render -o renders/what-if-<slug>.mp4 --workers 2 --low-memory-mode --protocol-timeout 900000 --sdr --quiet
ffmpeg -i renders/what-if-<slug>.mp4 -c:v libx264 -crf 19 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -movflags +faststart "Téléchargements/Vidéo/anglais-stories/What-if-<Slug>.mp4"
```
- Rendu en arrière-plan (6 à 10 min par vidéo). Rien n'est publié sans demande.

## Points de vigilance
- Droits : les extraits de stars sont protégés. 2-3 s maximum, toujours suivis de l'histoire.
- Ressemblance des célébrités : OK pour Zaki, ne pas en rajouter.
- Ne jamais reprendre la vidéo d'un créateur telle quelle : seul le principe est repris.
