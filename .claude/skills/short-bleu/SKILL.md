---
name: short-bleu
description: Système complet « vidéo virale + offre » au style @mrcreates.ai (22 reels analysés le 2026-11-14) - transforme un sujet de veille (ou un sujet, un reel, un MP3) en fiche vidéo + offre (format A à G, hook testé, mot-clé, ressource gratuite, offre payante, DM automatique), pour n'importe quel domaine (IA, BTP, RH, créateurs…), puis monte la vidéo avec la bibliothèque de 55 blocs animés (tools/short_bleu/blocks). Format historique validé le 2026-11-12 (reel Monteur IA) - fond blanc à grille, timeline bleue verticale à gauche avec la tête noir et blanc de Zaki qui parle et descend d'étape en étape (pastille « 01 App desktop »…), sous-titres mot à mot en haut avec mots clés en serif italique encadrés de bleu, une scène de cartes UI animées par étape, intro « formation payante cassée », fin « commente MOT + abonne-toi », effets sonores UI doux. Variante validée le 2026-11-14 (reel Mascotte) - frise d'étapes horizontale + la tête de Zaki en souris qui clique, planche de poses générées dans son Flow, + prompt de miniature (titre noir + étiquette bleue, carte UI, sticker tête). 100 % code (HyperFrames), gratuit. Use when Zaki dit "short-bleu", "short bleu", "même format que Monteur IA", "comme le reel qu'on a fait", "format timeline", "recrée ce short Instagram en français", ou dépose un reel de référence / un lien YouTube ou Instagram (téléchargé puis analysé automatiquement) / un script en étapes / un MP3 pour ce format. Aussi quand Zaki dit "transforme ma veille en vidéos", "crée une offre avec une vidéo virale", "quelle vidéo pour vendre X", "fiche vidéo + offre", "format mrcreates", "court méta", "vitrine", ou donne un sujet à rendre viral pour vendre ou gagner de l'audience.
---

# Mode stratège (à lire en premier) : sujet → vidéo virale + offre

Base de connaissances : `analyses/00-synthese.md` (chiffres des 22 reels) + `analyses/01…22` (fiches image par image).
Les 4 playbooks (ce dossier, `playbook/`) :
- `01-script.md` : les 7 formats (A tuto · B court méta · C vitrine · D liste · E un outil · F framework · G diagnostic), 18 hooks chiffrés, relances, fin, checklist.
- `02-offre.md` : l'échelle des offres, la chaîne sujet → ressource → mot-clé → offre payante → pont, les 3 modèles de DM, la transposition à d'autres domaines.
- `03-animations.md` : toutes les animations vues, classées par rôle, avec le bloc de code qui les fait.
- `04-veille-vers-video.md` : trier la veille (`veille/briefs/AAAA-MM-JJ.json`, `news/`), fiche par sujet, exemple.

**Quand Zaki donne sa veille ou un sujet** (sans MP3) : régime 2, tout d'un bloc, un seul arrêt.
1. Trier (grille de `04`), garder les 3 meilleurs sujets.
2. Une fiche complète par sujet (modèle de `04`) : but, cible, format, hook, chaîne d'offre, **script oral complet**, storyboard (phrase → bloc), barre de progression, DM, ressource, miniature.
3. Livrer les 3 fiches **dans un Claude Doc** (règle de l’étape 2). Zaki choisit et valide le script → je génère la voix (étape 3) → il vérifie le MP3 → on passe au montage.

**Montage des formats B à G (et A épuré)** avec la bibliothèque de blocs :
```bash
python tools/short_bleu/new_blocs_project.py <slug> "<voix.mp3>" --cles "mot1,mot2" --gras "mot3" [--caps-bas]
```
Crée le projet herk-edit-kit, copie assets + blocs, transcrit, écrit `index.html` (gabarit `tools/short_bleu/gabarit_blocs.html`) avec durée et sous-titres déjà remplis. Il reste à écrire le storyboard : `MB.<bloc>(ST, temps_du_mot, {…})` (catalogue `03-animations.md`, tous les blocs acceptent `out:`). Puis étapes 7 à 11 ci-dessous (check, snapshots, sons, aperçu, rendu, miniature).
Démo de chaque bloc : `python tools/short_bleu/blocks/build_gallery.py` → `video-projects/short-bleu-blocs`.
Le format A « timeline verticale » historique reste le gabarit `template.html` (sections 1 à 11).
**Public (retour du 2026-11-15)** : le contenu organique (Instagram, shorts) vise une **audience large qualifiée IA** (toutes niches, particuliers compris, qui achètent un système ou une formation IA). Jamais écrire pour le BTP ou la cible de prospection de `context/` : un hook « chantier » ne parle pas à 99 % des gens sur Instagram. Exemples et situations universels (mails, clients, rendez-vous, journée).
**Voix** : `tts_elevenlabs.py … --model eleven_v4` (multilingual_v2 jugée « horrible »). Puis **toujours resserrer** : `python tools/short_bleu/tighten_retime.py <projet> --gap 0.18 --tempo 1.03`. Réglage validé le 2026-11-16 (free-claude) : `--gap 0.10 --tempo 1.12` était trop rapide (« il est rapide un peu ») ; viser la durée du reel de référence à ±3 s. Marche même après le storyboard : le timeline passe par `assets/timewarp.js`, les temps du storyboard restent ceux de la voix d'origine, puis relancer `python sfx_build.py`.
**Créativité du montage (retour du 2026-11-15)** : ne jamais reprendre un montage validé à la lettre.
1. Écrire d'abord le **plan phrase par phrase** en tête du storyboard : temps → ce qu'on voit → bloc → mouvement de caméra.
2. Piocher dans **tout** le catalogue (`03-animations.md`) selon le sens de chaque phrase, mélanger les grammaires (planche + caméra, transitions écran `wipe` / `ball` / `ray`, téléphone, badge, stack, choice, keys, dm…).
3. Créer **au moins une animation nouvelle** par vidéo, inspirée de l'existant. Une **mise en scène d'ensemble différente** à chaque vidéo (planche en serpent, bureau de cartes inclinées, colonne qui descend…).
4. Caméra au centre : zooms, dézooms, passages, coupes cachées sous une transition, un retour en arrière (callback), un recul final.
Exemples : `tri-mails-v3` (bureau de cartes inclinées, `css:transform:rotate()` sur `MB.frame` + `rest:-angle` dans `cam.go`), `4-styles` (planche en serpent). `MB.badge` : ajouter `tl.set(bd,{autoAlpha:0},0)` puis `tl.set(bd,{autoAlpha:1},t)`, sinon il est visible avant sa chute.
**Retours visuels du 2026-11-16 (free-claude, réf. reel 5 FreeLLMAPI)** :
- Visuels **grands** : la carte principale prend presque toute la largeur (~980 px), chiffres clés 130-190 px, pilules 50-60 px, nœuds d'arbre 280 px. Zaki compare à la référence : si c'est plus petit, il le voit.
- Fond comme la référence : grille claire qui **s'efface vers les bords** (masque radial sur `.mb-frame::before`), page nuit à points.
- Quand la référence a une animation précise (anneau 3D de cartes, compteur machine à sous…), **la refaire**, ne pas la remplacer par une autre. Anneau 3D : `free-claude/index.html` (`.stage3 / .tilt3 / .ring3 / .c3`).
- Projet modèle « escalier + câble » : `herk-edit-kit/video-projects/free-claude` (9 pages en diagonale, câble bleu où file la requête, recul final).

**Règles qui ne bougent pas** : toujours un mot-clé (sans, 0,02 % de commentaires) ; offre de préférence à nous (niveau 4-5) ; ressource montrée à l'écran ; le DM vend, pas la vidéo.

# short-bleu (short bleu) : le format « tuto en étapes sur une timeline »

**Référence validée** : `..\herk-edit-kit\video-projects\monteur-ia\` (rendu `Downloads\Monteur-IA-reel.mp4`). Toujours la rouvrir pour copier un composant.
**Variante « mascotte-curseur » validée le 2026-11-14** : `..\herk-edit-kit\video-projects\mascotte\` (rendu `Downloads\Mascotte-reel.mp4`, 36 s, 6 étapes). Frise d'étapes **horizontale** sous les cartes + la tête de Zaki qui sert de **souris** et clique. Détail en section 6 bis. La rouvrir pour copier le curseur, la frise et l'intro.
**Gabarit** : `tools/short_bleu/template.html` (= index.html validé, 81,6 s, 16 scènes). **Assets** : `tools/short_bleu/assets/` (head.png, talk.webp, logos). Polices : `tools/metics_motion/fonts/`.
**Outils** : `tighten_voice.py` · `make_talk_sprite.py` · `make_clip_sprite.py` (rush → sprite, `--cutout` détoure) · `sfx_template.py` · `finalize.py` (dans `tools/short_bleu/`) + `transcribe_words.py`, `review_studio.py`, `verify_render.py` de `tools/herk_motion/`.

## Règles du 2026-12-07
- **Zone visible dans le fil Insta** : le fil recadre en 4:5, donc sous-titres, films, tête/sticker et CTA restent entre **y 285 et y 1635** (sur 1920). Rien d'important en dessous.
- **Deux exemples maximum**, chacun expliqué et gardé assez longtemps à l'écran. Pas une rafale d'exemples qui passent vite.

## Entrées possibles
- **Un lien** (YouTube ou Instagram) : je télécharge, j'analyse, je continue. Voir « 0. Entrée par lien » juste dessous.
- **Un reel de référence** déjà téléchargé (fichier déposé, ou dans `Downloads\Instagram` / `Downloads\YouTube`).
- **Un sujet ou un script** en étapes.
- **Un MP3** ElevenLabs déjà généré.
Ce que Zaki fait lui-même : valider le script dans le Claude Doc, écouter le MP3, et si besoin une nouvelle vidéo d'avatar. La voix, je la génère moi-même via l'API ElevenLabs (règle du 2026-12-05).

## 0. Entrée par lien (sans rien demander)
Zaki colle un lien avec `/short-bleu`. Je ne demande pas s'il faut télécharger : le lien **est** la référence.
1. Choisir l'outil selon le domaine du lien :
   - `youtube.com`, `youtu.be` (Short ou long) :
     `python tools/youtube_download.py "<url>" --format 1080` (H.264, lisible par ffmpeg). Timeout 600000 ms, pas en arrière-plan.
   - `instagram.com/reel/`, `/reels/`, `/p/`, `/tv/` :
     `python tools/instagram_download.py "<url>" --format best`. Timeout 300000 ms, pas en arrière-plan.
   - Autre site (TikTok…) : aucun des deux outils ne le prend. Le dire en une ligne et demander le MP4.
2. La **dernière ligne** de sortie = chemin du MP4 (Instagram : une ligne par fichier, un carrousel en donne plusieurs → prendre la vidéo). « Déjà téléchargé » = prendre ce chemin.
3. Échec : appliquer les cas limites de `/youtube-download` ou `/instagram-download` (réseau qui filtre Instagram, cookies, vidéo privée, `pip install -U yt-dlp` puis une seule relance). Si ça bloque encore : le dire en une ligne, demander le fichier.
4. Enchaîner **directement** l'étape 1 (analyse) sur ce MP4, puis la suite normale : étape 2 (script → arrêt 1) si Zaki veut recréer la vidéo ; s'il demande une fiche vidéo + offre, l'analyse nourrit la fiche du « Mode stratège » (haut du fichier). Un seul arrêt, comme d'habitude.
5. Dans la réponse : une ligne avec le titre et le chemin du MP4 téléchargé, avant l'analyse.

## 1. Analyser la référence (si fournie), sans rien demander
```bash
cp "<reel>.mp4" <scratchpad>/src.mp4          # chemins avec « ｜ » : copier d'abord, sinon ffmpeg échoue
ffmpeg -i src.mp4 -ac 1 -ar 16000 audio.wav
ffmpeg -i src.mp4 -vf "fps=1,scale=270:-1,tile=7x2" sheet_%02d.jpg   # pas de drawtext (plante sous Windows)
```
- Transcrire avec faster-whisper en passant un **tableau numpy** (lire le WAV avec `wave`), pas le chemin : la version d'`av` installée plante (`metadata_errors`).
- Lire toutes les planches. Noter : les étapes et leurs pastilles, ce que montre chaque scène, l'intro, la fin, le CTA.
- **Lister les nouveautés de la référence** par rapport à nos vidéos déjà faites (mise en page, curseur, frise, transitions, durée de la tête à l'écran…) et les reprendre. Zaki donne une nouvelle référence **pour faire évoluer le format**, pas pour refaire le gabarit précédent (retour du 2026-11-14 : « tu as refait la même chose que ma vidéo précédente »). Extraire 4 ou 5 images clés en grand (`-ss <t> -frames:v 1 -vf scale=360:-1` puis `hstack`) pour voir le détail.

## 2. Script → arrêt 1
- Recréer **la même structure**, scène par scène, en français. Style oral de Zaki (peu de virgules, phrases liées). Même durée que l'original, à ±5 s.
- Écrire les noms d'outils difficiles **lettre par lettre** pour ElevenLabs (« Y T D L P » pour yt-dlp). À l'écran, on garde le vrai nom.
- **Sigles anglais écrits comme ils se prononcent** : ElevenLabs les lit à la française. **SEO s'écrit « SIO »** dans le texte voix (sinon « S-E-O » à la française). Même logique pour tout terme anglais mal lu. Uniquement dans le texte voix : à l'écran et dans les sous-titres, on garde « SEO ».
- CTA : « Commente <MOT> et je te l'envoie en DM si tu es abonné. » (règle du 2026-12-05 : rien n'est envoyé aux non-abonnés, pas de « abonne-toi » en plus).
- **Le script se livre toujours dans un Claude Doc** (règle du 2026-11-25), jamais seulement dans le fil. Charger le skill `anthropic-skills:docs`, créer le doc « Script short-bleu : <sujet> » (sections : Script voix, puis Mot-clé et ressource), l'ouvrir, le remplir. Dans le fil : une ligne avec le lien. **Arrêt 1 : Zaki valide le script dans le doc.** Une correction du script se fait dans le même doc, pas dans un nouveau. Modèle : « Script short-bleu : 10 outils SEO pour Claude » (https://claude.ai/artifact/YaKaRUVjAnvZ8EYReCcNoY).

## 3. Voix → arrêt 2
Dès que Zaki valide le script (« ok », « valide », « go ») : je génère la voix **directement via l'API ElevenLabs**, sans question.
1. Relire le texte voix final dans le Claude Doc (avec ses corrections), l'écrire dans `.tmp/short-bleu/<slug>/script.txt` (texte seul, sans titres ; « SIO », sigles phonétiques).
2. Générer :
```bash
python tools/herk_motion/tts_elevenlabs.py .tmp/short-bleu/<slug>/script.txt .tmp/short-bleu/<slug> --model eleven_v4 --voice ozVFcYMzEYF561D1IKA0 --speed 1.0 --stability 0.5 --similarity 0.75 --style 0
```
   **Voix par défaut : Ilan** (`ozVFcYMzEYF561D1IKA0`), jamais Antoine ni Noé (règle du 2026-12-18).
   → `.tmp/short-bleu/<slug>/assets/vo.mp3`. Le copier en `~/Downloads/voix_<slug>.mp3`.
3. **Arrêt 2 : Zaki écoute le MP3.** Dans le fil : le chemin, la durée, une ligne. Rien d'autre tant qu'il n'a pas répondu.
   - Un mot mal prononcé → corriger son écriture phonétique dans le doc, regénérer, re-livrer.
   - OK → enchaîner tout le reste (resserrage, projet, montage) sans autre question.
4. Resserrer :
```bash
python tools/short_bleu/tighten_voice.py "<mp3 ElevenLabs>" "~/Downloads/voix_<slug>_rapide.mp3"
```
Pauses ramenées à 0,18 s et ×1,08 : c'est la version choisie par Zaki (« la rapide »). Ensuite, re-transcrire pour vérifier qu'aucun mot n'est coupé.

## 4. Projet
```bash
cd ~/herk-edit-kit
node scripts/new-video.mjs <slug> && cd video-projects/<slug> && rm -f DESIGN.md
cp ../../../skills-video/tools/short_bleu/template.html index.html
cp ../../../skills-video/tools/short_bleu/sfx_template.py sfx_build.py
mkdir -p assets/fonts && cp ../../../skills-video/tools/metics_motion/fonts/*.woff2 assets/fonts/
cp ../../../skills-video/tools/short_bleu/assets/* assets/
cp "<voix rapide>.mp3" assets/vo.mp3
python ../../../skills-video/tools/herk_motion/transcribe_words.py assets/vo.mp3 .
```
- `meta.json` : `"id": "<slug>"`, **1080 × 1920**, 30 fps. Remplacer `monteur-ia` par le slug dans `data-composition-id` et `window.__timelines[...]`.
- Logos manquants : `python tools/avatar_motion/logos.py get <nom>` (Simple Icons). OpenAI n'y est plus : utiliser `chatgpt.png` (Whisper). Remotion, HyperFrames et yt-dlp sont dessinés en SVG/texte dans le gabarit.

## 5. Avatar qui parle
- Style : **la tête noir et blanc au trait de Zaki** (`assets/head.png`), comme la mascotte de la référence. **Jamais le sticker coloré** de avatar-motion.
- `assets/talk.webp` existe déjà (validé). Nouvelle vidéo d'avatar fournie par Zaki :
  `python tools/short_bleu/make_talk_sprite.py <avatar.mp4> assets/talk.webp`, puis lire `talk_apercu.png`.
  Prendre la vidéo où la **tête est entière** (oreilles comprises) : un cadrage serré coupe les oreilles.
- Dans le HTML : `<div id="x" class="talk" style="width:Wpx;height:W*500/380px">`, puis `talk('#x',t0,t1)` en bas du script.
- **Poses / expressions différentes** (planche de poses, réactions, « 6 poses »…) : ne **jamais** les fabriquer avec des images du sprite `talk.webp` (c'est toujours la même tête qui parle, retour de Zaki 2026-11-14). Bibliothèque `tools/short_bleu/assets/poses/` (PNG détourés) : **neutre, curieux, explique (index levé), surpris, daccord (clin d'œil + pouce), content (rire)**. Dans les cartes : `<img class="pimg" src="assets/poses/<nom>.png">` avec `.pz .pimg{height:148px;width:auto}`.
  S'il en manque, **le dire à Zaki avant de monter la scène** (une question : « Je les génère dans ton Flow ? »). Sur son OK, je les génère moi-même dans **son Google Flow (0 crédit)** via Claude in Chrome, comme `/avatar-motion` étape 4 :
  1. Référence : `head.png` collée sur fond blanc 1024×1024 → `.tmp/head_reference.png` (PIL). Nouveau projet Flow, `+` en haut → Importer (patch `HTMLInputElement.prototype.click` pour capturer l'input, puis `file_upload`).
  2. Réglages : **Image**, Nano Banana 2.1, ratio **3:4**, **x2**, vérifier « 0 crédits ».
  3. Par pose : `+` du champ → recherche `head_reference` → la sélectionner → « Ajouter au prompt » → prompt → envoi. Les générations s'empilent, tout enchaîner dans un `browser_batch`.
     Prompt : `Same man as the reference image: identical face, glasses, hairstyle and beard, same black and white ink line-art illustration style. Head only, front view, centered, plain pure white background, no color, no text, no frame. Expression: <EXPRESSION en majuscules + détails du visage / de la main>.`
  4. Grille = plus récent en premier, 2 variantes par pose : choisir la plus proche du visage de référence. **Demander l'OK pour télécharger** (nombre, flow.google.com, ~0,35 Mo/image), puis en JS `fetch(img.src)` → blob → `<a download="pose_<nom>.png">`.
  5. Détourer : blanc (min RGB > 225) **connecté au bord** → transparent (`scipy.ndimage.label`), flou 1 px sur l'alpha, `crop(getbbox())`. Garder le blanc intérieur du visage. Ranger dans `tools/short_bleu/assets/poses/<nom>.png` + copier dans `assets/poses/` du projet.
  6. Remettre l'onglet sur le studio (`http://localhost:3020`) : naviguer vers Flow dans le même onglet le remplace.
- La tête parle : dans l'intro en gros plan, **dans le repère de la timeline pendant toute la vidéo**, et dans les cartes où elle apparaît (caméra REC, téléphone, carte goût, CTA, profil). Les têtes des polaroïds restent fixes.

## 6. Construire (dans `index.html`)
Les temps viennent de `transcript.json` : chaque animation tombe **sur le mot dit**.
- **Sous-titres** : remplacer le bloc `CAPS`. Une ligne = un groupe affiché (3 à 6 mots, coupé à la ponctuation). `temps|mot`, `*mot` = mot clé (serif italique encadré bleu), `!mot` = gras noir, `_` = espace dans un même mot. Corriger les mots mal entendus par Whisper avec le script (« ordis » → ordi, « EA » → IA…).
- **Chapitres** : tableau `CH` (début de chaque étape) + les `.lab` (pastilles « 01 … ») + les fenêtres `data-start`/`data-duration` des scènes, sur les pistes 1 et 2 en alternance (les scènes se chevauchent de 0,4 s pendant le défilement).
- **Scènes** : garder la grammaire. Cartes blanches `.card`, dossiers `.folder`, tuiles `.tile`, pastilles `.pill`, une idée par étape, tout entre par `P()` (pop), `R()` (monte), `C()` (carte 3D floue), `scene()` (défilement vertical entre étapes).
- **Intro** (à garder, elle accroche) : tête qui parle + compteur en direct → carte de paiement d'une formation → badge « Méthode verrouillée » → badge 60 s → **la carte se casse en deux** et **la tête glisse jusqu'à la timeline** pour devenir son repère → titre « X → Y ».
- **Fin** : récap coché des étapes → cartes Outils / Ton goût → fond bleu dégradé, mot du CTA tapé touche par touche + DM reçu → profil, clic « S'abonner » → « Abonné », prochain épisode qui se débloque.
- Grille (mesurée sur la référence) : cases de **72 px, trait 2 px #DADADD sur fond blanc pur**.

## 6 bis. Variante mascotte-curseur (projet `mascotte`)
À prendre quand la référence montre une frise d'étapes horizontale et/ou un curseur, ou quand Zaki veut « développer » le format. Copier les blocs depuis `video-projects/mascotte/index.html`.
- **Pas de timeline verticale** à gauche : `.row{left:0}`, cartes centrées et **zoomées** (`.row>.card{zoom:1.12}`), toutes en haut à `top:520px` (sous-titres 200-400).
- **Frise horizontale** `#stp` (clip propre, piste 5) à `top:1400px`, de 6,3 s à la fin de l'étape 6 : 6 ronds `.sd` + libellés `.sl`, trait gris + trait bleu `#stpF` (`scaleX:i/5`). À chaque `CH[i]` : le rond passe bleu plein et grossit (1,22), le précédent revient à 1, le libellé courant passe bleu. Dans l'intro, sur « l'étape six », seul le rond 6 s'allume puis s'éteint à 10,6 s.
- **Intro** : la **tête reste grande jusqu'à l'annonce de l'étape 6** (retour de Zaki : la tête capte l'attention). Gros plan + compteur → elle descend sous la carte « Ton prochain reel » (scale 0,72), la carte se casse sur « Juste une mascotte » → la tête remonte, grande (0,98), dans une carte bleu doux « Ta mascotte. » puis « Une idée. Une mascotte. » + pilule « ÉTAPE 06 → elle prend vie » → à 10,6 s elle rapetisse vers la position du curseur et le curseur prend le relais. La grosse tête est dans **son propre clip** (`#bh`, hors de `s0`), sinon la sortie de `s0` l'emporte.
- **Mascotte-curseur** `#cur` (clip piste 7, de 10,6 s à la fin) : rond blanc 120 px bord noir avec le sprite qui parle (`talk('#curT',…)` jusqu'au bout), flèche bleue (#2F66F0, contour blanc) en haut à gauche. **La pointe de la flèche = (0,0) de `#cur`** = le point cliqué. Anneau `#rip` pour l'onde du clic. Au repos : sous la frise à droite (`IDLE={x:830,y:1545}`).
  - Positions **mesurées au chargement, avant toute ligne `tl.`** (sinon `scene()` a déjà décalé les cartes de 420 px) : `PT(sel,dx,dy)` = centre du `getBoundingClientRect()` + décalage. Fonctionne aussi sur les éléments `.h` cachés.
  - `go(p,t,d)` = `tl.to('#cur',{x,y})` en `power2.inOut` ; `clk(t)` = `#curIn` scale 0,84 aller-retour + `#rip` qui s'agrandit (`immediateRender:false`).
  - Elle **agit à chaque étape**, calée sur le mot : glisse le fichier (un `.file` dans `#curIn` qui la suit, il disparaît au clic de dépôt), clique les champs avant que le texte se tape, clique les onglets d'outils, clique « Autoriser », choisit une carte (bord bleu + halo qui restent), lance la voix, clique ▶. Elle disparaît sur la scène « c'est elle que tu regardes » (la tête y est en grand), puis revient au CTA valider le commentaire et cliquer **« S'abonner »**.
  - Après sa sortie : `tl.set('#cur',{autoAlpha:0},<début scène suivante>)`, sinon `check` sort `gsap_exit_missing_hard_kill`.
- **Claude demande avant d'agir** (retour du 2026-11-14) : quand une étape fait générer des images, la carte montre une ligne Claude « Je génère tes 6 poses sur Flow ? » + bouton bleu « Autoriser » → la mascotte clique → « ✓ Autorisé » vert → les poses arrivent.

## 6 ter. Variante « planche + caméra » (réf. rakan.builds « 4 styles de montage », 2026-11-15)
À prendre quand la référence montre une seule grande planche survolée par une caméra, ou de **vrais rushs** face caméra mis en scène. Blocs : section 9 de `playbook/03-animations.md`.
- **Projet** : `new_blocs_project.py <slug> <voix> --caps-bas --lime "mot1,mot2" --accent violet` (sous-titres en bas, noirs, mot clé surligné vert fluo ; accent #4B2FE6).
- **Rush** (une question à Zaki s'il n'en a pas fourni : son rush face caméra ou un extrait d'une de ses vidéos YouTube) → sprites :
  `python tools/short_bleu/make_clip_sprite.py <rush.mp4> assets/rush45.webp --start S --dur 5 --w 540 --h 675`
  Pour Frame break, 2 sprites aux **mêmes** --start/--dur/--w/--h, le 2e avec `--cutout` (détourage local gratuit, ~40 s pour 30 images). Coller la ligne d'options affichée dans `clip:{…}`. Un rush d'un autre créateur : crédit dans `chapPill({credit:'Source : …'})`.
- **Storyboard** (modèle : `herk-edit-kit/video-projects/4-styles/index.html`) :
  1. `const W=MB.world(ST,{w:4*1080+3*160,h:2*1920+160})` ; pages `MB.frame(W,{x,y})` en serpent (P0 intro, P1 dessous, P2 droite, P3 dessus…), une page `dark:true` pour le plan choc.
  2. Créer TOUT le contenu des pages d'abord (le rig mesure les éléments) : grands visuels (éditeur `w:1000`, téléphone `w:540`, frame break `900×846`, graphique `1000×900`), `chapPill` en haut de chaque page, curseur dans la page (il grossit avec les zooms).
  3. `const cam=MB.rig(W,{head:'#me',side:'left',start:{to:P[0]}})` puis, calé sur les mots : passage `cam.go(t,{to:P[i],side,rot:±5,dip:.16,dur:1.15})` un peu AVANT le nom du style ; dans la page, zooms `cam.go(t,{to:élément,pad,dy})` sur ce qui est dit, dézoom, poussée lente ; recul `cam.fit` sur « reviens en arrière » (tête masquée pendant le récap).
  4. Côté de la tête : gauche ↔ droite en alternance à chaque passage.
- **Ouverture** : `viewfinder` + titre 2 lignes en grand (`style.zoom` 1,7) + pilule « tous faits par Claude », puis la liste sur la page suivante.
- Sous-titres en bas (`#caps.bottom{top:1250px}`), tête en bas à gauche (`#me` left:40 top:1420, bord noir fin). Sur la page sombre : `tl.set('#caps',{className:'bottom dk'})`.
- Noms de style : à l'écran en anglais (UI World, Phone mock-up, Frame break, Chart grow), comme la référence.

## 7. Vérifier
```bash
npx hyperframes check     # 0 erreur de lint. Les 3 « content_overlap » (carte qui vole, calques 3D) et les avertissements de contraste sur les textes gris sont voulus
npx hyperframes snapshot --at <un temps par scène> --no-end --describe false --timeout 30000
```
Lire `snapshots/contact-sheet*.jpg` : repère centré sur la ligne, rien qui déborde, rien de visible trop tôt. Variante curseur : prendre un snapshot **sur chaque temps de clic** et vérifier que la pointe tombe sur le bouton.
- `ffmpeg -pattern_type glob` ne marche pas sous Windows : utiliser les `contact-sheet*.jpg` du snapshot, ou `hstack` sur des fichiers nommés.

## 8. Effets sonores
**Sons = synthèse + ElevenLabs superposés** (retour du 2026-11-16, vidéo free-claude) :
- Bibliothèque `tools/short_bleu/sfx_lib/` : whoosh, click, pop, tick, ding, key, typing, err, unplug, plug, crack, slot, drop, stamp, chime. Générée **une seule fois** par `python tools/short_bleu/sfx_eleven.py` (crédits ElevenLabs). Jamais regénérer un son qui existe ; un son manquant → l'ajouter dans `SOUNDS` puis `sfx_eleven.py --only <nom>`.
- `sfx_build.py` (copié de `sfx_template.py`) charge la bibliothèque tout seul : un son qui existe des deux côtés (whoosh, click, pop, tick, ding, key, crack, err, chime) = **les deux superposés** ; ElevenLabs seul ne suffit pas (Zaki : « ajoute les nouveaux aux anciens, ça fait quelque chose de bien »).
- Les sons ElevenLabs en plus se posent **avec** l'ancien son du même moment : typing + train de `key` sur le terminal, slot + ticks sur un compteur à rouleaux, drop + ticks sur des tuiles qui tombent, unplug / plug sur un débranchement / branchement, stamp avec `err` sur une erreur ou avec `crack` sur un tampon, chime en fin.
- **Sobre par défaut** (retours du 2026-11-21 et du 2026-11-25 : « casse-tête, son élevé, trop d'effets, mets le nécessaire ») : ~1 son par moment clé, 15 à 25 pour 60 s (whoosh à chaque chapitre, ding / err / clic sur les vrais moments forts, carillon de fin). Jamais de trains de ticks ou de touches. Gain `out*0.25`, `data-volume` 0.35. En rajouter seulement si Zaki dit qu'une scène est muette. Modèle : `video-projects/10-outils-seo/sfx_build.py` (16 sons).
- Ne pas extraire les sons d'un reel de référence (séparation voix / sons = mauvaise qualité) : on génère.
`python sfx_build.py` → `assets/sfx.wav`, déjà monté dans le gabarit (`<audio id="sfx" … data-volume="0.35">`). Recaler la liste `E` sur les nouveaux temps.
- Retour de Zaki : **peu de pops**, une dizaine au plus, sur les moments forts. Pas de pop sur chaque pastille ou chaque carte.
- Variante mascotte-curseur : **un clic doux par clic de la mascotte** (liste des temps de `clk()`), et retirer les pops ou clics déjà posés au même moment.
- Le reste : whoosh à chaque changement d'étape, clic de souris sur les boutons cliqués, frappes clavier sur le texte tapé, ding sur les validations, cassure de la carte, carillon de fin.
- Volume : `out*0.25` dans le script et `data-volume 0.35`. Ne pas monter.

## 9. Arrêt 2 : aperçu dans le Chrome de Zaki
```bash
python ../../../skills-video/tools/herk_motion/review_studio.py . --live --port 3020    # en arrière-plan
```
Ouvrir `http://localhost:3020` dans **son Chrome** (Claude in Chrome). Il commente dans le studio et colle le prompt : lire `review/rN/*.png`, corriger, refaire les snapshots, recharger. **Jamais de MP4 avant son « rends le MP4 ».**

## 10. Rendu (après OK)
**Tous les MP4 rendus de ce skill vont dans `~/Downloads\Vidéo\short-bleu`** (règle du 2026-11-25). `finalize.py` les y copie tout seul. Jamais à la racine de Téléchargements. Dans la réponse, donner ce chemin.
```bash
npx hyperframes render --quality high --output renders/<slug>.mp4                      # arrière-plan, ~3 min pour 80 s
python ../../../skills-video/tools/short_bleu/finalize.py renders/<slug>.mp4 <Nom>-reel.mp4   # -14 LUFS + copie dans Téléchargements\Vidéo\short-bleu
python ../../../skills-video/tools/herk_motion/verify_render.py . renders/<slug>-final.mp4
```
Planche de contrôle (`fps=1/5.5,tile=5x3`), puis SendUserFile, puis **le pack de publication et la livraison Drive (étape 12), toujours, sans qu'on le demande**.

## 11. Miniature (couverture du reel)
Style de référence : grille de couvertures titre noir + étiquette bleue (image non incluse dans le dépôt). **Je génère l'image avec Higgsfield** (`generate_image`, 9:16) avec exactement le prompt ci-dessous, `assets/head.png` du projet en image de référence (règle du 2026-12-03, voir `references/livraison-video.md`).
**Règles du style**
- Fond gris chaud uni, texture papier légère (#D9D6D0), pas de dégradé.
- Titre sur 2 lignes en haut, centré, énorme : ligne 1 en **noir très gras**, ligne 2 en **blanc dans une étiquette bleue arrondie** (#2F7BF6). 1 à 3 mots par ligne, l'idée choc du reel.
- Au centre : **une seule carte d'interface** blanche, propre, légèrement inclinée, qui montre le sujet (prix barré, dossier, capture d'outil, chiffre).
- En bas à gauche : la tête de Zaki en **sticker détouré à bord blanc épais**, expression surprise, bouche ouverte, qui déborde sur la carte. Pour ce format, la tête **noir et blanc au trait**.
- En bas à droite : petite tuile d'app arrondie avec le logo du sujet (Claude orange, Apple, GitHub…).
- Rien d'autre : pas d'emoji, pas de texte en plus, pas de filigrane. Format 9:16, contenu clé dans la zone 3:4 centrale (recadrage de la grille Instagram).

**Prompt type** (remplacer les `<…>`) :
```
Instagram reel cover, vertical 9:16, all key content inside the central 3:4 safe area.
Background: flat warm light-gray paper texture (#D9D6D0), subtle soft vignette, no gradient, no pattern.
Top: two-line title, centered, very large.
Line 1: "<ligne 1>" in heavy black sans-serif (Inter Black style), tight letter spacing.
Line 2: "<ligne 2>" in white bold sans-serif inside a bright blue rounded rectangle label (#2F7BF6), slightly glossy, small drop shadow.
Center: one clean white UI card floating with a soft shadow, slightly tilted 4 degrees: <ce que montre la carte, textes exacts entre guillemets>. Crisp, minimal, Apple-like interface, readable text.
Bottom left, overlapping the card: a die-cut sticker of the character from the reference image, black-and-white ink line-art head with glasses and beard, thick white sticker border, surprised expression with mouth open, head slightly tilted, bigger than the card corner.
Bottom right: a small rounded <couleur> square app tile with a white <logo> logo, soft shadow.
Style: clean, high contrast, flat lighting, sharp edges, YouTube/Instagram tech creator thumbnail, no extra text, no watermark, no emoji.
```
Exemple validé (Monteur IA) : ligne 1 « Monteur IA », ligne 2 « sans formation », carte = paiement « Formation montage IA » 497 € barré en rouge + pilule verte « Gratuit » + dossier Monteur IA (Rushs, Références, Exports), tuile Claude orange. Proposer 2 ou 3 variantes de la ligne 2 (« gratuit », « en 60 s »…).
Livrer la miniature **avec le MP4**, à l'étape 10.

## 12. Pack de publication (à chaque fin de MP4, d'office)
Dans le même message que le MP4, dans cet ordre :
1. **Prompt miniature** (étape 11) + 2 variantes de la ligne 2.
2. **Titre YouTube** : 2 propositions, courtes, l'idée choc du reel.
3. **Description Instagram** : accroche en 1 ligne, ce que montre la vidéo (liste à emojis numérotés si étapes/styles), « 💬 Commente <MOT> et je t'envoie <ressource> en DM. » + « 🔔 Abonne-toi… », crédit des rushs tiers (source + licence) si besoin, 8 à 10 hashtags.
4. **Description YouTube** : même fond, sans « commente » (YouTube n'envoie pas de DM) → **lien direct** vers la ressource gratuite (lien court) + lien du skill payant `https://skill-short-bleu.netlify.app` + Instagram `https://www.instagram.com/babi_maisondelatech/` + crédit, 3 à 4 hashtags dont #shorts.
5. **Livraison d'office, sans question** (règle du 2026-12-03) : suivre `references/livraison-video.md`. Ressource gratuite créée à chaque vidéo, miniature générée avec Higgsfield, fiche publication (YouTube, Instagram, TikTok, Facebook, LinkedIn), tout envoyé dans le Drive (`tools/livraison_drive.py`).

Détail de la ressource et de LinkDM :
- **Ressource gratuite** : Google Doc via le connecteur Drive (`create_file`, contenu HTML), même structure que le kit `Kit gratuit : ton monteur vidéo IA` : liens Insta + YouTube, intro 2 lignes, ✅ Avant de commencer, étapes numérotées, le prompt dans un cadre (tableau 1 cellule), conseils, puis « 🚀 Tu veux aller plus vite ? » + lien du skill payant **inchangé**, et « 🔔 Abonne-toi ». Partage « tout le monde avec le lien, lecteur » (`share_file` permissionId `anyoneWithLink`). Exemple : `Kit gratuit : les 4 styles de montage avec Claude` (2026-11-16).
- **Lien court** : tinyurl.com/app dans son Chrome, alias `kit-<slug>`, cookies « Allow Only Necessary ».
- **LinkDM** (app.linkdm.com, dans son Chrome) : le reel doit être déjà publié (sinon « Check for new posts » ; s'il n'y est pas, le dire et s'arrêter là). Sur le post → **Setup LinkDM** :
  - DM Setup → DM Type **Message Template** → message : « Le voilà 🎬 <ressource> : <lien court>\n\nEt si tu veux que Claude fasse tout pour toi, le skill complet est ici : https://skill-short-bleu.netlify.app »
  - Trigger Setup → retirer les mots par défaut (Link, LinkDM, Shop, Buy, Learn, More), ajouter **<MOT>**, garder « Send once per user/per post ».
  - Save → vérifier dans Posts & Reels que le post est **Active**.
  - Plan gratuit : réponse publique au commentaire et envoi aux anciens commentaires = Pro, ne pas toucher.
- Annoncer à la fin : lien du Doc, lien court, statut LinkDM, et la description YouTube mise à jour avec le lien court.

## Pièges rencontrés (2026-11-12)
- **`fromTo` rend son état de départ dès la création du timeline.** Un deuxième `fromTo` sur le même élément (repère qui redescend à chaque étape, cercle de clic, anneau) l'affiche ou le décale trop tôt. Mettre `immediateRender:false` sur tout `fromTo` qui n'est pas la première entrée de l'élément. C'est ce qui décentrait le repère de la timeline.
- **Pas de `transform` en CSS sur un élément animé en scale par GSAP** (`gsap_css_transform_conflict`) : partir de `fromTo({scaleX:0},{scaleX:1})`.
- **Carte qui se casse** : cloner la carte en 2 copies avec `clip-path` en dents de scie. Sur les clones, remettre `transform` et `filter` à vide (sinon ils reprennent la position de départ de `cardIn`), retirer les ids, et rendre visibles les badges cachés (`.h`).
- **Avatar** : pas de `<video>` pour la tête (au rendu, les vidéos passent au-dessus du DOM et le fond blanc cache la grille). Le sprite + `background-position` piloté par `onUpdate` est fidèle au rendu et à l'aperçu.
- Les compteurs (en direct, %, REC, texte tapé) passent par un objet tweené + `onUpdate` : ça reste juste quand on recule dans l'aperçu.
- **Tête dans un rond (repère de la timeline, REC, profil)** : conteneur `display:flex;align-items:center;justify-content:center`, sprite à **environ 70 % de la hauteur du rond**, sans `margin-top`. Plus grand, le menton est coupé et la tête paraît décalée (retour de Zaki, 2026-11-12). Contrôler en recadrant la zone sur un snapshot zoomé.
- Le @ Instagram de fin est dans `#s15hd` et `#s14dm` (provisoire « @m.tech » tant que Zaki n'a pas donné le sien).

## Historique
Lignes avant le 2026-12-05 reconstituées à partir des dates écrites dans ce fichier.
- 2026-11-12 · création · format « tuto timeline » d'après le reel Monteur IA : grille blanche, timeline bleue, tête N&B qui parle, cartes UI par étape, SFX doux · gabarit `template.html` validé
- 2026-11-12 · ajout · pièges (tête à 70 % du rond, pas de `<video>` pour la tête) · retour de Zaki sur le menton coupé
- 2026-11-14 · ajout · mode stratège « vidéo virale + offre » (22 reels @mrcreates.ai analysés, playbook 01 à 04) + bibliothèque de 55 blocs
- 2026-11-14 · ajout · variante « mascotte-curseur » (frise horizontale, tête en souris) + prompt de miniature
- 2026-11-14 · ajout · lister les nouveautés de chaque référence · Zaki : « tu as refait la même chose que ma vidéo précédente »
- 2026-11-15 · ajout · public large qualifié IA, jamais BTP en organique
- 2026-11-15 · ajout · créativité du montage (plan phrase par phrase) + variante « planche + caméra »
- 2026-11-16 · modification · voix en `eleven_v4` (multilingual_v2 jugée « horrible ») + resserrage `--gap 0.18 --tempo 1.03` (1.12 trop rapide)
- 2026-11-16 · ajout · sons synthèse + ElevenLabs superposés · Zaki : « ajoute les nouveaux aux anciens »
- 2026-11-25 · modification · sons sobres (15 à 25 pour 60 s) · retours « casse-tête, trop d'effets »
- 2026-11-25 · ajout · script livré dans un Claude Doc + MP4 rendus dans `Downloads\Vidéo\short-bleu`
- 2026-12-03 · ajout · livraison d'office (Drive + fiches + ressource), sans question
- 2026-12-05 · modification · CTA « commente MOT, je te l'envoie en DM si tu es abonné », plus de « abonne-toi » en plus
- 2026-12-05 · modification · voix générée par moi via l'API ElevenLabs après validation du script dans le Claude Doc, puis arrêt 2 = Zaki écoute le MP3 · avant, Zaki générait la voix lui-même
- 2026-12-05 · ajout · sigles anglais écrits comme ils se prononcent dans le texte voix (SEO → « SIO »), vrai nom à l'écran · ElevenLabs lisait SEO à la française
- 2026-12-05 · ajout · section Historique · règle générale de Zaki pour tracer la construction de chaque skill
- 2026-12-07 · modification · voix par défaut = Antoine (plus Noé) · demande de Zaki sur le reel anatomie #13
- 2026-12-07 · ajout · tout reste dans la zone 4:5 du fil Insta (y 285-1635) et deux exemples maximum · Zaki : « le bas ne se voit pas », « beaucoup d'exemples et ça passe vite »
- 2026-12-18 · modification · voix ElevenLabs = Ilan (`ozVFcYMzEYF561D1IKA0`), remplace Antoine définitivement · demande de Zaki sur le short top 4 des skills
