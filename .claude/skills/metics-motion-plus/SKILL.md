---
name: metics-motion-plus
description: Version DÉVELOPPÉE de /metics-motion - même style Metics (blanc lavande, cartes 3D, bleu #0201E5, volet diagonal) + une bibliothèque d'animations qui grandit à chaque analyse de vidéo (les meilleures animations repérées sont refaites en code et rangées dans tools/metics_motion_plus/animations/). Sert aussi à AJOUTER des animations depuis une vidéo analysée. Use when Zaki choisit "la version développée" au début d'un montage metics, dit "metics-motion-plus", "metics plus", "version développée", "ajoute cette animation à metics", "prends les meilleures animations de cette vidéo", ou après une analyse de vidéo (/analyse-viral, /video-youtube étape 1).
---

# metics-motion-plus : la version développée de metics-motion

**Ce qui change par rapport à `/metics-motion` (la basique, gardée telle quelle)** : uniquement l'animation. Le déroulé (préparer, storyboard, construire, vérifier, aperçu, rendu) est le même. En plus :
1. une **bibliothèque d'animations** à piocher au storyboard (section « Bibliothèque d'animations ») ;
2. une **procédure pour l'enrichir** après chaque analyse de vidéo (section « Ajouter des animations »).

**Basique ou développée ?** Au tout début d'un montage au style Metics (avant l'étape 1), poser UNE question à Zaki : « On monte en version basique ou développée ? ». Basique → suivre `/metics-motion` (`.claude/skills/metics-motion/SKILL.md`). Développée → ce skill.

**Autre style disponible** : « nuit bleue » (`references/styles/nuit-bleue/STYLE.md`), fond sombre, animations de la vidéo Antigravity.

**Style** : `references/styles/metics-ai-agent/STYLE.md` + 9 frames de la vidéo source dans le même dossier. Le relire avant chaque storyboard.
**Gabarit** : `tools/metics_motion_plus/template.html` (copie de la basique au 2026-12-02, c'est celle-ci qu'on fait évoluer) + polices `tools/metics_motion_plus/fonts/`.
**Bibliothèque** : `tools/metics_motion_plus/animations/INDEX.md` (catalogue) + un fichier `.html` par animation.

## Bibliothèque d'animations (au storyboard)
- Lire `animations/INDEX.md` avant d'écrire le storyboard.
- Dans le tableau du storyboard, la colonne **composant** peut citer une animation de la bibliothèque (`A03 compteur-qui-explose`). Une animation de la bibliothèque n'est utilisée que si elle **explique la phrase dite**, jamais pour décorer.
- Varier : pas deux fois la même animation de la bibliothèque à moins de 30 s d'écart.
- Pour l'intégrer : copier dans `index.html` les 3 blocs balisés du fichier (`CSS Axx`, `HTML Axx` dans la scène, `JS Axx`), puis appeler la fonction au temps voulu (`a03Compteur(12.4)`). Remplacer les textes de démo par les vrais mots de la voix.
- Une animation qui a besoin d'un réglage pour cette vidéo : le faire dans `index.html` du projet. Si le réglage améliore l'animation pour toutes les vidéos, mettre aussi à jour le fichier de la bibliothèque (et la date dans sa fiche).

## Ajouter des animations (après chaque analyse de vidéo)
Déclencheur : chaque fois qu'on analyse une vidéo (`/analyse-viral`, vidéo de référence de `/video-youtube`, vidéo collée par Zaki). Pas de question à Zaki avant : on le fait et on lui montre le résultat. **Pas de sous-validation en cours de route** : une fois la tâche lancée, on choisit les animations à coder avec la règle « nouvelle ET utile » et on code tout, on ne demande pas « je code celle-ci ? » entre deux. Voir mémoire `feedback_pas_de_sous_validation.md`.

1. **Repérer** : sur la planche de l'analyse (`planche.jpg`, `cuts.txt`), noter les moments où une animation fait comprendre une idée (un chiffre qui grimpe, un avant/après, un schéma qui se construit, une transition qui relie deux idées). **Pas de limite de nombre : on prend toutes celles qui sont nouvelles ET utiles** (décision de Zaki du 2026-12-02). Nouvelle = rien de proche dans `animations/INDEX.md` ; si elle fait mieux qu'une animation proche, améliorer la fiche existante au lieu d'en créer une. Utile = elle explique une idée, ce n'est pas de la décoration. Rien à prendre → le dire en une ligne, ne rien ajouter.
2. **Décortiquer** chaque moment image par image :
   ```bash
   python tools/metics_motion_plus/grab_anim.py <video.mp4> <debut> <fin> --slug <video>-<nom> [--fps 10]
   ```
   Lire `.tmp/anims/<slug>/planche.jpg` : ordre d'entrée des éléments, durées, courbes (rebond, glissé, flou), ce qui reste à l'écran. Pour un mouvement très rapide, `--fps 30` sur 1 à 2 s.
3. **Refaire en code, au style Metics** : copier `animations/_modele.html` en `animations/Axx-<nom>.html` (id suivant dans INDEX). On reprend le **mouvement** et l'**idée**, jamais le logo, la mascotte, le visage ni les couleurs de l'autre créateur : tout passe en bleu `#0201E5`, lavande, blanc, Inter, vert/rouge pour gain/erreur. Une fonction `axxNom(t)` qui place toute l'animation à partir du temps `t`. Classes et ids préfixés `axx-`.
4. **Tester seule** : la copier dans le projet labo `..\herk-edit-kit\video-projects\metics-plus-labo\` (`index.html` = le fichier de l'animation, `assets/` = gsap + polices), puis `npx hyperframes check` et `npx hyperframes snapshot` sur 4 à 6 temps. Lire la planche : l'animation doit se lire sans le son. Ne laisser aucune copie `.html` (ex. `index.bak.html`) à la racine du labo : `check` échoue en `multiple_root_compositions` (vu le 2026-12-03).
5. **Ranger** : une ligne dans `animations/INDEX.md` (id, nom, ce qu'elle montre, fonction, source vidéo · temps, date).
6. **Dire à Zaki** (court) : les animations ajoutées, chacune avec une image de la planche de test, et celles qu'on a écartées en une ligne.
   Il peut en refuser une : la déplacer dans `animations/_refusees/` avec la raison dans sa fiche, pour ne pas la refaire.

Règles de la bibliothèque :
- Une animation = une idée qu'elle explique. Pas d'effet gratuit (paillettes, particules, tremblements).
- Respecter les pièges du gabarit (plus bas) : pas de radial-gradient ni de clip-path décoratifs, pas plus de ~25 éléments lourds, rien par-dessus une vidéo, `.ch` en inline-block pour le lettre par lettre.
- Ne jamais modifier `/metics-motion` (la basique) pour y ajouter une animation : tout va ici.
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
cp ../../../skills-video/tools/metics_motion_plus/template.html index.html
mkdir -p assets/fonts && cp ../../../skills-video/tools/metics_motion_plus/fonts/*.woff2 assets/fonts/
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

## Option « montage long riche » (vidéo YouTube longue, voix + avatar fournis)
À proposer quand Zaki fournit un script + une voix off MP3 + une vidéo avatar pour une vidéo explicative de 5 à 15 min, ou dit « comme la vidéo des 3 niveaux ». Elle s'ajoute au style Metics (même bibliothèque d'animations), elle ne remplace rien.




Modèle de référence : `..\herk-edit-kit\video-projects\agent-3-niveaux\` (build.py, style.css, shots.py). Les copies réutilisables sont dans `tools/metics_motion_plus/long/` (voir plus bas). Style validé : mémoire `feedback_montage_long_valide.md`. Chaîne : « Babi AI ».

### Ce que Zaki veut (règles dures, nées des 16 retours de la v1)
1. **Mélange** : beaux visuels, images générées, animations, zooms, transitions. Jamais de cartes blanches avec du texte « code ».
2. **Vrais logos, vraies interfaces** : fenêtre ChatGPT, grosse barre qui tape, agenda coloré, cases n8n avec curseur, carte Maps, post LinkedIn. Logos dans `assets/logos/*.svg` (skill `media-use` / svgl, gilbarbara/logos, simpleicons, vscode-icons).
3. **Plans de 6 s maximum** (`Shot` refuse plus de 6.2 s). Chaque élément apparaît **sur le mot qui le nomme** (temps lus dans `transcript.json`, jamais à l'œil).
4. **Images générées** (Higgsfield, autorisé quand il le demande ou dans ce skill) : l'image est **la chose dite**, pas une métaphore lointaine. 5 à 8 images par vidéo, style cohérent, fond détouré si besoin (`remove_background`).
5. **Vidéos trouvées sur internet** : pour une ouverture ou une preuve (extraits où des gens disent un mot précis, démo d'un outil). Jamais recopier la sélection de la vidéo de référence, même réordonnée (« je ne veux pas un truc de plagiat »). Chercher ses propres sources, volumes égalisés sur la voix (`volumedetect`), zoom lent.
6. **Sons** : bed `sfx.wav` mixé depuis `tools/short_bleu/sfx_lib/*.wav` (typing, click, pop, chime, whoosh…). Chaque son correspond à ce qu'on voit. **Whoosh de transition sur 1 plan sur 4 seulement.** Pas de « slot ». Volume bas sous la voix. Pas de musique sans morceau fourni.
7. **Avatar** (HeyGen, fourni par Zaki) : passages de **8 s maximum**, 5 à 7 par vidéo, cadrés au début, aux charnières et à la fin (dernier passage avec la barre « Babi AI » + abonne-toi). Jamais d'avatar qui parle plus de 8 s.
8. **Ouverture** : si le sujet s'y prête, clips réels où l'on entend le mot clé, puis un **pont animé** (pas d'avatar brutal), puis l'avatar. Seul le mot clé doit s'entendre.
9. Pas de rendu final sans OK de Zaki. Aperçu direct (`review_studio --live`), jamais de brouillon MP4.
10. Pas de redite, pas de vie perso, le texte de Zaki fait foi.

### Entrées
- Script validé (Claude Docs) + **voix off MP3** (ElevenLabs, générée par Zaki) + **vidéo avatar HeyGen** (généré par Zaki d'après les passages du storyboard).
- Si l'un manque, le demander une seule fois.

### Déroulé
1. **Préparer** : `node scripts/new-video.mjs <slug>` dans `herk-edit-kit`, copier `tools/metics_motion_plus/long/modele/{build_modele.py→build.py, style.css, shots.py, render.bat}`, adapter `D` (durée voix), `AV` (passages avatar : nom, début, fin), le nom de projet dans `shots.py` et `render.bat`.
2. **Voix** : réencoder en WAV 16k mono avant Whisper (mémoire `project_whisper_elevenlabs_reencode`), `tools/herk_motion/transcribe_words.py` → `transcript_vo.json` (mots + temps). Garder `transcript.json` = copie décalée de l'ouverture.
3. **Storyboard** (onglet dans le Doc) : un plan par idée, colonne composant (voir catalogue), 7 passages avatar ≤ 8 s listés A1… avec temps, phrase, cadrage et MP3 découpé. Lire `tools/metics_motion_plus/animations/INDEX.md` (A01–A36) et piocher seulement ce qui explique la phrase. Zaki valide, puis il génère l'avatar.
4. **Assets** : logos SVG, images Higgsfield (générer par lot : `generate_image_batch`, `media_upload` si références), avatar découpé en `assets/avatar/A1..An.mp4` (30 fps, sans audio, offset de 0.8 s si HeyGen décale).
5. **Ouverture** (option) : `tools/metics_motion_plus/long/intro/` : `google_search_modele.html` (page de recherche qui tape le mot, rendue en `google.mp4`), extraits ffmpeg en `make_intro_modele.py`, `bridge_modele.html` (pilule bleue verre qui zoome → `bridge.mp4`). Sortie `assets/intro.mp4` ré-encodée `-g 30`. `build.py` lit sa durée `O` et décale toute la composition.
6. **Construire** : `python build.py`. Il doit afficher « N plans, le plus long ≤ 6.2 s, N sons, trous : [] ». Composants de build.py : `Shot`, `bigbar`, `chat`, `pill`, `bigcards`, `photo`, `cards`, `post`, `mapcard`, `gantt`, `flow`, `question`, `stamp`, `nodeshot`, `column`, `stairs`. Étendre au besoin, sans casser les anciens.
7. **Vérifier** : `npx hyperframes lint` (0 erreur ; le faux positif `gsap_exit_missing_hard_kill` sur de longues pages est cosmétique), puis `python shots.py` (planches de captures, `hyperframes snapshot` time-out sur les longues compositions) et regarder TOUTES les planches. Corriger.
8. **Aperçu** : `python tools/herk_motion/review_studio.py . --live --port 3020` + `npx hyperframes play` (port 3021), ouvert dans le Chrome de Zaki. Il commente, on corrige (jusqu'à « top »).
9. **Rendu** (après OK explicite) : `render.bat` lancé en fenêtre cachée avec chemin complet entre guillemets ; chunked encode, `--workers 6`. ~35 min pour 6,5 min de vidéo. Suivre `renders/render-log.txt` (finit par `FIN 0`).
10. **Contrôle final** : `ffprobe` (1920x1080, 30 fps, aac), `tools/herk_motion/verify_render.py` (≈ 99 % des mots ; les écarts d'orthographe Whisper sont normaux), planche de 12 images du MP4, `volumedetect` (moyenne ≈ −18 dB, max < 0 dB).
11. **Livraison** : `tools/livraison_drive.py` (Drive + fiche publication par plateforme + ressource gratuite). Modèle de fiche : `tools/metics_motion_plus/long/modele/publication_modele.md`. Miniature : donner les prompts (`/miniature-prompts`), ne pas générer sauf demande de Zaki.
12. **YouTube** : voir piège ci-dessous, puis `/youtube-post`.

### Pièges appris
- `hyperframes snapshot` : « Navigation timeout » sur la composition complète → `shots.py`.
- Lancer `render.bat` : chemin complet entre guillemets, sinon rien ne démarre.
- Les vidéos sont dessinées par-dessus le DOM au rendu : ne rien mettre au-dessus d'une vidéo.
- **YouTube / Babi AI** : le compte est dans un AUTRE navigateur que le Chrome de Claude. Le token OAuth (app en mode Test) expire tous les 7 jours (`invalid_grant`). Dans ce cas : lancer `python tools/youtube_get_token.py` en arrière-plan, donner à Zaki le lien brut, il autorise dans son navigateur. Jamais d'écran Google dans le Chrome de Claude. Vérifier que la chaîne du token est « Babi AI » avant tout upload.
- `livraison_drive.py` recrée le dossier racine si l'ancien id est supprimé (corrigé le 2026-12-17).
- Whoosh partout = trop ; sons sans rapport avec l'image = retour de Zaki.
- Reprendre l'ouverture de la vidéo de référence = refusé (plagiat).

### Fichiers du skill
- `tools/metics_motion_plus/long/modele/` : `build_modele.py` (generateur 924 lignes, la source de vérité du style), `style.css`, `shots.py`, `render.bat`, `publication_modele.md`
- `tools/metics_motion_plus/long/intro/` : `make_intro_modele.py`, `google_search_modele.html`, `bridge_modele.html`
- Bibliothèque d'animations : `tools/metics_motion_plus/animations/` (enrichie à chaque analyse de vidéo, voir `/metics-motion-plus`)
- Sons : `tools/short_bleu/sfx_lib/`

## Historique
- 2026-12-07 · ajout · animations A07 (duel même demande) et A08 (références vers résultat) · repérées dans la vidéo de référence HappyWan (/video-youtube étape 1)
- 2026-12-09 · ajout · animations A09 retour-à-la-seconde, A10 cases-d'outils, A11 jauge-qui-se-vide · analyse de la vidéo de référence MAVEN Antigravity (/video-youtube)
- 2026-12-10 · ajout · renvoi vers le style « nuit bleue » (references/styles/nuit-bleue/STYLE.md), à proposer pour les tutos IA · retour de Zaki sur le montage Antigravity : il veut les animations de la vidéo de référence, vidéo à gauche et écriture à droite
- 2026-12-16 · ajout · animations A12 à A16 dans la bibliothèque (étoile, grand chiffre, bon ou mauvais, contexte qui grossit, boucle) · analyse de la vidéo de référence Muse AI (/video-youtube)
- 2026-12-16 · ajout · animations A17 à A36 (20 : chat, pilule de niveau, orbite, entraînement, agenda, circuit, onde de voix, définition, pipeline zoomé, boucle de versions, récap, abonne-toi…) · vidéo de référence « AI Agents » de Mostafa Magdy, Zaki veut le plus grand nombre possible
- 2026-12-17 · ajout · style validé par Zaki sur agent-3-niveaux (vrais logos et interfaces, images générées, plans de 6 s max calés sur les mots, son de transition 1 plan sur 4) ; modèle herk-edit-kit/video-projects/agent-3-niveaux/build.py, à reprendre pour les prochaines vidéos longues · retour « top du top »
- 2026-12-17 · ajout · option « montage long riche » (plans ≤ 6 s, vrais logos, images Higgsfield, vidéos trouvées, ouverture en clips, sons, rendu, Drive, YouTube) + modèles dans tools/metics_motion_plus/long/ · demande de Zaki : pas un skill de plus, tout dans /metics-motion-plus
