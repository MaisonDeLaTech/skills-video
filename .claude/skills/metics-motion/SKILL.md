---
name: metics-motion
description: Monte une vidéo YouTube 16:9 au style Metics Media (« Build Your First AI Agent ») - fond blanc lavande, cartes d'interface blanches en 3D légère, un seul accent bleu électrique #0201E5, titres grotesques très gras, volet diagonal bleu à chaque coupe, cartes chapitre bleues en serif, habillage face caméra (pilules check, nom, URL, sticker prix). Face caméra continue de Zaki + inserts motion design calés sur sa voix. 100% code (HyperFrames), gratuit. Use when Zaki dit "metics-motion", "style Metics", "comme la vidéo Build Your First AI Agent", "le style bleu et lavande", "monte ma vidéo dans ce style", ou dépose un face caméra / un MP3 en demandant ce style.
---

# metics-motion : face caméra + inserts motion, style Metics

**Avant tout montage, poser UNE question à Zaki : « On monte en version basique ou développée ? »** Basique → ce skill, sans rien changer. Développée → `/metics-motion-plus` (même style + bibliothèque d'animations qui grandit à chaque analyse de vidéo). Ce fichier reste la version basique : ne jamais y ajouter d'animation, elles vont dans `/metics-motion-plus`.

**Style** : `references/styles/metics-ai-agent/STYLE.md` + 9 frames de la vidéo source dans le même dossier. Le relire avant chaque storyboard.
**Gabarit** : `tools/metics_motion/template.html` (démo 28 s, toutes les pièces) + polices `tools/metics_motion/fonts/`.
**Démo de référence** : `..\herk-edit-kit\video-projects\metics-kit\` (validée par Zaki le 2026-11-08 pour en faire ce skill).

## Entrées
- **Face caméra MP4** de Zaki (sa voix dedans) : cas normal. Le face caméra tourne en continu, les scènes motion passent par-dessus.
- **Ou MP3 seul** : tout en scènes motion, pas de face caméra (retirer `#fcWrap` et les scènes face caméra).
- **Ou script texte** : passer d'abord par la voix (`tools/herk_motion/tts_elevenlabs.py`), script montré et validé **avant** de générer la voix.
- Format **16:9 1920×1080 30 fps** par défaut (c'est le format du style). 9:16 seulement si Zaki le demande.

## 1. Préparer (sans demander)
```bash
cd ~/herk-edit-kit
node scripts/new-video.mjs <slug>
cd video-projects/<slug>
cp ../../../skills-video/tools/metics_motion/template.html index.html
mkdir -p assets/fonts && cp ../../../skills-video/tools/metics_motion/fonts/*.woff2 assets/fonts/
# face caméra : proxy 1080p H.264 (une 4K rend l'aperçu lent)
ffmpeg -i "<face_cam.mp4>" -vf scale=1920:-2 -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k assets/facecam.mp4
ffmpeg -i assets/facecam.mp4 -vn -ac 1 -ar 44100 assets/vo.mp3
python ../../../skills-video/tools/herk_motion/transcribe_words.py assets/vo.mp3 .
```
- Une ALERTE « phrase oubliée » de transcribe_words bloque le storyboard (écouter, corriger transcript.json, relancer avec `--check`).
- Corriger les noms propres écorchés (« Cloud » → Claude…).
- `meta.json` : `"id": "<slug>"`, 1920×1080, 30 fps. Mettre le même id dans `data-composition-id` et `window.__timelines['<slug>']`.

## 2. Storyboard → arrêt 1
Écrire `STORYBOARD.md` : tableau scène · début · durée · phrase dite · **type** (face caméra / motion) · **composant** · textes à l'écran. Montrer, attendre le OK.
- **Structure de la référence** : la première minute est un **hook très monté**, avec une coupe toutes les 3 à 8 s et une alternance face caméra ↔ scène motion. Ensuite, face caméra plus long, avec une scène motion pour **expliquer chaque idée avant de la montrer**.
- Chaque chapitre s'ouvre sur une **carte chapitre bleue** (mono « ÉTAPE 3 · CHAPITRE 06 » + titre serif).
- Les démos d'écran réelles de Zaki passent en plein écran, sans habillage. Elles vont dans le cadre de `tools/herk_motion/frame_screen.py` : jamais ses onglets, sa barre des tâches ni ses extensions.
- Une idée par scène motion, textes courts en français. **Vrais chiffres seulement** (prix, compteurs) : ceux dits dans la voix.
- Vraies marques citées = vrais logos en pilules blanches (skill `media-use`, voir herk-motion « Icônes produits »).
- 3 couleurs, pas plus : bleu `#0201E5` (accent), vert `#22B356` (validé, gain), rouge `#E5484D` (erreur, problème). Le reste en noir, lavande et blanc.

**Avatar parlant (format demandé par Zaki le 2026-11-09)** : chaque storyboard place des passages où son avatar parle à l'écran. C'est **Zaki qui génère ces vidéos** d'avatar, pas moi.
- Le type de scène devient : face caméra / motion / **avatar**.
- Sous le tableau, une section **« À générer : avatar parlant »**, une ligne par passage : n° (A1, A2…), début → fin, durée, phrase exacte dite, cadrage (plein écran avec habillage, ou dans une carte blanche 3D, ou incrusté en coin pendant une scène motion).
- **Lui donner UN SEUL MP3** avec tous les passages collés, 1 s de silence entre chacun, + un `reperes.txt` (temps de chaque passage dans ce MP3 et dans la voix). Jamais un fichier par passage (rappel de Zaki, vidéo REA 2026-11-22). Il génère une seule vidéo, je mesure le décalage (≈ 0,8 s) et je la découpe en A1.mp4, A2.mp4…
- Il dépose ses vidéos en `assets/avatar/A1.mp4`, A2… Les intégrer comme le face caméra : `muted playsinline` dans un wrapper à la racine affiché par opacité, le son reste celui de `vo.mp3`.
- Un passage avatar = une idée parlée sans visuel concret à montrer (transition, opinion, question au spectateur). Garder le motion pour ce qui se montre.

## Démos d'écran : la caméra (retours de Zaki, lot 3 « Claude Code gratuit », 5 tours de review, 2026-11-20)
Une démo d'écran est un **tuto** : le spectateur doit pouvoir refaire chaque geste. Modèle à copier : `..\herk-edit-kit\video-projects\claude-code-gratuit-lot3\build_screens.py` + `timing.py` + `gen_index.py`.

**Toujours partir du plan large**
- Chaque plan commence sur la fenêtre **entière** pendant au moins 0,6 s. On ne coupe jamais directement sur une zone zoomée. Si le plan continue un zoom du plan précédent, revenir d'abord au large (`zoom None`).
- Ensuite, aller **vers** l'info en zoom animé, depuis le large. Le spectateur doit voir où se trouve la zone dans la page avant qu'on zoome dessus.
- Le cadre de base, c'est la fenêtre de l'appli, sans onglets du navigateur ni barre des tâches.

**Zoomer peu, et pas partout**
- Le zoom doit rester léger : **1,25× environ** (cadre ≥ 1400 px de large sur une source de 1740 à 1800). Jamais 2× ou plus. Les zooms sur 700 à 900 px ont tous été refusés (« trop zoomé », « on voit rien »).
- **Pas de zoom** quand il faut voir un ensemble, sinon on rate ce qui compte :
  - du code ou un terminal qui écrit : laisser lire tout le code ;
  - un résultat final, par exemple une page qui marche avec son total ;
  - une page où l'on va cliquer, avec ses onglets et ses boutons ;
  - une page d'où l'on copie quelque chose.
- Avant chaque zoom, vérifier que tout ce que la voix nomme reste dans le cadre zoomé.

**Montrer chaque clic**
- Chaque « clique sur X » de la voix doit montrer le clic dans le rush, au moment où la voix le dit : l'onglet, le bouton, la page qui change.
- Pour trouver le clic, faire une planche du rush seconde par seconde (`ffmpeg -ss t`). Ensuite, découper la partie en morceaux `(rush, a, b, jusqu'à)` pour que la seconde du clic tombe sur le mot.
- Ne jamais accélérer un rush (×3 ou plus) sur un passage où il y a un clic : il devient invisible. Les temps d'attente peuvent être accélérés, les gestes jamais.
- Un rush qui n'atteint pas encore le résultat voulu (« En cours… », réponse vide) ne sert à rien : prendre la suite du rush, jusqu'à ce que la réponse s'affiche.
- Filmer et montrer les erreurs aussi, elles font partie du tuto.

**Entourer l'info, en couleurs**
- Ce que la voix nomme est entouré d'un cadre de couleur incrusté. C'est `drawbox` dans ffmpeg : 4 px de couleur, un contour noir, 6 px de marge pour ne jamais toucher ni cacher le texte.
- **Une couleur par info dans un même plan** : jaune, vert, orange, rose, bleu, rouge. Le cadre apparaît pendant que la voix dit la chose.
- Quand on doit copier quelque chose (adresse, commande, clé), entourer aussi **l'endroit où on le trouve** sur la page, pas seulement le champ où on le colle.
- Un cadre ne passe jamais sur un titre ni sur une phrase voisine : le vérifier sur la planche.

**Laisser le temps**
- Les manipulations vont trop vite pour la voix seule. Insérer des **silences** dans la voix (`timing.py`, liste GAPS) : 1 à 3 s après chaque geste à refaire (clic, copie, collage, commande tapée).
- Placer chaque silence au point le plus calme près de la fin de phrase : scanner le RMS, jamais au milieu d'un mot. Pas de silence dans un passage avatar.
- Tous les temps (scènes, cadres, zooms) restent écrits en temps de la voix d'origine. `T(t)` ajoute les silences, donc on en ajoute un sans rien recaler à la main.

**Flou** : la clé, le prénom et l'email sont floutés **par mise en page**. Quand le terminal défile, l'email change de place : refaire une planche (début, milieu et fin de chaque morceau) et vérifier chaque position.

**Consignes de tournage à rappeler à Zaki avant qu'il filme**. Elles rendent le montage possible.
- La fenêtre doit être maximisée, toujours à la même taille, avec le zoom du navigateur à 100 %. Le cadre de base reste alors fixe d'une prise à l'autre.
- Avant chaque clic, poser la souris 1 s sur la cible, cliquer, puis attendre 2 s que la page change.
- Laisser la réponse ou le résultat s'afficher **en entier** et rester 3 s dessus avant de bouger : les réponses de l'IA, la page finale, le total.
- Pour une adresse ou une commande à copier, la survoler ou la sélectionner à l'écran avant de cliquer sur copier.
- Filmer chaque étape, les erreurs comprises. Mettre OBS en pause seulement pour une connexion ou une clé. Noter les moments à couper au lieu de supprimer un rush.

**Contrôle avant l'aperçu**
- Faire une planche des plans avec `build_screens.py --sheet`.
- Faire des snapshots aux temps de chaque « clique sur » et de chaque zoom.
- Pour chaque image, se demander si quelqu'un qui découvre l'appli voit où cliquer.

## Retours des lots 1 et 2 « Claude Code gratuit » (2026-11-19 et 20)
Ces règles complètent la section précédente.

**Du vrai plutôt qu'une maquette**
- Quand la voix décrit une action faisable à l'écran (télécharger l'appli, ouvrir une page GitHub), **la filmer en vrai**. Ne pas la remplacer par une maquette, même belle. Si OBS est fermé, utiliser `ffmpeg -f gdigrab`, puis recadrer et flouter.
- Quand la voix cite une source (« ce créateur recommande… », « sur GitHub »), montrer **le passage exact** : l'extrait de sa vidéo au moment où il le dit, la vraie page du dépôt. Pas une carte générique.
- Les miniatures ou extraits d'autres créateurs doivent être lisibles par le public : en français ou en anglais, jamais en arabe ou dans une autre langue. Pas deux visuels qui se ressemblent.
- Quand la voix parle d'une appli sans la nommer, la montrer : son logo ou sa fenêtre. Le spectateur ne doit jamais se demander de quelle appli il s'agit.

**Extraits d'autres créateurs (retours vidéo REA, 2026-11-22)**
- Hors d'un passage où la voix dit « les gens ont fait… », **jamais l'identité du créateur** : ni son visage, ni sa webcam en coin, ni sa mascotte. Prendre un moment propre de sa vidéo, ou recadrer (attention : beaucoup de sources sont en 4K, recadrer en proportions `iw*0.78`…), ou chercher l'image sur internet.
- Dans le chapitre « preuves » (« les gens ont refait… »), montrer la personne est permis.
- Un rush filmé **avec son** (voix du téléphone, son de l'outil) se montre en temps réel avec son vrai son : ajouter un silence dans la voix de la durée du son (GAPS) et un `<audio>` du rush à cet endroit. Ne jamais le couvrir avec la voix.
- Effets sonores : aucun par défaut, mais **légers si Zaki les demande** (`sfx_build.py`, ~1 son par geste clé, woosh rares et très bas, modèle `video-projects/rea-video/sfx_build.py`).
- Une métaphore (recette, gâteau) = un vrai dessin illustré, pas une carte de code.

**Montrer ce que la voix ne dit pas**
- Un clic nécessaire pour refaire le tuto (« Créer une clé », « Copy key », « Sign in ») se montre **même si la voix n'en parle pas**. Ajouter un silence dans la voix pour lui laisser sa place.
- Chaque fenêtre ou pop-up qui apparaît doit montrer d'où elle sort : le clic qui l'ouvre est à l'écran.
- Un changement de langue d'un site (chinois → anglais) est une étape : on la montre, on ne la coupe pas.
- Quand la voix dit « les autres » (fournisseurs, modèles, options), **les entourer tous**, pas seulement le premier.
- Quand la voix parle d'un élément visible (un nom, un logo, un bouton), l'entourer au moment où elle le dit.

**Le rythme**
- Une scène de concept clé (la révélation, un échange de « têtes ») doit durer assez pour être comprise : ajouter 2 s de silence dans la voix et ralentir l'animation d'autant.
- Plusieurs écrans qui changent vite à la suite (« clique, clique ») = refusé. Une page par geste, un temps d'arrêt sur chacune.

**Le son**
- **Aucun effet sonore** dans ce format : Zaki les a essayés sur le lot 1 puis retirés (« je préfère sans »). Ni swish, ni clic, ni impact.
- Ne **jamais réencoder un MP3 en MP3**. La voix perd sa clarté (retour de Zaki : « le son n'est plus clair »). Pour couper ou ajouter un silence, passer en WAV `pcm_s16le` et garder le WAV jusqu'au rendu.
- Son final : `norm.sh` (loudnorm en 2 passes, -14 LUFS, TP -1,5).

**Le rendu long**
- Lancer le rendu caché avec un `render.bat` (modèle : `..\herk-edit-kit\video-projects\claude-code-gratuit\render.bat`). Il fixe `PRODUCER_ENABLE_CHUNKED_ENCODE=true` et `FFMPEG_ENCODE_TIMEOUT_MS=3600000`, et écrit `FIN <code>` dans le log.
- **Avatar HeyGen** : mesurer le décalage du début (≈ 0,8 s) avant de découper A1, A2…

## 3. Construire (dans `index.html`)
Garder le CSS, le volet et les fonctions JS du gabarit. Remplacer les 6 scènes de démo par celles du storyboard, en copiant le composant voulu.

**Face caméra (piste continue, à la racine, jamais dans une scène minutée)** : remplacer `#fcPh` dans `#fcWrap` par
```html
<video id="fcv" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="TOTAL" data-track-index="0" muted playsinline></video>
```
et ajouter hors de `#fcWrap` :
```html
<audio id="fca" src="assets/facecam.mp4" data-start="0" data-duration="TOTAL" data-track-index="10" data-volume="1"></audio>
```
- Mettre à jour `data-duration` de `#root` et de `#wipe` à TOTAL.
- Pendant chaque scène motion : `tl.set('#fcWrap',{autoAlpha:0},début)` puis `{autoAlpha:1}` à la fin.
- Push-in lent sur chaque passage face caméra : `tl.fromTo('#fcWrap',{scale:1},{scale:1.05,duration:d,ease:'none'},t)`. Alterner avec un plan plus serré (`scale:1.25` + `transformOrigin` sur le visage), comme la référence.

**Scènes** : `<div id="sN" class="scene clip" data-start=".." data-duration=".." data-track-index="1">`. Les ids doivent être uniques dans tout le fichier : préfixer par la scène (`s07-titre`). Une scène motion commence par `<div class="mbg"></div><div class="floor"></div><div class="cam"><div class="stage" id="..">`. Les scènes face caméra n'ont pas de fond : elles ne portent que l'habillage.

**Coupe face caméra ↔ motion = toujours le volet** : `wipe(t)`, avec la bascule à `t + 0.24` (fin de la scène sortante = début de l'entrante = `t + 0.24`). Entre deux étapes motion, utiliser le **whip** horizontal flouté (voir `#stepA` → `#stepB`).

**Fonctions JS du gabarit** (temps = master, en secondes) :
| fonction | effet |
|---|---|
| `wipe(t)` | volet 3 bandes (blanc lavande, lavande, bleu) qui monte, couvre, puis redescend. ≈ 0,6 s |
| `cardIn(sel,t)` | carte qui arrive de la gauche, floue, rotation 3D, petit rebond |
| `lineUp(sel,t)` | ligne qui monte à travers un masque (`<span class="ln"><span id=..>texte</span></span>`) |
| `pop(sel,t)` | apparition avec rebond (icônes, pilules, badges) |
| `rise(sels,t,stagger)` | éléments qui montent du flou, en cascade |

**Composants à copier depuis le gabarit** :
| composant | ids gabarit | quand |
|---|---|---|
| carte titre (surtitre mono + 2 lignes, la 2e bleue lettre par lettre + pilules) | `#titleCard` | ouverture, annonce du sujet |
| serveurs + « En ligne » + fil + téléphone chat + notification prix | `#s2` | un agent qui tourne, une conversation |
| gros compteur + liste de tâches 3D qui défile | `#s3` (liste générée par le tableau `jobs`) | « 20+ tâches », un volume, une quantité |
| carte chapitre bleue serif | `#s4` | début de chaque chapitre |
| étape numérotée (pastille bleue + titre + carte avec lignes cochées) + whip | `#s5` | les étapes d'un tuto, une liste de fonctions |
| pilules check en haut à gauche | `#k1 #k2` | « pour qui », les prérequis |
| pilule nom en bas à gauche | `#name` | 1re apparition de Zaki |
| pilule URL en bas au centre | `#url` | un lien, une ressource |
| sticker dentelé bleu | `#sticker` | un prix, « Gratuit », une promo |

**Nouveau composant** (labyrinthe, fenêtre de chat, logos en pilules…) : même grammaire. Carte blanche `.card`, icône dans `.ico` lavande, ombres lavande, inclinaison 3D légère, tout entre en flou et en mouvement, rien de figé. Regarder la frame source la plus proche dans `references/styles/metics-ai-agent/`.

**Au-delà de ~3 min**, une sous-composition par chapitre (`compositions/chNN.html` montée avec `data-composition-src`), sinon le fichier devient ingérable. Le face caméra et le volet restent dans `index.html` : ils sont animés depuis la timeline principale, en temps global.

## 4. Vérifier
```bash
npx hyperframes check        # 0 erreur. Les ~13 warnings « une seule composition » du lint sont normaux
npx hyperframes snapshot --at <fin de chaque scène - 0,3 s>,<t volet + 0,2> --no-end --describe false --timeout 20000
```
Lire `snapshots/contact-sheet*.jpg` : aucun texte qui déborde de sa carte, aucune carte cachée derrière une autre, le volet couvre tout l'écran au moment de la bascule.

## 5. Arrêt 2 : aperçu dans le Chrome de Zaki (avant tout rendu)
```bash
python ../../../skills-video/tools/herk_motion/review_studio.py . --live --port 3020   # en arrière-plan
```
Ouvrir `http://localhost:3020` dans **son Chrome**. Il dessine et commente, puis colle le prompt. Lire `review/rN/` (le plus récent) et chaque image annotée, corriger, puis F5. Boucler jusqu'au OK. **Jamais de MP4 brouillon.**

## 6. Rendu : après OK explicite seulement
```bash
npx hyperframes render --quality high --output renders/<slug>.mp4      # en arrière-plan, long sur une vidéo de 10+ min
python ../../../skills-video/tools/herk_motion/verify_render.py . renders/<slug>.mp4
```
Puis une planche d'environ 15 images (`ffmpeg -ss t -frames:v 1`) à lire. Livrer avec SendUserFile, puis **livraison d'office, sans question** (règle du 2026-12-03) : `references/livraison-video.md`. Ressource gratuite créée, fiche publication pour chaque plateforme, MP4 + fiche dans le Drive (`tools/livraison_drive.py`). **Miniature : pas générée** pour une vidéo longue, juste le prompt dans la fiche, Zaki la fait.
**Sons** : aucun effet sonore par défaut dans ce style (`sfx_mix.py` lit les build.py de herk-motion, pas ce gabarit). Musique seulement si Zaki fournit un morceau.
**Effets sonores : aucun** (décision de Zaki du 2026-11-19, qui remplace la règle du swish du 2026-11-09). Voir « Retours des lots 1 et 2 ».

## Pièges rencontrés (2026-11-08)
- Lettre par lettre : chaque lettre doit être en `display:inline-block` (classe `.ch`), sinon le transform ne s'applique pas et le mot s'affiche d'un coup.
- Une carte posée sur un élément tourné en 3D (téléphone) passe derrière : lui donner `z:200` dans son tween.
- Le volet doit partir de `yPercent:80` et couvrir à `yPercent:-38` : avec la rotation de -12°, des valeurs plus petites laissent un coin découvert.
- Le lint lit les commentaires HTML : ne jamais y écrire une balise `<audio>` ou `<video>` d'exemple.
- `#url` : centrer avec `xPercent:-50` dans GSAP, pas avec `transform` en CSS (GSAP l'écrase).
- Ne pas animer `letterSpacing` (le texte saccade).
- **Rien par-dessus une vidéo** : au rendu final, les `<video>` sont dessinées AU-DESSUS du DOM, quel que soit le z-index (l'aperçu, lui, montre l'ordre normal). Une carte posée sur une vidéo disparaît derrière dans le MP4. Placer cartes et pilules à côté ou sous la vidéo, jamais dessus.
- Vidéo : `muted playsinline`, jamais dans un wrapper minuté. Le son passe par un `<audio>` séparé.
- Vidéo dans une carte (télé, fenêtre) : wrapper non minuté à la racine, affiché et caché par **opacité** (`tl.set(sel,{opacity:1/0})`, `opacity:0` en CSS). Jamais par `visibility` : le lecteur (`hyperframes play`, donc le studio) force `visibility` sur ces wrappers, ils restent affichés et leur vidéo noire couvre tout (2026-11-08, intro télé).
- **Rendu vide alors que l'aperçu est bon (2026-11-09)** : au-delà d'environ 25 éléments « lourds » (radial-gradient, filter:blur en CSS, clip-path), le moteur de rendu capture des images vides, même pour des éléments cachés. Le rendu affiche alors l'avertissement `composition_heavy_overlay_count_high` mais continue : le prendre comme une erreur. Mettre **un seul** `.mbg` + `.floor` à la racine, avant `#fcWrap`, jamais un par scène. Les scènes motion restent transparentes : le face caméra ou l'avatar est caché par opacité pendant ces scènes. Pas de clip-path ni de radial-gradient décoratifs.
- **Volume** : un MP3 ElevenLabs peut sortir à -30 LUFS. Après `sfx_mix.py`, normaliser en 2 passes `loudnorm` à -14 LUFS, TP -1,5 (script `norm.sh` du projet tele-intro).
- `cardIn` part de `opacity:0`, sans `tl.set(visibility)` sur un enfant de scène : un `visibility:visible` sur l'enfant le laisse affiché après la fin de sa scène.
- **Aperçu de Zaki : toujours la vidéo entière** dans un seul studio. Ne pas la découper en parties : il l'a demandé une fois, ça a pris trop de temps, et il a voulu revenir à la vidéo entière (2026-11-20).
- Si le studio de review ne répond plus (`curl localhost:PORT` → 000), le relancer et rouvrir l'onglet avant de donner le lien.
- **Décalage voix / visuel** : une vidéo écran (`screens.mp4`) se construit sur la même timeline que la voix éditée. Toute modification des silences oblige à reconstruire `screens.mp4` ET `index.html`.
- **Avatar : une seule génération HeyGen par partie.** Coller tous les passages avatar dans un seul MP3 (`assets/avatar/<partie>-avatar.mp3`), avec 1 s de silence entre chacun, et noter leurs temps dans le storyboard. Zaki fait une seule vidéo HeyGen avec, puis je la découpe en A1, A2… La voix vient du MP3 complet de la partie : pas de génération ElevenLabs par phrase.
