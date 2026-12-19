---
name: herk-motion
description: Fabrique un short 9:16 motion design au style Herk Edit Kit (Nate Herk) à partir d'un MP3 de Zaki - fond noir, grille en perspective, titres chrome, typo cinétique calée mot à mot sur la voix, une scène par idée, transitions whip floues - avec le sticker de Zaki (poses de avatar-motion) en bas, les vraies icônes des produits cités (skill media-use) et des effets sonores posés automatiquement. 100% code (HyperFrames), gratuit. Use when Zaki dit "herk-motion", "style Herk", "comme la vidéo Adobe gratuit", "vidéo avec le kit de Nate", ou dépose un MP3 en demandant ce style.
---

# herk-motion — MP3 → short noir/chrome + sticker + icônes produits

Validé par Zaki le 2026-10-15 sur la vidéo Adobe gratuit : « franchement sans faute il est top ».
**Référence** : `~/herk-edit-kit\video-projects\adobe-gratuit\` (rendu `renders/adobe-gratuit.mp4`, storyboard `STORYBOARD.md`).

## Ce qui est en place

- **Le kit** : `~/herk-edit-kit` (cloné de github.com/nateherkai/herk-edit-kit, `npm ci` fait). Il reste **hors de l'OS** : ses skills `hyperframes`/`gsap` sont plus vieux que les globaux. Style de référence : `MOTION_PHILOSOPHY.md` du kit (à relire avant chaque storyboard).
- **Gabarit** : `tools/herk_motion/build_template.py` = le build.py de la vidéo Adobe. Une seule source génère `index.html` + `compositions/*.html` (une sous-composition par scène, ambiance grille/vignette/grain/whip). Helpers JS : `carrier`, `pop`, `fade`, `slam`, `strike`, `typeOn`, `at(t)` (temps master → local).
- **Effets Editor V1** (repris du skill gratuit NextPhase Editor V1, 2026-10-22, test validé sur `video-projects/test-ev1/`) : filtres d'image, vraies vidéos et photos libres de droits, rafale d'images, mosaïque, pop collage, flash négatif, mur 3D. **OPTION, jamais par défaut** : poser la question à Zaki à chaque vidéo (étape 1). Mode d'emploi en section 3bis.
- **Transcription** : `tools/herk_motion/transcribe_words.py` (faster-whisper local, gratuit). Le Whisper du kit (`npx hyperframes transcribe`) n'est pas installé chez Zaki.
  **Calage après pause** intégré (snap-onsets d'Editor V1) : le 1er mot après un vrai silence est recalé sur le son (Whisper le met 60 à 220 ms trop tôt). La sortie liste les mots bougés. `--sans-calage` pour couper.
  **Contrôle « phrase oubliée »** intégré (repris de Persa Shorts, 2026-10-22) : chaque trou de plus de 0,7 s sans mot où le son est fort est retranscrit seul et réinséré. La fin de sortie dit `Contrôle phrase oubliée : OK` ou `ALERTE : x-y s …`. **Une ALERTE bloque le storyboard** : écouter le passage, corriger transcript.json, relancer avec `--check`.
- **Captures de sites** : `tools/herk_motion/shoot_page.py <url> <projet>/assets/pages/<nom>.png [--format 16:9] [--hl "phrase"]` (Playwright local, gratuit, repris de Persa Shorts). Page en gros et lisible, sans cookies ni barres collantes, 1080x1920 ou 1920x1080, + `<nom>.json` = position des phrases `--hl` en % pour un surlignage animé pile dessus. Refuse les murs anti-bot (Reddit, X, OpenAI) : faire alors la capture dans le Chrome de Zaki.
- **Studio de review** : `tools/herk_motion/review_studio.py` + `review_studio.html` (local, gratuit). Aperçu brouillon + dessin + commentaires horodatés + prompt à copier. Étape 5, obligatoire avant le rendu final.
- **Sticker** : poses de `tools/avatar_motion/library/poses/` (21 poses). On les **copie** dans le projet, la bibliothèque n'est pas modifiée. On ne prend **pas** le thème néon d'avatar-motion.
- **Icônes produits** : skill `media-use` (`~/.claude/skills/media-use`).

## Déroulé

### 1. Préparer (sans demander)
```bash
cd ~/herk-edit-kit
node scripts/new-video.mjs <slug>
cp "<mp3>" video-projects/<slug>/assets/vo.mp3
cp ../skills-video/tools/herk_motion/build_template.py video-projects/<slug>/build.py
python ../skills-video/tools/herk_motion/transcribe_words.py video-projects/<slug>/assets/vo.mp3 video-projects/<slug>
```
- `meta.json` : `"id": "<slug>", "width": 1080, "height": 1920, "fps": 30`.
- **Format : demander short 9:16 ou YouTube long 16:9** si Zaki ne l'a pas dit (2026-10-19 : il voulait du 16:9 et l'a dit après la planche). En 16:9 (réf. `video-projects/claude-motion/`) : `W, H = 1920, 1080` + meta.json, `html,body` 1920×1080, ambient (`data-width/height`, viewBox et taille de `.amb-cross`, crosshairs x/y inversés), `.col.with-av{right:760px;padding:0 40px 0 120px}`, `.av{width:760px;right:40px;top:0;left:auto}` = sticker dans une colonne à droite, contenu à gauche. `pose_h` 820 par défaut, 980 max (respiration). Gros mots ≤ 90 px à côté du sticker.
- **Toujours demander, à chaque vidéo** (Zaki, 2026-10-22) : « Je mets le style Editor V1 (vraies images + effets) dans cette vidéo ? » en proposant pour quelles scènes, avec quelles images et quels effets (mot géant, décor derrière le sticker, carte noire, glitch, terminal, boîte de commentaire…), et « avec ou sans musique ? ». Sans oui explicite : vidéo herk-motion classique, aucun effet Editor V1. Le calage des mots et la re-transcription du rendu restent toujours actifs (ce ne sont pas du style).
- Corriger les noms propres écorchés à la lecture (« Cloud » → Claude, « Commentes skill » → Commente SKILL).

- **Thème clair crème** (Zaki, 2026-10-19 : « trop de noir c'est beaucoup ») : réf. `video-projects/claude-motion-usages/`. Copier son build.py : fond `#F2F0EB`, grille et croix encre transparente, texte encre `#141414` (plus de chrome), cartes blanches à bordure 3 px et ombre dure, jaune `#F0E10B` en aplat (classe `.hi`, tampon), jamais en texte sur crème. Bloc « THÈME CRÈME » en fin de CSS + 6 remplacements dans AMBIENT. Noir/chrome reste dispo (claude-motion).

- **Short tiré d'une vidéo YouTube longue** : ce n'est pas ce skill, c'est **`/short-depuis-long`** (nouveau script + voix Ilan + clips de la vidéo, de A à Z). Jamais l'audio brut de la vidéo longue (Zaki, 2026-10-21).

### 2. Storyboard → arrêt 1 (validation)
- Écrire `BRIEF.md` + `STORYBOARD.md` (tableau scène · start · durée · voix, puis 1 paragraphe par scène). Ne pas poser les questions d'interview du kit : tout se déduit (9:16, 30 fps, voix MP3, effets sonores automatiques mais pas de musique, pas de sous-titres classiques, la typo cinétique porte le texte).
- Scènes de 1 à 5 s calées sur les débuts de phrase de transcript.json. Une idée par scène. Une respiration (« Écoute bien ça ») vers le milieu. Hold de 2,5 s sur le CTA final après la fin de la voix (`TOTAL = fin voix + 2,6`).
- **3 couleurs symboliques max** : rouge `#e10b1f` = payant / problème, jaune `#ffd84a` = gratuit / solution, teal `#33d4c8` = Claude / automatisation. Le reste en chrome `#fff → #999`.
- Mettre en face de chaque scène la **pose du sticker** (ou « sans » pour les scènes pleine page : flash, grille, fenêtre, pile 3D) et les **icônes** prévues.
- **Vraies images (Editor V1), seulement si Zaki a dit oui** : l'image doit montrer **la chose dont parle la phrase** (le pack Adobe = Adobe, ses logiciels, son prix ; jamais une fusée « parce que ça décolle »). Une métaphore seulement si elle se comprend en 1 seconde sans la voix ; dans le doute, pas d'image, la typo suffit. Pour chaque idée qui s'y prête, une vraie image ou vidéo (la chose citée, ou une métaphore visuelle) plutôt que de la typo seule. Dans les scènes à images, **le rythme : une nouvelle image toutes les 0,6 à 1,5 s**, coupée sur les mots (`seq`). Une scène reste une idée, c'est l'image qui change à l'intérieur. Les scènes typo/sticker gardent leur rythme. Noter dans le storyboard l'effet prévu (mosaïque, rafale, pop, mur, flash) et la source + licence de chaque image.
- **Site ou article cité dans la voix** = sa vraie page (`shoot_page.py`, phrase clé en `--hl`), en scène pleine page ou dans une fenêtre. La regarder avant de l'utiliser : texte lisible au téléphone, sinon la phrase reste dans la voix et la typo.
- Montrer le storyboard, attendre le OK.

### 3. Construire
Dans `build.py`, remplacer le bloc des scènes (entre `# =====` et `CSS = `) par celles du nouveau sujet. Garder CSS, AMBIENT et `main()`.
`scene(id, start_master, html, js, pose=None, pose2=None, pose_h=700)` :
- `pose="pointe_camera"` → sticker en bas, entrée par le bas + respiration légère. Le contenu remonte au-dessus de lui tout seul (`.col.with-av`).
- `pose2=("tete_explose", 19.30)` → la pose change en cours de scène, au mot dit.
- `pose_h=1100` → sticker en grand (respiration). `760` pour le CTA.
- Ne pas mettre la même pose sur deux scènes qui se suivent. Viser ~2/3 des scènes avec le sticker.
- Poses dispo : abonne_toi (pointe vers le bas = CTA commentaire), bras_croises, choque, chrono, colere, compte_un, compte_deux, content_yeux_fermes, doigt_leve, facepalm, haussement_epaules, idee, montre_telephone, ordinateur, parle_explique, pense, peur_sueur, pointe_camera, sac_argent, sceptique, tete_explose. Copier celles utilisées dans `assets/poses/`.

**Icônes produits** (chaque marque citée = sa vraie icône, jamais redessinée) :
```bash
node ~/.claude/skills/media-use/scripts/resolve.mjs --type logo --entity <nom> --intent "<Marque> logo" --project .
# raté ? chercher sur svgl puis ingérer :
curl -s "https://api.svgl.app?search=<marque>"
node ~/.claude/skills/media-use/scripts/resolve.mjs --type logo --from https://svgl.app/library/<slug>.svg --intent "<Marque> logo" --project .
```
- Copier dans `assets/logos/<nom>.svg` sous un nom lisible. Éviter les `.ico` (32 px, flous).
- Logo noir (Apple, Claude, Anthropic) : classe `inv` ou le logo couleur de `tools/avatar_motion/library/logos/` (claude.png).
- Toujours faire une planche des logos et la regarder avant de les utiliser.
- Classes : `<img class="ico i110" src="assets/logos/x.svg">` (i40 → i110). Rangées icône + nom : `.rowc` / `.app-in`.
- Produit sans logo connu (outil libre, appli inventée) : icône « façon produit » `.fapp` (carré arrondi sombre, liseré et lettres jaunes, ex. `Pc`, `Ec`). `.f120` pour la petite taille.

### 3bis. Effets Editor V1 (vraies images + effets)

**Trouver** (gratuit, sans clé) : requête en anglais, choisir en regardant la planche, jamais sur le titre.
```bash
python -I ../../../skills-video/tools/herk_motion/find_footage.py "rocket launch" .tmp            # vidéos : nasa, archive, commons, mixkit
python -I ../../../skills-video/tools/herk_motion/find_footage.py "rocket launch" .tmp --photos   # photos : nasa, commons
python -I ../../../skills-video/tools/herk_motion/find_footage.py "rocket launch" .tmp --get 3    # URL directe + licence du n°3
```
NASA = domaine public. Archive.org / Commons : lire la licence affichée (refuser `by-nc-nd` et « see item » sans vérifier). Pas de YouTube.

**Traiter** (obligatoire, jamais d'image brute) :
```bash
python -I ../../../skills-video/tools/herk_motion/treat.py photo.jpg assets/img/x.jpg --look teal [--halftone 0.25]   # teal | mono | warm | invert | natural | deep
python -I ../../../skills-video/tools/herk_motion/treat.py photo.jpg assets/img/x.jpg --look natural --recolor 70-170:330   # change une seule couleur
python -I ../../../skills-video/tools/herk_motion/treat.py photo.jpg assets/img/x-169.jpg --look natural --size 1040x645    # version carte (pop, mur)
python -I ../../../skills-video/tools/herk_motion/clip.py "<url ou fichier>" assets/img/x.mp4 --ss 40 --dur 3 --look teal  # extrait vidéo 1080x1920, 30 fps
```
Choix du filtre : teal = lieux, tech ; mono = sérieux, documents, prix ; warm = argent, histoire ; recolor = « en rouge / en vert ». Les poses du sticker ne passent jamais par treat.py.

**Placer** dans `build.py` (helpers Python dans le bloc `EFFETS EDITOR V1`, JS dans PRELUDE). Le HTML de l'effet va **avant** `<div class="col">` pour que le texte reste au-dessus. Ids uniques préfixés par la scène.

| effet | HTML (Python) | JS | quand |
|---|---|---|---|
| photo/vidéo plein cadre | `photo("s03-ph", "assets/img/x.jpg")` (vidéo : `vid_dur=` durée dans la scène) | `alive('#s03-ph', t0, t1, {punch: [[t, 1.18]]})` | une image tient la scène |
| rafale | `seq_html("s03-sq", [img1, img2, img3])` | `seq('#s03-sq', [t1, t2, t3], fin)` | 0,6 à 1,5 s par image, sur les mots |
| mosaïque 3×3 | `mosaic_html("s01-mz", img, under=None)` | `mosaic('#s01-mz', t)` | ouvrir une scène, changer de monde |
| pop collage | `pop_html("s04-pc", [(media(img), x, y, larg, rot), ...])` | `popCards('#s04-pc', [t1, t2, t3], fin)` | une énumération, une carte par mot |
| flash négatif | (rien) | `negFlash(t, '#s04-pc')` | un virage (« mais », « sauf que ») |
| mur 3D | `wall_html("s05-wl", [img169, ...])` | `wall('#s05-wl', t0, t1)` | « partout », « tout le monde » |
| mot géant derrière le sticker | `mega_html("s02-mg", "0", color="#ffd84a", size=900, y=1330)` | `mega('#s02-mg', t, fin)` | LE mot fort de la phrase (un chiffre, un nom court) ; scène avec `pose=` |
| décor qui change derrière le sticker | `world_html("s06-w", [img1, img2, img3])` | `world('#s06-w', [t1, t2, t3], fin)` | une liste de variantes (« Windows, Mac, Linux ») ; scène avec `pose=` |
| carte noire | `black_html("s05-bk", "0 €")` | `blackCard('#s05-bk', t0, t1)` | « rien », « personne », « zéro », un silence ; couvre aussi le sticker |
| glitch | `glitch_html("s04-gl", "assets/img/x.jpg")` | `glitch('#s04-gl', t)` | « bug », « fuite », « ça a planté », un virage dur |
| stroboscope | `strobe_html("s07-sb", [imgs], fit="contain", bg="#F1F0EC")` | `strobe('#s07-sb', t0)` | un mot abstrait ; images de MÊME forme (tous logos, tous visages…) |
| terminal | `term_html("s03-tm", [lignes], title="…", hl=3)` | `terminal('#s03-tm', t, "commande", [t_ligne…])` | un prix, une commande, une liste de chiffres ; VRAIES données seulement |
| code qui défile | `code_html("s07-cd", vrai_code, title="…")` | `codeScroll('#s07-cd', t0, t1, px)` | « le code », « open source » ; du vrai code, jamais inventé |
| boîte de commentaire | `comment_html("s08-cb")` | `commentBox('#s08-cb', t, "SKILL")` | le CTA « commente X » ; jamais de faux commentaires |

**3 styles de gros titres** (une seule phrase en gros par scène, jamais les 3 à la fois sauf une énumération) : `.k-key` (sans-serif blanc gras, le mot clé), `.k-title` (serif italique chrome, un nom ou une expression), `.k-shock` (capitales rouges façon magazine, le choc : prix, chiffre). Avec une taille existante (`t110`, `t120`, `t140`…). Polices Bodoni Moda et Playfair : copier `tools/herk_motion/fonts/*.woff2` dans `assets/fonts/` du projet (sinon police de secours).

**Glitch** : faire les 2 versions de l'image, `treat.py x.jpg assets/img/x.jpg --look mono` (la photo) puis la même commande avec `--glitch 4` (écrit x_0..x_3.jpg).

- `alive` = la règle « tout bouge » : zoom lent +5,5 %/s, mise au point qui part du flou (9 images), coups de zoom sur le mot fort. À mettre sur toute photo/vidéo qui tient plus de 0,5 s.
- `.ph` a un voile sombre haut/bas (`shade=False` pour l'enlever) ; le mur a un voile central. Si le texte se lit mal sur l'image, passer l'image en `--look deep`.
- `negFlash` sur un élément, **jamais `.wrap`** et jamais dans les 0,5 premières secondes d'une scène : l'entrée floue écrase le filtre. Pareil pour `strobe` (sinon il passe flou).
- Le texte (`.col`) passe devant le mot géant et le décor ; le mot géant passe derrière le sticker. Garder le texte en haut (`justify-content:flex-start;padding-top:240px`) quand il y a un mot géant ou un décor.
- Vidéo : `id` obligatoire (le helper le met), sinon figée au rendu.
- Les sons de ces effets (rafale de clics, clic par carte, clic du flash, impact du mot géant, glitch, boum grave de la carte noire, rafale du stroboscope) sont posés tout seuls par `sfx_mix.py` (section 6). Le mur 3D reste muet.
- Réf. du test complet : `video-projects/test-ev1` (lot 1) et `video-projects/test-ev1b` (lot 2 + musique).

### 4. Vérifier
```bash
cd video-projects/<slug>
python -I build.py
npx hyperframes lint                     # 0 erreur (les warnings ambient-bg et nested sont normaux)
node ../../scripts/preflight.mjs .
npx hyperframes snapshot --at <fin de chaque scène - 0,3 s> --no-end --describe false --timeout 20000
```
Lire `snapshots/contact-sheet*.jpg` : rien ne déborde du cadre ou d'une carte, le sticker ne cache aucun texte, les icônes sont nettes.

### 5. Arrêt 2 — studio de review dans le Chrome de Zaki (avant TOUT rendu final)
Zaki regarde, entoure et commente lui-même avant le rendu (validé le 2026-10-23). Le studio HyperFrames (`npx hyperframes preview`) plante souvent chez lui : ne plus s'en servir pour l'aperçu.
**Aperçu direct, plus de rendu brouillon** (Zaki, 2026-10-25 : « rendre en MP4 prend plus d'une heure, je perds du temps à attendre ») :
```bash
python ../../../skills-video/tools/herk_motion/review_studio.py . --live --port 3020   # en arrière-plan ; lance aussi hyperframes play sur 3021
```
Le studio joue la composition en direct (son compris), dessin et commentaires inchangés. À l'enregistrement, le serveur capture l'image exacte de chaque commentaire (`hyperframes snapshot`, ~1 min) et pose les dessins dessus. Après une correction : `python build.py` puis F5 dans le studio, rien à rendre. Le mode `--video renders/x.mp4` reste pour revoir un MP4 déjà rendu.
**Sons dans l'aperçu** : si build.py écrit `EXTRA_CUES` et appelle `sfx_mix.py --bed`, les effets sont mixés avec la voix dans `assets/vo-sfx.mp3` (une seule piste audio : deux pistes de 11 min font échouer `hyperframes snapshot`). Dans ce cas, NE PAS relancer `sfx_mix.py` après le rendu final (sons en double). Réf. `video-projects/yt-1022/`.
Ouvrir `http://localhost:3020` dans **son Chrome** (Claude in Chrome ; il ne voit pas le panneau navigateur de l'app) et lui dire en 2 lignes comment s'en servir : dessiner (entourer / encadrer / flèche / crayon) sur l'image en pause, écrire le commentaire, clic sur un mot = aller au mot (Maj+clic = une phrase), puis « Enregistrer + copier le prompt pour Claude ».
- Le studio écrit `review/rN/` dans le projet : `prompt.md` (le prompt qu'il colle), `review.json`, `cNN.png` (image annotée par commentaire). **Lire chaque image** avant de corriger : la zone entourée dit où agir.
- Corriger dans build.py → planche (étape 4) → `python build.py` → F5 dans le studio. Boucle jusqu'à ce que Zaki dise OK.
- Pas de rendu final sans son OK explicite, même s'il a dit « je te laisse faire » plus tôt dans la vidéo.
- Piège moteur (2026-10-25) : une vidéo dans une scène qui commence pile à la fin d'une scène à plusieurs vidéos peut rester bloquée sur sa 1re image (noire). Vérifier sur la planche ; sinon image fixe + zoom lent.

### 6. Rendu — après OK explicite seulement
```bash
npx hyperframes render --quality high --output renders/<slug>_muet.mp4   # ~4,5 min pour 60 s, en arrière-plan
python ../../../skills-video/tools/herk_motion/sfx_mix.py . renders/<slug>_muet.mp4 renders/<slug>.mp4
```
**Effets sonores par défaut** (Zaki, 2026-10-22) : `sfx_mix.py` lit les scènes de build.py et pose un son sur chaque événement. **Pas de swish aux changements de scène** (Zaki, 2026-10-25 : « il y en a tellement que ça devient moche ») : mettre `SFX_SKIP = {"swish"}` dans build.py. Sons posés : impact sourd sur `slam`, clic doux sur `carrier` / `pop` / `seq` / changement de pose, clic net sur `popCards` / `negFlash`, rafale sur `mosaic`, son de fin sur la dernière scène. Volume calé sur la voix (2 à 7 dB dessous), limiteur -1 dB, trace dans `sfx-cues.txt`. Un son précis en plus : `sfx(t, 'impact')` dans le JS de la scène (rôles : hit, impact, swish, glitch, riser, subboom, click, click_soft, outro). Sons gratuits et libres dans `tools/herk_motion/sfx/`.
**Musique (option)** : ajouter `--musique assets/music.mp3` (morceau dont Zaki a les droits ; celui de short-motion `tools/short_motion/public/bg_music.mp3` est déjà utilisé chez lui). Posée 5,5 LU sous la voix, sans compression. Dans le JS : `music(t0, t1, 'cut')` coupe la musique net sous la punchline (elle repart à t1 : la phrase claque à sec), `music(t0, t1, 'down')` la baisse de 8 dB ; elle baisse toute seule sous chaque carte noire. Une ou deux coupes par vidéo, pas plus. **Générer le morceau** : pas encore branché. ACE-Step en local a été essayé puis désinstallé le 2026-10-22 (trop lourd : ~11 Go de modèles + PyTorch, la carte graphique bloquée). Piste en cours : une API (voir connections.md quand elle sera choisie).
L'aperçu Chrome (étape 5) est sans ces sons. `renders/<slug>_muet.mp4` peut être supprimé après livraison.
Puis extraire ~15 images (`ffmpeg -ss t -frames:v 1`) en planche et la lire, et vérifier le son (`volumedetect` et `silencedetect` : silence seulement sur le hold final).
Puis **re-transcrire le rendu** : `python ../../../skills-video/tools/herk_motion/verify_render.py . renders/<slug>.mp4` → `Re-transcription : OK` ou `MANQUANT x-y s : « … »` (voix coupée ou masquée : corriger avant de livrer ; un seul petit mot isolé = souvent du bruit de Whisper, réécouter). Livrer avec SendUserFile et proposer `/planificateur`.

## Vidéo YouTube 16:9 déjà montée, avec des trous à remplir (validé 2026-10-25, réf. `video-projects/yt-1022/`)
Zaki dépose sa vidéo longue (4K, enregistrements d'écran + passages noirs exprès) : « remplis les vides selon l'audio ».
- **Préparer** : proxy 1080p (`assets/src/main.mp4`), `vo.mp3` extrait, transcription, puis repérer les trous (`blackdetect`) et classer chaque passage gardé : **S** = écran (recadré sans onglets, barre d'adresse ni barre des tâches, dans le cadre de `tools/herk_motion/frame_screen.py`), **F** = rendu vertical sur fond noir (image entière dans le cadre). Sa vidéo = sous-composition `base` (vidéo + cadre par passage, `data-media-start` = début du passage), les scènes motion vont dans les trous.
- **Même cadre pour toute vidéo d'écran qu'il donne** : jamais ses onglets, sa barre des tâches, ses extensions ni ses abonnements à l'écran.
- **Preuves** : quand il dit « vous voyez ici » ou parle d'un résultat, montrer la vraie preuve (ses rendus, l'original et sa version côte à côte). Une comparaison reste à l'écran assez longtemps ; un 3e exemple s'ajoute À CÔTÉ, ne recouvre jamais les deux premiers.
- **Exemple entrée → sortie** : les deux vidéos doivent aller ensemble (même style, la vraie référence et le vrai résultat), sinon on ne comprend rien.
- **Pas de slide seule longtemps** : dès qu'une scène dure plus de ~4 s, ou que le sticker est « tête seule », y mettre une vidéo ou une capture (ses vidéos fournies, ses vidéos IA de `Downloads/Vidéo/Caracter v2`, extraits de son propre écran). Une vidéo qui n'illustre pas la phrase : on l'enlève (« cette vidéo ne sert à rien »).
- **Fond jamais statique** : taches de couleur floues qui bougent (jaune, menthe, pêche), sol en perspective qui défile, teinte qui varie, croix qui dérivent. Partout, toute la vidéo.
- **Sticker plus petit en 16:9** : `pose_h` 640 par défaut, colonne de 600 px ; poses « tête seule » (`content_yeux_fermes`, `choque`) 470 max.
- **Réseaux sociaux / « millions de vues »** : vraies captures dans son Chrome (profil TikTok, onglet Shorts YouTube trié par Populaires, onglet Reels Instagram), recadrées sur la grille avec les compteurs, sans sa barre latérale ni ses abonnements.
- **Zoom demandé sur une capture** : `transform-origin` sur la zone, cadre jaune, puis zoom ; jamais un simple encadré.
- **Textes** : toujours vérifier qu'aucun texte ne déborde de sa carte (planche à chaque passage).
- **Review** : il recolle parfois un ancien prompt. Toujours lister `review/` et lire le `rN` le plus récent avant de corriger.
- **« La voix est décalée » en aperçu direct** : le lecteur dérive sur les longs passages de sa vidéo. Vérifier sur un rendu (comparer image et son au source) avant de toucher au projet ; en rendu c'était calé à 0 ms.
- **Changer seulement le son après le rendu** (retirer ou baisser des effets) : refaire `assets/vo-sfx.mp3` (`python build.py`) puis remplacer la piste son du MP4 (`ffmpeg -i rendu.mp4 -i assets/vo-sfx.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k`). 1 minute, pas de nouveau rendu.
- **Durée** : rendu final haute qualité d'une vidéo de 11 min ≈ 1 h 55 (brouillon ≈ 1 h 15) : d'où l'aperçu direct pour toutes les reviews.

## Pièges rencontrés (2026-10-15)

- Cloner le kit sur Windows : `git config core.longpaths true` (sinon « Filename too long »).
- Lint : ne jamais animer `letterSpacing` (texte qui saccade), utiliser `scale`.
- Pas de `<link>` Google Fonts : écrire `font-family` suffit, le compilateur embarque Inter et JetBrains Mono.
- Texte chrome (`background-clip:text`) : ne pas le poser sur un élément `.glass`, car le fond verre écrase le dégradé et la pastille sort vide. Mettre le texte dans un `<span class="chrome">` à l'intérieur.
- Halo sur texte chrome : `filter: drop-shadow`, pas `text-shadow`.
- Gros chiffres en mono (prix) : 140-160 px max dans une carte de 900 px.
- Dans build.py, écrire `\n` dans les chaînes JS générées (pas de vrai saut de ligne).

## Historique
- 2026-12-18 · modification · voix ElevenLabs = Ilan (`ozVFcYMzEYF561D1IKA0`) à la place de Noé, Antoine abandonné aussi · demande de Zaki
