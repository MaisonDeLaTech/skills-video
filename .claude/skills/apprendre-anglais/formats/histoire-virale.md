# Format 4 : Histoire virale (persos 3D qui parlent, histoire en épisodes)

Ancien nom : Duo Veo (renommé le 2026-12-06).

**Le format, en une ligne** : une histoire courte et émotionnelle jouée par des persos 3D Pixar (objets, fruits, animaux du quotidien). Une scène = un clip Veo de 8 s avec les voix d'origine. Anglais simple, sous-titres, quiz sur un mot de l'histoire, puis « PART 2 ».

Deux modèles validés :
- **Modèle A, histoire virale** (le modèle à suivre par défaut pour toute création de vidéo virale) : `videos/refaire-7-fruit-story/` (« The Log Who Carved Himself, Part 1 », 80,7 s). Remake anglais du TikTok Fruithistoire « Épisode 1 » (13,7 M vues). Détail plus bas.
- **Modèle B, duo questions-réponses** : `videos/future-do-nothing/` (« The Future If We Do Nothing, Part 1 », 64,2 s). Deux persos (le présent « 2026 » et le futur « 2150 », têtes en globe) visitent des lieux du quotidien, question simple, chute choc chiffrée sur un panneau. Mécanique d'un TikTok viral (@la_france_story, 197 000 vues).

Quand Zaki demande « une vidéo virale », « une histoire », sans plus : partir du modèle A et de sa structure.

## Modèle A : The Log Who Carved Himself (#7)

### Le type d'histoire
**L'underdog humilié qui se transforme et retourne la situation.** Un perso moqué pour son physique, une humiliation qui monte de scène en scène, une décision, une transformation spectaculaire, puis le retour où les moqueurs se figent. Fin sur une réplique retournée et « PART 2 ».

Pourquoi ça marche (13,7 M vues) :
- **Tout le monde a été moqué un jour** : on s'identifie au héros dès la 1re scène.
- **L'injustice s'accumule** : chaque scène ajoute une humiliation, on veut la revanche.
- **La transformation est visuelle** : avant gros et mal habillé, après musclé et sûr de lui. Pas besoin du son pour comprendre.
- **Le retour est une vengeance propre** : il ne frappe personne, il renvoie leurs mots.
- **La boucle** : la fille qui l'a rejeté revient, il lui renvoie sa propre phrase. On veut la suite.
- **Persos objets** : un tronc, une tasse, un requin. Absurde et mignon, donc partageable, et le jeu de mots vient de la matière (un tronc creux = « hollow »).

### Les persos et leur rôle
| Perso | Rôle | Look | Voix fixe |
|---|---|---|---|
| LOG (tronc) | héros | ado tronc d'arbre gros (corps en tonneau, gros ventre rond), sweat beige taché trop petit, jean troué, lacet défait | soft, slightly husky teenage boy |
| SHARK (requin) | le harceleur | requin bleu, veste de lycée | loud, deep, mocking teenage boy |
| ORCA (orque) | le complice qui filme | orque, survêtement, chaîne en or | nasal, giggly teenage boy |
| CUP (tasse) | la fille qui le rejette | fille tasse, tête en latte art | sweet, clear teenage girl |
| DAD (père mousse) | la famille qui l'écrase aussi | père en écorce couverte de mousse | very deep, rough, rumbling man |
| Frère | le modèle comparé | frère mince et grand | (muet) |

Règle tirée de là : **un héros, un harceleur, un complice, un intérêt amoureux, un parent**. Chacun a une couleur de sous-titre (`color` dans `plan.json`).

### La structure, scène par scène (11 clips, ~80 s)
| # | Temps | Étape | Lieu | Réplique clé |
|---|---|---|---|---|
| S1 | 0-8 s | **Hook** : le héros seul, la colère, la décision en germe | garage | « Why am I so fat? I don't want to be fat anymore! » |
| S2 | 8-16 s | Humiliation 1 : en public | cantine | « He sounds like a drum! Tung! Tung! Tung! » |
| S3 | 16-24 s | Humiliation 2 : le corps qui ne suit pas | gymnase | « He doesn't run. He rolls! » |
| S4 | 24-31 s | Humiliation 3 : le rejet amoureux | parc | « With a barrel? Seriously? No way! » |
| S5 | 31-39 s | Humiliation 4 : même la famille | dîner | « Look at your brother. He is lean. You are just a big ball. » |
| S6 | 39-47 s | Le fond : la honte devient virale | chambre | « Fifty thousand views… Even my dad is ashamed of me. » |
| S7 | 47-55 s | **Le déclic** : l'idée | atelier | « The muscle is already inside. I just need to remove the rest. » |
| S8 | 55-63 s | La transformation, en ombre (on ne montre pas tout) | ombre | « With my own hands… nobody will laugh anymore. » |
| S9 | 63-69 s | **La révélation** devant le miroir | miroir | « Wow! Is that me?! » |
| S10 | 69-77 s | Le retour : le harceleur figé, la réplique renvoyée | couloir | « Is that the ball?! » / « Hey… you sound hollow too. » |
| S11 | 77-85 s | **La boucle** : la fille revient, il lui renvoie sa phrase | couloir | « Do you want to go to the dance with me? » / « With a cup? Seriously? » |
| Quiz | 6 s | « What does HOLLOW mean? » A empty inside / B very strong / C very loud | | |
| Carton | | PART 2 | | |

Les détails qui font la différence :
- **Une humiliation par scène, jamais deux** : chacune vise un autre terrain (public, sport, amour, famille, internet).
- **Le téléphone qui filme** (l'orque) : la honte sort de l'école, « 50K views ». Ça rend la revanche nécessaire.
- **Les répliques du début reviennent à la fin** : « ball » (S5 → S10), « Seriously? » (S4 → S11), « drum / creux » (S2 → « hollow » en S10). Écrire la fin d'abord, puis placer les mots qu'elle renverra.
- **Le mot du quiz sort de la chute** (« hollow »), pas d'une liste : on le retient parce qu'il a fait rire.
- **La transformation en ombre** : moins de risque de refus Veo, et plus de suspense.
- **Le héros ne devient pas méchant** : il répond calmement, il ne frappe pas.

### Pour créer une nouvelle histoire virale sur ce modèle
1. Choisir le héros-objet et son « défaut » lié à sa matière (tronc = gros et creux, citron = acide, ballon = dégonflé…). Le défaut donne le jeu de mots de la fin.
2. Écrire **la chute et la boucle d'abord** (S10-S11), puis remonter : chaque humiliation plante un mot que la fin renverra.
3. Garder l'échelle : hook, 4 à 5 humiliations sur des terrains différents, le fond, le déclic, la transformation, la révélation, le retour, la boucle.
4. Choisir le mot du quiz dans la chute.
5. Finir sur « PART 2 » avec une question ouverte (ici : que va faire la tasse ?).

Un remake d'une vidéo virale garde **la même histoire plan par plan**, seule la langue change, avec nos propres images (retour de Zaki sur le #7 : une histoire « réinventée » a été refusée).

## Ce qui est figé
- **Persos** : fiche personnage d'abord (dans Flow, en ingrédient), puis décrits visuellement dans chaque prompt, jamais par un prénom. Bloc perso identique d'une scène à l'autre.
- **Voix** : celles du clip Veo, jamais ElevenLabs par-dessus. Chaque réplique exacte entre guillemets dans le prompt.
- **Voix décrite dans chaque prompt** : Veo change la voix d'un perso d'une génération à l'autre. Chaque fiche perso fixe une description de voix (âge, timbre, hauteur, accent, ex. « a soft, slightly husky teenage boy voice, about sixteen, medium pitch, American accent »). Chaque prompt Veo commence par une ligne `Voices:` qui la reprend **mot pour mot** pour tous les persos présents, même ceux qui se taisent, puis la rappelle à chaque réplique (« in his soft, slightly husky teenage boy voice, shy: "…" »). L'émotion s'ajoute après, la description ne change jamais. Tableau « Voix fixes » dans le doc des prompts.
- **Deux persos qui parlent** : format « Dialogue scene, clear turn-taking. First, ONLY <A> speaks, in a <voix>: "…". <B> keeps his mouth closed. Then ONLY <B> speaks… ». Sinon Veo fait tout dire au même perso.
- **Panneaux chiffrés** dans l'image de départ quand l'histoire s'y prête (« COFFEE €12 », « 50K VIEWS »), pour que la chute se lise même sans le son.
- **Anglais simple** : présent surtout, phrases courtes, chiffres prononcés en toutes lettres.
- **Sous-titres** : 2 à 4 mots, mot clé surligné en jaune. Pas de traduction.
- **Intro avatar** (2,4 s) : l'avatar Learn English (`videos/say-it-right/02-voice/assets/avatar.png`) + voix Liam « Learn English through a story! » (`tools/serie_ia/voix_liam.py`), texte « LEARN ENGLISH / through a story ». Option `intro` du plan.json (validé le 2026-12-06).
- **Récap « Do you remember? »** après la dernière scène : les mots importants vus, le mot d'abord puis son sens en anglais simple 1 s après (façon quiz). Jamais le mot du quiz final, sinon la réponse est donnée. Option `recap` du plan.json.
- **Quiz de fin** (6 s) : « What does <MOT> mean? » + A/B/C + « Comment A, B or C 👇 » + barre de temps. Puis carton « PART 2 ».
- **Durée** : 8 à 11 clips + quiz + carton, 64 à 85 s, donc au-dessus de la minute.

## Étapes
1. **Script** : 8 à 11 scènes de 8 s (1 à 4 répliques chacune), vocabulaire du quotidien. Le montrer à Zaki **une fois**.
2. **Prompts Flow** dans un Claude Doc : méthode, fiches perso + tableau « Voix fixes », puis pour chaque scène l'image de départ et le prompt Veo à tour de parole (modèles : docs « The Log Who Carved Himself, Part 1 — Prompts Flow » et « The Future If We Do Nothing — Prompts Flow »).
3. **Génération** : Zaki génère dans son Flow, ou je pilote Flow dans son Chrome s'il le demande (voir « Leçons Flow »). Je vérifie les fiches : même style pour tous les persos, look lisible.
4. **Ranger** les clips dans `videos/<slug>/clips/s1.mp4…` et écrire `plan.json` (modèle : `videos/refaire-7-fruit-story/plan.json`). Champs utiles : `characters` (look, voice, color), `lines` (who, text, key), `trim` [début, fin] par scène, `cliff`, `key_color`, `quiz` {q, options, cta, dur}, `end_card`, `end_sub`.
5. **Vérifier les clips** : `python tools/serie_ia/verify_clips.py videos/<slug>`. Un clip KO est souvent un clip mal nommé : comparer « entendu » aux autres scènes avant de conclure. Un clip vraiment raté se montre à Zaki, sans le régénérer d'office.
6. **Monter** : `python tools/serie_ia/build_serie.py videos/<slug>` (coupes sur la parole, fondus de 0,3 s, sous-titres du script, quiz). Contrôle sur planche (`npx hyperframes snapshot`).
7. **Aperçu** : `python tools/herk_motion/review_studio.py videos/<slug>/hf --live --port <N>`, lien à Zaki dans son Chrome. Si le port est pris, en prendre un autre (3060, 3070…).
8. **Rendu après son OK** :
   ```
   cd videos/<slug>/hf
   npx hyperframes render -o renders/<slug>.mp4 --workers 2 --low-memory-mode --protocol-timeout 900000 --sdr --quiet
   ```
9. **Livraison** (avec `--categorie "Anglais/Apprendre"` pour une histoire qui enseigne des mots, `"Anglais/Drama"` pour une histoire émotionnelle type Log) : `python tools/livraison_drive.py envoi --slug <slug> --video <mp4> --publication <fiche.md> [--refaire N]`.

## Leçons Flow (tirées du #7)
- Images en **Nano Banana Pro** (0 crédit). Vidéos en Omni 1.1 Flash 360p (6 crédits le clip de 8 s, 9:16), **retiré le 7 décembre** : choisir le modèle vidéo équivalent la prochaine fois et noter son coût ici.
- **Formats** : fiches perso en 16:9, images de scène en 9:16. Refs ajoutées par la recherche du sélecteur (cliquer +, attendre, cliquer dans la case de recherche avant de taper, sinon le texte part dans le prompt). La recherche cache les refs déjà jointes.
- **Hook avec transformation** : Frames to Video (image Début + image Fin).
- **Refus de contenu** : pas de couteau contre le corps ni de geste d'automutilation. « sculpts his own wooden body like a wood sculptor shaping a statue » passe. Un perso « skinny » peut être refusé : « slim, tall young cartoon character ».
- **Perso gros** : « body shaped like a big round barrel, enormous round belly », vêtements trop petits et tachés, jean troué, lacet défait (« un peu mal habillé », demande de Zaki).
- **Téléchargement** : un clip à la fois, clic droit > Télécharger > 720p Améliorée (upscale). Ne **jamais recharger** la page pendant un upscale : ils sont annulés. Un clip bloqué à 99 % disparaît au rechargement : le régénérer.
- **Fichiers** : renommer chaque téléchargement en `sN.mp4` tout de suite, les doublons arrivent vite.

## Leçons Flow (alien-first-day, 2026-12-06)
- **Compte « Z »** utilisé. Omni 1.1 Flash 360p 8 s 9:16 encore dispo (6 crédits). Omni 1.2 Flash annoncé, pas testé.
- **Crédits** : 8 clips (48 crédits) ont vidé le compte. Le 9e envoi affiche « Pas assez de crédits ». Avec 0 crédit, le téléchargement 720p Améliorée est verrouillé : seulement 360p.
- **Images de scène** : les refs jointes partent après chaque envoi. Par scène : + → cliquer dans la recherche → « character sheet » → fiche fillette → Ajouter, puis pareil pour l'alien (la recherche cache la fiche déjà jointe).
- **Vidéo depuis image** : réglages Vidéo → onglet « Images » (pas Ingrédients) → case Début. Dans le sélecteur, chaque image utilisée remonte en haut : la scène suivante est toujours la dernière de la liste.
- **Piège** : au 1er clip, la case Fin s'est remplie toute seule avec une fiche perso. Vérifier que Fin est vide avant d'envoyer (survol + clic au centre pour la vider).

## Montage (tiré du #7)
- **Garder les réactions, pas seulement la parole** : la coupe auto sur la parole a coupé les moqueries de S2, la chute de S3 et la fille qui marche vers le requin en S4 (retour de Zaki). Mettre `trim` sur le clip presque entier ([0, 7.85]) dès qu'une action suit la réplique.
- Couper le début d'un clip seulement s'il est mort (S4 [0.3, …], S9 [0.6, 6.5]).

## Fichiers du modèle A
- Projet : `videos/refaire-7-fruit-story/` (`plan.json`, `clips/`, `hf/`, planches `snaps/`, `snaps2/`, `planche_clips.jpg`).
- Rendu : `hf/renders/refaire-7-log-part-1.mp4`, fiche publication `hf/renders/refaire-7-log-part-1-publication.md`.
- Analyse de l'original : `.tmp/viral/refaire-7-fruit-story/` (régénérable).
- Prompts : Claude Doc « The Log Who Carved Himself, Part 1 — Prompts Flow » (id AwGXwUvHNUVpE4QvkFbvf4).
- Drive : (lien Drive retiré)

## À développer
- Le quiz et le carton de fin sont muets : tester un petit son de compte à rebours.
- Écrire la Part 2 et la Part 3 du Log pour faire une vraie série.
- Tester une 2e histoire virale originale (pas un remake) avec la même structure.
