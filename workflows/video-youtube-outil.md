# Faire une vidéo YouTube sur un outil

Démarche suivie par Zaki et Claude pour la vidéo Roast Room, du 2026-10-30 au 2026-11-01.
Vidéo de référence terminée : `herk-edit-kit/video-projects/roast-room-final/renders/roast-room-complet-v3.mp4` (9 min 54).

## Règles de travail avec Zaki

- Écrire en français, très simple, avec des retours courts.
- Annoncer chaque étape et son coût, puis attendre son accord.
- Donner le résultat, le problème éventuel et la prochaine décision. Pas de longue liste.
- Ne rien publier et ne rien commiter sans son accord.
- Quand Zaki colle un retour du studio, lister `review/` et lire le `rN` le plus récent.
- Ne jamais écraser une version livrée. Chaque nouveau rendu ou assemblage prend un nouveau nom : `-v2`, `-v3`.

## Les étapes

### 1. Comprendre l'outil et la vidéo de référence

- Regarder ou transcrire la vidéo de référence, puis lancer l'outil et l'utiliser pour de vrai.
- Expliquer à Zaki, en mots simples, ce que fait l'outil et comment il marche.
- Répondre à ses questions. Elles révèlent ce que le public ne comprendra pas non plus.
- Repérer les animations de la vidéo de référence qui sont nouvelles et utiles (sans limite de nombre) et les ajouter à la bibliothèque de `/metics-motion-plus` (section « Ajouter des animations » de son SKILL.md).
- Noter ce qui manque. Exemple Roast Room : pas de plan dans le PDF, pas de pause, pas de voix. On a donc ajouté ces fonctions.
- Pour la Roast Room, Zaki l'a d'abord testée sur sa vraie question. Ce conseil reste privé et n'est jamais filmé.

### 2. Décider l'angle

- Présenter d'abord l'outil d'origine, puis ce qu'on a ajouté.
- Choisir un cas simple qui parle au public. Exemple : Babi, une personne inventée qui hésite à quitter son CDI.
- Utiliser un exemple en français, jamais un exemple déjà fourni en anglais.

### 3. Écrire le script dans Claude Docs

- Créer un document Claude Docs pour que Zaki puisse lire, modifier et commenter.
- Parties habituelles : introduction, cas fictif, présentation de l'outil, démonstration, utilisation, fin.
- Répondre aux commentaires dans leur fil. Relire le document avant toute modification.
- Script de la Roast Room : https://claude.ai/artifact/VtA8MjrNDtDz9a8GHFadNL

### 4. Faire tourner l'outil pour de vrai

- Lancer le cas en français et garder les vrais résultats.
- La voix off vient après les résultats, pour citer les vraies notes et les vrais chiffres.

### 5. Filmer avec OBS

- **Avant chaque tournage, donner à Zaki ces consignes, sans qu'il les demande** (retours lot 3, 2026-11-20). Elles servent aussi quand c'est Claude qui pilote l'écran :
  - Fenêtre maximisée, zoom du navigateur à 100 %.
  - Souris posée 1 s sur la cible avant de cliquer, puis 2 s d'attente.
  - Rester 3 s sur chaque résultat.
  - Survoler ou sélectionner ce que tu copies.
  - Filmer aussi les erreurs.
- OBS WebSocket : port 4455, sans authentification, activé par Zaki. Client Node dans la session : envoyer `StartRecord`, `StopRecord`, `PauseRecord`, `ResumeRecord`, `SaveSourceScreenshot`.
- Faire un essai court. Vérifier le cadre avec une capture OBS avant de lancer.
- Couper micro et son du bureau, sauf pour un plan qui doit garder le son de l'outil.
- Ne jamais montrer l'historique Claude : fermer la barre latérale avec `mcp__ccd_window__set_sidebar_collapsed`.
- Préparer hors enregistrement ce qui révèle des dossiers privés. Mettre en pause pendant le choix d'un dossier.
- Public non technique : pas de commandes à l'écran. On copie le lien, on le colle dans Claude et on écrit une phrase simple, tapée lettre par lettre.
- À l'écran de Zaki, Windows travaille à 125 % : pour les clics PowerShell, les coordonnées vont de 0 à 1536 × 864.
- Claude in Chrome : l'onglet du groupe n'est pas toujours devant. Le mettre devant puis vérifier.
- Après le tournage, rappeler à Zaki de remettre le son dans OBS et de désactiver le serveur WebSocket.

### 6. Écrire la voix et la faire générer

- Claude écrit la voix en se basant sur les images filmées, puis donne le texte prêt à copier.
- Zaki génère lui-même sa voix sur ElevenLabs : Noé, vitesse 0,98 (`sp98_s50_sb75`). La voix générée par Claude était jugée trop rapide.
- Si un mot est faux, Zaki régénère un passage. Claude raccorde les deux fichiers à une fin de phrase.
- Transcrire avec `tools/herk_motion/transcribe_words.py`, local et gratuit. Corriger « Cloud » en Claude et les noms propres.
- **Audio de l'avatar : un seul MP3, toujours.** Choisir les passages sans visuel concret (accroche, transitions, avis, limites, fin), les coller dans **un seul fichier** avec **1 s de silence** entre chacun (`anullsrc` de 1 s, jamais de 0 s), et noter dans un `reperes.txt` à côté le temps de chaque passage dans ce fichier et dans la voix off. Zaki génère une seule vidéo d'avatar avec, puis Claude la découpe en A1, A2… et s'occupe de tout le reste. Ne jamais lui donner un fichier par passage. Ne pas mettre dedans les titres de parties lus par la voix (« 2. C'est quoi… »). Exemple : vidéo REA, `Downloads\rea-avatar\rea-avatar.mp3` (2026-11-22).

### 7. Monter, partie par partie

- Avant de commencer, demander à Zaki : « version basique ou développée ? ». Basique = le montage habituel (`herk-motion` ou `/metics-motion`). Développée = `/metics-motion-plus` avec sa bibliothèque d'animations.
- Chaque partie a son dossier : `herk-edit-kit/video-projects/<slug>/`.
- Introduction et explications : skill `herk-motion` en 16:9, effets Editor V1 si Zaki est d'accord.
- Démonstration : la vidéo filmée, une caméra virtuelle, des cadres verts, et les vraies réponses en preuve. Montrer l'outil avant la preuve, avec un clic visible.
- Chaque scène doit être un schéma animé ou une vraie image, pas un écran vide.

### 8. Faire valider dans le studio

- `python skills-video/tools/herk_motion/review_studio.py . --live --port 3020`, puis ouvrir http://localhost:3020 dans le Chrome de Zaki.
- Zaki entoure, commente et colle le prompt. Claude lit chaque image, corrige, vérifie avec des captures, puis recharge.
- Pas de rendu final sans son accord.

### 9. Rendre chaque partie

- `npx hyperframes render --quality high --fps 30 --output renders/<nom>_muet.mp4`
- `python skills-video/tools/herk_motion/sfx_mix.py . renders/<nom>_muet.mp4 renders/<nom>.mp4`
- `python skills-video/tools/herk_motion/verify_render.py . renders/<nom>.mp4`
- Durée : environ 5 à 6 fois la durée de la vidéo. Donner une estimation et prévenir à la fin.
- Au-delà d'environ 1 min de vidéo : lancer le rendu dans un processus détaché (PowerShell `Start-Process cmd.exe`), car une tâche de fond de la session peut être coupée. Mettre `PRODUCER_ENABLE_CHUNKED_ENCODE=true` et `FFMPEG_ENCODE_TIMEOUT_MS=3600000`, sinon l'assemblage final s'arrête après 11 min (vu le 2026-11-03 sur 2 min 51).
- Rendu long (vu le 2026-11-06, 8 min 33) : lancer `render.bat` dans une fenêtre CACHÉE (`Start-Process ... -WindowStyle Hidden`), garder le PC éveillé (`request_keep_awake`), vérifier 2 min après le lancement puis toutes les 10 min. Un 1er lancement est mort en silence en 2 min, un 2e a reçu un Ctrl+C pendant l'assemblage : 1 h 45 perdues. Avec `--workers 6` : 65 min pour 8 min 33.
- Si les effets sonores sont déjà dans la composition (`assets/sfx-bed.mp3`), ne pas relancer `sfx_mix.py` sur le rendu.

### 10. Assembler

- Script de référence : `herk-edit-kit/video-projects/roast-room-final/assemble.py`.
- Ordre utilisé : introduction, cas fictif, présentation, démonstration, utilisation, fin.
- Égaliser avec un volume fixe par partie. Ne jamais utiliser `loudnorm` sur la voix.
- Ajouter une petite icône « Abonne-toi » quelques fois, avec un léger clic.
- Vérifier la durée, le niveau du son, les silences et des images de toutes les parties.
- Dire clairement que Claude n'a pas écouté le son. Zaki valide à l'oreille.

### 11. Préparer la publication

- Donner titre, description, chapitres, tags, commentaire épinglé et réglages YouTube.
- Mettre le lien de l'outil, le crédit de l'auteur d'origine et l'avertissement sur les simulations dans la description.
- Répondre « Oui » à la question YouTube sur le contenu modifié ou synthétique, par prudence.
- Style de titre aimé : `Comment avoir les conseils des meilleurs entrepreneurs du monde`, `Des milliardaires IA jugent mon projet`.

### 12. Créer les miniatures

- Générer l'image de base avec Higgsfield (`gpt_image_2_5`, 0,25 crédit l'image) depuis la photo de référence de Zaki, sans texte.
- Ajouter les portraits et le texte avec une page HTML rendue par Playwright, pour éviter les fautes.
- Format : JPG 1920 × 1080, moins de 2 Mo. Exemples : `roast-room-final/miniatures/`.
- Les personnalités doivent être grandes à côté de Zaki. Utiliser leurs portraits dessinés, jamais de fausses photos réalistes.
- Ne pas écrire qu'une vraie personne a parlé à Zaki. Si « IA » n'est pas sur l'image, le garder dans le titre.

## Goûts de Zaki pour le montage

- Introduction dynamique : voix à vitesse normale, sans pauses ajoutées.
- Partie d'explication : si Noé va trop vite, ajouter de toutes petites pauses, environ 0,15 s entre les phrases et 0,4 s entre les étapes.
- Pas de fond noir : fond beige qui bouge, repris de `yt-1022`, avec une couleur qui change selon le moment.
- Fonds choisis par Zaki le 2026-11-03, en plus du beige : `skills-video/tools/herk_motion/fonds/` (`vert-degrade.jpg`, `rouge-bleu.jpg`, `encre-rose.jpg`, 2304 × 1296). Toujours animés : zoom lent, léger glissement, teinte qui respire, lumière douce qui passe. Recette : `herk-edit-kit/video-projects/claude-2-0-fonds/build_images.py`. Refusés : fonds pastel dessinés (cahier, vagues, formes) et fonds tech dessinés (circuit, réseau, code).
- Changer de fond souvent, au fil des phrases et à chaque grand moment, pour que l'écran ne soit jamais le même.
- Écran filmé : grande fenêtre centrée, ombre douce, jamais d'ombre décalée. Un zoom montre toujours la zone entière (fenêtre, menu, texte), jamais coupée.
- Des icônes qui se dessinent plutôt que des rectangles de texte. Police Poppins pour les textes du montage.
- Une affirmation importante (forfaits, prix) se prouve avec une capture de la page officielle, la phrase surlignée.
- Peu de stickers, seulement quand ils comptent. Créer un sticker propre au personnage fictif.
- Pas de grand rectangle : une personne ou une icône claire. Le président de séance a un visage, qui se retourne pour devenir Claude.
- Effets sonores oui, musique non, swish jamais.
- Pas de bande de texte en bas de la vidéo.
- Extraits de l'outil : toute l'interface, tout le monde visible, aucun mouvement ajouté.

## Pièges rencontrés

- Une vidéo filmée qui dure plus longtemps que l'instant où sa scène commence (ex. extrait de 10 s dans une scène qui commence à 8 s) s'affiche en noir dans le studio : le lecteur prend son `data-start` pour un temps absolu. Retirer son `data-duration` (vu le 2026-11-04).
- Une classe CSS comme `.win` ou `.keys` existe déjà dans le moteur : préfixer les nouvelles classes (`.kbd5`, `.k5w`).
- Pour une démo filmée, caler chaque extrait sur l'heure réelle de chaque geste (noter l'heure de chaque clic) : sinon on montre des moments où rien ne se passe. Afficher les touches Windows et Mac à l'écran, même si la voix ne cite que Windows.

- Une erreur de rendu peut passer inaperçue avec `| tail`. Utiliser `set -o pipefail` et vérifier les dates des fichiers.
- Un fichier de sortie identique écrase l'ancien dès le début de l'assemblage.
- Une pause de 0 s avec `anullsrc` crée un fichier sans fin. Ne jamais ajouter de pause nulle.
- Mixkit peut refuser les liens 1080 : utiliser `-720.mp4` avec un en-tête `Referer`.
- Une bande en bas peut cacher la barre Windows. Avant de la retirer, refaire le cadrage. Un zoom de dernière minute coupe des textes.
- Le renommage d'un outil doit aussi cacher son ancien logo dans les vidéos déjà filmées.
- Vérifier le cadre après chaque retour : une image dans une transition peut être floue sans que la scène soit fausse.
- Rendu de plus d'1 min 30 : HyperFrames coupe l'encodage à 10 min. Lancer avec `FFMPEG_ENCODE_TIMEOUT_MS=3600000`. Durée réelle : environ 26 min pour 1 min 50.
- Si `index.html` contient la piste `assets/sfx-bed.mp3` (pour l'aperçu), la retirer avant le rendu muet. Sinon `sfx_mix.py` pose les sons une deuxième fois.
- Higgsfield Content Factory (vu le 2026-11-06) : le prix affiché n'est pas le coût. Il bloque une réserve d'environ 2 fois ce prix (120 crédits pour ~63 affichés) et rend le surplus à la fin. Coût réel : 1 min = 57 crédits, 1 min 30 = 89, 30 s = 48. Lancer les tests un par un, jamais en parallèle, sinon « Out of credits ». Prix officiel : 1 € = 20 crédits (écran de recharge).
- Moteur claude-2-0 (`_moteur_intro.py`) : `W` y est la largeur d'écran. Ne jamais nommer `W` une fonction des scènes (data-width cassé partout). Vu le 2026-11-06.
- Vidéo complète d'un seul bloc (8 min 30, réf. `video-projects/higgsfield-content-factory/`) : `hyperframes snapshot` peut échouer (« Navigation timeout 10000 ms »). Vérifier alors directement dans le studio `--live`, en cliquant sur la barre de temps.
- Chrome affiche un bandeau « Claude a démarré le débogage » qui décale la page d'environ 72 px pendant le tournage. Mesurer où commence la page avant de la recadrer.
