# Playbook 3 : catalogue des animations (toutes celles des 22 reels)

Code : `tools/short_bleu/blocks/blocks.js` (+ `blocks.css`). Démo vidéo de chaque bloc : `python tools/short_bleu/blocks/build_gallery.py` → projet `herk-edit-kit/video-projects/short-bleu-blocs` (32 scènes de 3,5 s, aperçu avec review_studio ; les scènes 26-31 utilisent les rushs de test de `skills-video/.tmp/short_bleu_rush/`, sinon un place-holder « RUSH »).
Appel : `MB.<bloc>(hôte, temps_du_mot, {options})`. Tous les blocs acceptent `out:<temps>` (disparition). Les temps viennent de `transcript.json` : **chaque animation tombe sur le mot dit**.
Colonne « Vu dans » = numéro de la fiche d'analyse (`../analyses/NN-…`).

## 0. La grammaire commune (à respecter partout)
- Fond blanc + grille 72 px, **un seul accent bleu** `#2F66F0`. Fond nuit (`MB.night`) pour la relance, le secret ou le CTA.
- **Une idée = un titre 2 lignes** (`MB.title` : sans noir + serif italique bleu souligné) + **un visuel** au centre.
- Mots clés des sous-titres : `*mot` (serif encadré bleu, style sélection) ou `!mot` (gras).
- **La tête = le curseur** : elle clique, traîne, coche (`MB.cursor` avec `img:'assets/head.png'`), et voyage entre les blocs (`MB.travel`).
- **Une barre de progression** liée au sujet (section 7), du début à la fin.
- **Un chiffre animé par phrase** quand c'est possible.
- Fin : mot-clé → ressource montrée → profil Abonné (+1) → boucle sur l'image d'ouverture.

## 1. Accroche / douleur
| Animation | Vu dans | Bloc |
|---|---|---|
| Titre « Tout le monde fait X » + compteur en direct | 16, réf | `title` + `pill` + `counter` |
| Chaîne + « enfermé derrière une formation » barré | 16 | `title` + `strike` (+ emoji 🔗 ou `stamp`) |
| Prix d'une formation barré → GRATUIT | réf, 06 | `priceFree` |
| Coût qui grimpe dans une carte noire, puis bascule bleu et retombe | 04 | `cost` (option `flip`) |
| Chrono « montage à la main » qui s'emballe (heures) | 08, 15 | `clock` ou `counter` fmt `hms` |
| Mot géant qui se transforme HEURES → MINUTES | 20 | `morph` |
| Hashtags qui flottent, se barrent et tombent | 13 | `tags` + `strike` + `tl.to(...,{y:900,rotation})` |
| Likes qui montent, « abonnés +0 » figé | 11 | `counter` + `pill cls:'red'` |
| Points qui fuient par le bas d'un téléphone (« ton profil fuit ») | 11 | `phone` + `crowd` petit + tween y |
| Avatar générique → « Pas besoin. » + pilules Visage / Caméra / Studio barrées | 12 | `win` + `morph` + `strike` |
| Étiquettes de dépenses rouges autour d'une idée + tampon « ATTENDS. TESTE. » | 07 | `tags cls:'red'` + `stamp` |
| Calendrier où une vidéo saute de jour en jour (« publier chaque jour ») | 17 | `calendar` |
| Grille de vidéos identiques + tampon « PAREIL » | 09, 15 | `mk` grille de `.tile` + `stamp` |
| Champ vide « Fais quelque chose… » (la page blanche) | 21 | `win` + `type` |
| Calendrier 13 → 14 « Demain » + profil vide 0/0/0 | 01 | `follow` (from 0) + `morph` |

## 2. Preuve / chiffres
| Animation | Vu dans | Bloc |
|---|---|---|
| Compteur de vues / abonnés / étoiles qui monte | 03, 05, 07, 09 | `counter` (fmt `k` / `m`) |
| Compteur à rouleaux (machine à sous) pour les grands nombres | 04 | `roller` |
| Courbe d'abonnés qui passe une ligne objectif (pastille ✓) + « +10K en 7 jours » | 09, 01 | `curve` + `pill` |
| Graphique en barres qui pousse | 05 | `chart` |
| Barres qui brûlent (argent perdu) vs barres intactes « 0 € dépensé » | 07 | `chart` (`burn`) ×2 |
| Jauge qui chute en rouge (portée 92 → 4 %) | 13 | `gauge` |
| Carte repo GitHub + étoiles qui roulent + « MIT · gratuit » | 07, 04, 18 | `win` + `counter` + `pill` |
| Grille de profil Insta + zoom dans un reel + compteur de vues | 03 | `mk` grille + `tl.to(scale)` + `counter` |
| Bio encadrée + logo qui poppe (révéler l'outil) | 03 | `select` + `pill` |
| La fenêtre « projet en cours » montre la vidéo elle-même (méta) | 17, 12 | `win` (html = mini-capture) + `bar` |
| Ses propres anciens reels comme exemples + barre « typique vs exception » | 22 | `mk` cartes + `bar` ×2 |
| Notes colorées posées sur chaque post (7,9 / 4,1) | 11 | `scores` |

## 3. Outil / interface
| Animation | Vu dans | Bloc |
|---|---|---|
| Fenêtre d'appli (Claude, site, Chrome Web Store) | 03, 09, 11, 16 | `win` |
| Prompt tapé sur la voix + réponse en streaming + « Réflexion… » | 03, 06, 10 | `type` + `stream` |
| Passage surligné jaune qui suit la voix dans un long texte | 03, 21 | `highlight` (+ tween y pour défiler) |
| Terminal : commande tapée + « ✓ en route » vert | 04 | `term` |
| Téléchargement d'appli (pilule + barre + ✓) | 09, 16 | `download` |
| Choix d'un dossier + sous-dossiers reliés par des courbes | 16, réf | `tree` (petit) ou `mk` dossiers |
| Liste d'outils avec logos dont les spinners deviennent des coches | 09 | `checklist` |
| Carte de génération : % + sous-tâches cochées → résultat | 03, 06, 08 | `generate` |
| iPhone avec écrans qui s'enchaînent + pilule d'étape + rond de tap | 06 | `phone` + `cursor` + `pill` |
| Écran d'autorisation « Autoriser » → « Connecté » | 06 | `phone` (2 écrans) |
| Galerie Récents → feuille de partage → Claude | 15 | `phone` + `cursor` |
| Dictée vocale (Écoute… + onde) | 15 | `win` + `wave` |
| Enregistreur REC + onde vs carte ElevenLabs « ou » | 09 | `win` ×2 + `wave` |
| Script → voix (texte tapé, flèche, onde) | 12 | `type` + `wave` |
| Fichiers qui tombent dans un outil → interface de montage (calques + timeline 3 pistes + Assemblage → Lecture) | 12, 16 | `fileDrop` + `win` + `bar` ×3 |
| Pistes vidéo / musique avec un trou « blanc » qui se ferme | 16 | `mk` blocs + `tl.to(width)` |
| Cadre de sélection qui grossit (« fais l'accroche plus grande ») | 16, 08 | `select` + `tl.to(scale)` |
| Timeline de scènes colorées + alerte orange + bloc qui rétrécit | 08 | `mk` + `pill` + `tl.to(width)` |
| Formulaire avant → après (référence → ton sujet ✓) | 18, 21, 12 | `form` |
| Filtres-pilules qui s'allument sur chaque catégorie dite | 21, 10 | `tags` + `tl.to(backgroundColor)` |
| Copier → « Copié ✓ » → « Prompt joint ✓ » dans Claude | 10 | `pill` + `morph` |
| Fichier glissé dans une zone « Dépose ici » → « attaché ✓ » | 09, 12 | `fileDrop` |
| Onglets-cartes : on attrape un onglet et on le dépose dans Claude | 14 | `drag` |
| Interrupteur gris → bleu | 01, 03, 06, 13 | `toggle` |
| Écrans de réglages Instagram reproduits + chemin exact cliqué | 13 | `win` / `phone` + `cursor` |
| Page web dont les lignes se surlignent → carte JSON | 14 | `win` + `highlight` + `morph` |
| Bloc « FAIS-LE BOUGER » + courbe de keyframes qui se dessine | 10, 14 | `win` + `curve` (sans objectif) |
| Résultats qui tombent, un est traîné vers une carte réponse | 14 | `tags` + `drag` |

## 4. Mécanisme / explication
| Animation | Vu dans | Bloc |
|---|---|---|
| Arbre : logo central → N outils (courbes qui se tracent) | 14, 16, 04 | `tree` |
| Paquets « req 1, req 2 » qui descendent une branche | 04 | `tree` (`packets`) |
| Erreur 429 / LIMITE en rouge + bascule vers le nœud suivant | 04 | `stamp` petit + 2e `packets` |
| Chaîne de pilules agent → maillon → cerveau, remplacement d'une pilule | 04 | `pill` ×3 + `drag` |
| Chaîne de 3 tuiles reliées (Trouver → Placer → Vérifier) | 20 | `tree` horizontal ou `mk` + `strike` |
| Étoile d'outils autour d'un rond chiffré « 5 » | 16 | `tree` avec `root` = rond |
| Blocs 3D qui s'empilent (framework en couches) | 19 | `stack` |
| 3 icônes (sujet / lumière / couleur) → une vignette | 19 | `tree` inversé ou `mk` + courbes |
| Cartes de travers (incohérent) → alignées cochées (cohérent) | 19 | `fan` puis `tl.to(rotation:0)` + `checklist` |
| Mouvements de caméra avec mini-vignettes qui jouent | 19 | `mk` + `tl.to(scale/rotation)` |
| Loupe qui passe sur des cartes + pastilles « ! » | 19 | `cursor` (img loupe) + `tags` |
| Cartes qui se retournent (régénération) | 19 | `flip` |
| Comité de 3 avatars qui votent POUR / SOUS CONDITION / CONTRE | 07 | `tags` + `stamp` |
| Foule de 100 bonshommes → tri en ACHÈTE (vert) / PASSE (gris) | 07 | `crowd` (`split`) |
| Fiches persona qui s'ouvrent (prénom, métier, revenu, citation) | 07 | `win` petites + `travel` |
| Calculatrice dont l'écran monte en % | 07 | `win` + `counter` |
| Tampons PROFITABLE / PAS ENCORE sur 2 plans | 07 | `stamp` |
| Fantômes en pointillés « SIMULÉ » | 07 | `crowd` + `stamp cls bleu` |
| Carte HOOK / HISTOIRE / CHUTE (3 bandes) | 18, 22 | `mk` 3 bandes |
| Mots reliés aux pistes (sous-titres / b-roll / effets) qui suivent | 18 | `mk` + `tree` |
| Grille 2×2 de cartes-usages qui se cochent | 22 | `checklist` ×4 ou `mk` |
| Compteur dans une pilule (5 → 13 skills) | 22 | `pill` + `counter` |
| Mots-qualités qui apparaissent un à un (Cohérent. Naturel. Voulu.) | 19 | `title` / `pill` successifs |

## 5. Relance / limite / objection
| Animation | Vu dans | Bloc |
|---|---|---|
| Carte verrouillée (flou + cadenas + « la plupart sautent ça ») | 09 | `lock` (`unlock`) |
| Passage fond nuit + tuiles éteintes « ceux que tout le monde rate » | 13, 04 | `night` + `toggles` |
| Plan noir « Et non. ~~IA bâclée~~ » | 17 | `night` + `title` + `strike` |
| Tampon circulaire rouge « PAS LE VRAI » + logo barré | 04 | `circleText color rouge` + `strike` |
| Pilule oui / pilule barrée (projets perso ✓ / clients ✗) | 04 | `pill` ×2 + `strike` |
| « GRATUIT. » géant + carte des coûts annexes | 18 | `bigWord` + `checklist` |
| Chiffre géant de la limite (78) + flèche vers la solution | 20 | `roller` / `bigWord` + `pill` |
| Pop-up « Revenir au montage manuel ? » → Garder | 15 | `choice` |

## 6. CTA / fin
| Animation | Vu dans | Bloc |
|---|---|---|
| Champ commentaire : mot tapé → « ✓ MOT envoyé » | 03, 05, 11 | `comment` |
| Touches de clavier du mot-clé qui s'enfoncent | 15 | `keys` |
| Mot-clé géant souligné + « Reçois les 3 prompts » | 16, 20 | `bigWord` |
| Bulle de commentaire « ✳ CLAUDE » + 3 feuilles nommées | 17 | `bigWord` + `sheets` |
| Carte « LA LISTE COMPLÈTE » qui se remplit | 05 | `checklist` |
| Notification DM « t'a envoyé le guide » | 09, 15 | `dm` |
| Carte profil : clic S'abonner → Abonné, compteur +1, étincelles | 05, 09, 13 | `follow` |
| @ écrit en grand, encadré en sélection | 09, 13 | `bigWord` + `select` |
| Teaser « La prochaine fois : … » | 16 | `pill` |
| Boucle : dernière image = première | tous | re-jouer le 1er bloc à T-0,5 |

## 7. Barres de progression (une par vidéo, liée au sujet)
| Forme | Vu dans | Bloc |
|---|---|---|
| Timeline verticale à gauche + tête repère (gabarit Monteur IA) | réf | `template.html` |
| Stepper horizontal à N ronds | 01, 03, 12 | `stepper` |
| Segments façon stories | 10, 14 | `segments` |
| Interrupteurs 1/6 | 13 | `toggles` |
| Onglets verbes 01 TROUVER · 02 PLACER · 03 VÉRIFIER | 20 | `tabs` |
| Pagination « 01 / 08 » + rubrique | 18, 21, 22 | `chapter` (`right`) + `pager` |
| Chrono qui décompte (« donne-moi 30 s ») | 08, 09 | `ring` |
| Liste vitrine qui se coche (2 colonnes) | 05, 02 | `vitrine` |

## 8. Transitions
| Animation | Vu dans | Bloc |
|---|---|---|
| Défilement vertical flou entre étapes | réf | `scene()` du gabarit |
| Damier bleu qui couvre / découvre | 04 | `wipe` |
| Boule noire 3D → fond nuit | 04, 07 | `ball` + `night` |
| Rayon de lumière qui balaie | 04 | `ray` |
| Zoom à travers une carte vers la suite | 05 | `zoomThrough` |
| Tête qui traverse avec 3 traits pointillés | 03, 04 | `travel` |
| Carte qui rétrécit et part en bas, tête qui suit | 03 | `tl.to(scale,x,y)` + `travel` |

## 9. Planche + caméra + vrais rushs (réf. rakan.builds « 4 styles de montage », ajouté le 2026-11-15)
Toute la vidéo posée sur **une seule planche**. Ce qui fait le style (mesuré image par image sur la référence) :
- **Passage de page** : la page tourne un peu (±5°) et recule légèrement au milieu du mouvement, flou de mouvement, puis la page suivante arrive. Les pages sont en serpent (dessous, droite, dessus, droite…).
- **La mascotte voyage SUR la planche** : elle part en retard (elle monte d'abord avec la page), puis file sur un fil courbe vers son nouveau coin (gauche ↔ droite en alternance). Le fil est tracé sur la planche et y reste : au recul final on voit tous les trajets.
- **Dans une page : zooms et dézooms** sur ce qui est dit (la vidéo, la timeline + le bouton cliqué), puis retour à la page entière, et une poussée lente le reste du temps.
- **Visuels grands** : le bloc principal prend presque toute la largeur. Les rushs face caméra jouent en **sprite** (pas de `<video>`) : `tools/short_bleu/make_clip_sprite.py`.
| Animation | Bloc |
|---|---|
| Planche géante + cadres-pages 1080×1920 | `world(ST,{w,h})` puis `frame(W,{x,y,dark})` ; les blocs se créent DANS le cadre |
| Caméra + mascotte : `const cam=MB.rig(W,{head:'#me',side:'left',start:{to:P0}})` | `rig` |
| Passage de page (rotation, recul, mascotte sur son fil) | `cam.go(t,{to:page,side:'right',rot:5,dip:.16,dur:1.15})` |
| Zoom sur un détail / dézoom | `cam.go(t,{to:élément,pad:30,dy,dur:.8})` puis `cam.go(t,{to:page})` |
| Poussée lente | `cam.go(t,{to:page,zoom:1.06,dur:3,ease:'sine.inOut',blur:false})` |
| Recul final sur toute la planche (récap, avec les fils) | `cam.fit(t,{pad:140,dy,dur:1.5})` |
| Viseur caméra : 4 coins + « ● CAM · CLAUDE » qui clignote + ligne mono « 4 STYLES · 1 CAMÉRA · 0 LOGICIEL » | `viewfinder` |
| En-tête de chapitre : tirets de progression + crédit de la source à gauche, pilule « 01 · UI WORLD » à droite | `chapPill({n,i,label,credit})` |
| Liste numérotée qui se construit (01 UI world…) | `numlist({items,at})` |
| Style 1 · UI World : rush dans un éditeur (fichiers, 3 pistes, tête de lecture, Render/Captions/Cut, clic Render) | `editorUI({clip,click})` + `cursor` visé avec `MB.pos(el,host)` |
| Style 2 · Phone mock-up : rush dans un téléphone qui s'incline, sous-titre lime, barre de lecture | `phoneClip({clip,caption})` |
| Style 3 · Frame break : la personne sort du cadre bleu et le casse | `frameBreak({clip,cutout,at})` (2 sprites : normal + `--cutout`) |
| Style 4 · Chart grow : rush + « +340 % » qui compte + barres, la dernière en accent | `chartClip({clip,to,vals})` |
| Plan choc plein écran sombre, mot souligné lime (« Zéro logiciel de montage ») | `punch({text:'[Zéro] logiciel de montage'})` |
| CTA « Écris / STYLE (bloc lime) / en commentaire » + pilule profil @ + Suivre → Abonné ✓ | `ctaWord({word,handle,click})` |
| Jouer un sprite de rush dans n'importe quel élément | `clip(sel,t0,t1,{src,cols,rows,n,fps})` |
**Piège** : ne jamais piloter la caméra ou un compteur avec `onUpdate` (muet quand le moteur saute en arrière : la tête restait figée à droite). Passer par `MB.tick` / `MB.drive`.
Sous-titres : `~mot` = surligné vert fluo (option `--lime` de `new_blocs_project.py`, + `--caps-bas`). Accent violet du style : `--accent violet`.

## 10. Encore hors code
Orbite de logos, fond vert, découpe papier, gribouillis, vertigo, couverture de magazine, texte en verre (vidéo 05). Le détourage existe maintenant (`make_clip_sprite.py --cutout`, via `npx hyperframes remove-background`, ~1,3 s/image en CPU) : ces effets sont faisables sur la même base.
