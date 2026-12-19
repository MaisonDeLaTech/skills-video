# 05 · mrcreates.ai · « 17 video effects Claude can make » (CTA LIST) · LA GAGNANTE

Source : `Downloads\Instagram\M Rohmanudin ｜ AI & Content Strategist - Video by mrcreates.ai [DfgiBYTIUmV].mp4` · 24,9 s · analysé image par image (2 i/s) le 2026-11-14

## Stats (lues sur la grille du profil)
- **56 100 vues · 894 likes · 1 516 commentaires**
- Commentaires / vues = **2,7 %** · likes / vues = 1,6 %
- **Plus de commentaires que de likes (1,7 pour 1)**, et 4 à 10 fois plus de vues que toutes les autres. C'est la meilleure de toutes, en volume et en taux.

## Offre
- CTA : « Comment LIST and I'll send you the full list in your DMs. Don't forget to follow! »
- DM reçu (confirmé 2026-11-14) : « Hey! Thanks for commenting! Here are the 17 video effects you can create with Claude: 1. Orbit … 17. Glass Type. Save this list for your next video! 🚀 Want to create videos in the same style as mine? Click the link below to get started! 👇 » + bouton **« Get my skill · $27 »**.
- Donc : **ressource gratuite dans le texte du DM** (la liste, pas de lien) **+ upsell payant** (son skill MR Motion Reels à **27 $**) dans le bouton. Le gratuit tient la promesse, le bouton vend.
- La liste est exactement la vidéo : on la voit à l'écran, on la veut.
- Couverture : « **17** video effects Claude can make » (« 17 » encadré bleu), 3 cartes en éventail (effet doodle à couronne, couverture magazine « CLAUDE », fond violet), puces « 17 effects » et « 0 editing apps · all code ».

## Pourquoi elle a explosé (hypothèses)
1. **Rush d'une star mondiale** (créateur YouTube le plus connu) : arrêt du scroll immédiat.
2. **Titre = nombre + promesse** et la liste des 17 noms est **affichée en permanence** en haut : on voit d'emblée tout ce qu'on va avoir, on reste pour cocher.
3. **25 s, un effet par seconde environ**, zéro explication : on la revoit en boucle (boucle parfaite sur l'effet 01).
4. **Mot-clé trivial** (« LIST ») + ressource **= le contenu lui-même** : la décision de commenter coûte zéro.
5. Le CTA montre **le commentaire tapé, la liste envoyée, puis le bouton « Follow » cliqué** : il demande l'abonnement et le montre.

## Structure du script
| Bloc | Temps | Texte |
|---|---|---|
| Liste | 0-19,6 s | « Orbit, Couch Wall, UI World, Frame Break, Digital Zoom, Phone Mockup, Checklist, Headline Wall, Zoom Through Cut, Chart Grow, Pull-back Reveal, Green Screen, Paper Cut, Doodle Boil, Vertigo, Cover Story, Glass Type. » |
| CTA | 19,6-24,8 s | « Comment LIST and I'll send you the full list in your DMs. Don't forget to follow! » |

Pas de hook parlé, pas de problème, pas de solution : **le titre fixe fait tout le travail**. Format vitrine pur (comme la 02, mais en mieux).

## Mise en page fixe
- Fond blanc + grille.
- En haut : titre sur 2 lignes « **17** Video Effects » (17 en bleu) / « *Claude* You Can Create » (Claude en serif italique).
- Dessous : **la liste des 17 en 2 colonnes** (01-09 / 10-17), numéros monospace gris, noms gris. **L'effet en cours est encadré bleu** (sélection), les effets passés prennent une **coche ✓** verte. C'est la barre de progression.
- Au centre : **une carte vidéo verticale** (≈ 55 % de la largeur), coins arrondis, ombre, pastille « 01/17 » en haut à gauche, **pilule bleue avec le nom de l'effet** en bas au centre (à cheval sur le bord).
- Tête dessinée dans son rond en bas à droite de la carte, fixe.

## Les 17 effets, image par image (le rush tourne en continu dessous)
| # | Nom | Ce qu'on voit | Comment le refaire (HyperFrames) |
|---|---|---|---|
| 01 | Orbit | carte légèrement inclinée, **logos Instagram et Claude qui tournent autour** sur une ellipse pointillée bleue (passent devant / derrière) | 2 logos sur un chemin elliptique, `z-index` qui change selon l'angle |
| 02 | Couch wall | le fond derrière la personne (détourée) devient **un mur crème avec des cadres** (images bleue, verte, rouge, violette) qui apparaissent un à un | personne détourée en PNG/vidéo alpha devant un décor HTML |
| 03 | UI world | la vidéo rétrécit et **devient une vignette dans une interface Claude** (barre latérale, « Drop files here »), puis « clip_001.mp4 ✓ » et un champ « make i… » qui se tape | carte → scale down dans un faux UI |
| 04 | Frame break | la personne **sort du cadre** (sa tête et son bras débordent au-dessus de la carte), petites lignes d'impact | 2 calques : vidéo dans le cadre + vidéo détourée par-dessus avec masque qui s'agrandit |
| 05 | Digital zoom | **viseur caméra** : coins de cadre, « REC », carré jaune de mise au point sur le visage, zoom 1.6× → 2.3× affiché | `scale` + `transform-origin` sur le visage, chiffre qui roule |
| 06 | Phone mock-up | la vidéo **entre dans un iPhone** posé sur fond bleu pâle, interface reel (cœur, commentaires, « @mrcreates.ai · Follow »), le cœur se remplit en rouge | gabarit iPhone en CSS, vidéo dedans |
| 07 | Checklist | **carte noire translucide** par-dessus : « ALL YOU NEED TO DO · 2 of 3 » : Drop your clips / Pick a style / Hit render, cases qui se cochent (vert + barré), barre verte | carte avec flou d'arrière-plan |
| 08 | Headline wall | fond = **mur de coupures de presse** épinglées (« CLAUDE EDITS EVERYTHING », « NO WAY. », « 17 EFFECTS. ZERO EDITORS. »), punaises rouges | décor de papiers inclinés derrière la personne détourée |
| 09 | Zoom-through cut | **zoom flou dans la carte**, passage par un écran crème « **CUT** » bleu énorme, ressortie sur le plan suivant | zoom + flou + carte texte intermédiaire |
| 10 | Chart grow | carte « 100 » puis **graphique de vues « 1.1M »** qui pousse (barres bleues + courbe) en bas de la vidéo | barres `scaleY` + `stroke-dashoffset` |
| 11 | Pull-back reveal | la caméra **recule** : la vidéo était dans **un éditeur « Motion Studio · effects.jsx »**, avec timeline (pistes Video bleue, Captions orange, Music verte), bouton « ▶ Rendering… » | scale down de la vidéo dans un faux éditeur |
| 12 | Green screen | **fond vert** qui se dessine en diagonale derrière la personne, étiquette « ●REC » | wipe diagonal derrière le calque détouré |
| 13 | Paper cut | personne **découpée façon papier** (contour blanc épais, ombre portée) sur fond kraft beige, bouts de scotch jaune | contour (`drop-shadow` multiples) sur le détourage |
| 14 | Doodle boil | fond gris, personne en N&B contourée, **gribouillis jaunes et blancs animés** (couronne, cœur, étoile, flèche, « yeah! ») qui tremblent | SVG dessinés à la main, 3 variantes qui alternent à 8 i/s (effet « boil ») |
| 15 | Vertigo | **effet dolly zoom** : fond = couloir en perspective bleu (lignes de fuite) qui se resserre pendant que la personne garde sa taille | fond `scale` inverse de la personne |
| 16 | Cover story | **couverture de magazine** : titre « CLAUDE » rouge serif derrière la tête, « ISSUE 17 · $0 », « 17 » rouge, bandeau « NO EDITOR NEEDED », code-barres | gabarit magazine, titre derrière, personne devant |
| 17 | Glass type | fond **dégradé bleu → rose**, grand texte « Claude… » **en verre dépoli** (flou + reflet) derrière la personne | `backdrop-filter` sur texte, dégradé |

Transitions entre effets : coupe sèche synchronisée sur le nom dit ; parfois **flou + fondu** (frame break → digital zoom, headline wall → zoom-through cut, green screen → paper cut).

## CTA (19,6-24,9 s), image par image
- La liste et la vidéo disparaissent, **la tête dessinée monte au centre** sous le titre (grande, dans son rond).
- Sous-titre unique sous la tête, mot par mot (« Comment "LIST" and I'll send you the full list in your DMs. Don't forget to follow! », « follow! » encadré bleu en serif italique).
- **Carte « ✳ 17 Video Effects · FULL LIST »** : les 17 lignes se remplissent une par une avec une coche verte (= la ressource qu'on va recevoir).
- En bas, champ Instagram « Add a comment… » : « L » se tape, puis **« ✓ "LIST" sent »**.
- La ligne devient un **DM reçu** : « mrcreates.ai · sent you the full list 📩 · 17 effects ».
- Sur « follow » : mini-carte profil « @mrcreates.ai · 17,7K followers · **Follow** » (bouton bleu) → clic → « ✓ Following ».
- Coupe sur l'effet 01 (Orbit) : **boucle**.

## Couteau suisse : à reprendre
1. **Gabarit « vitrine liste »** : titre fixe + liste en 2 colonnes qui se coche + carte vidéo + pilule du nom. C'est le format qui a le mieux marché.
2. Les 17 effets eux-mêmes comme **bibliothèque** : chacun peut devenir un bloc réutilisable sur le rush face caméra de Zaki (il faut un détourage : rembg / MediaPipe en local).
3. **Carte « FULL LIST » qui se remplit** = montrer la ressource avant de la donner.
4. **Champ commentaire → « sent » → DM reçu → Follow → Following** : CTA complet en 5 s.

## À reprendre dans le skill (candidats)
- Nouveau format **« vitrine N en N s »** (le plus rentable de la série).
- Sujet : **ce que Claude sait faire en code** (montage, effets), qui sert aussi de démo de l'offre de Zaki.
- Ressource du CTA = **la liste / le pack de ce qu'on vient de voir**.
- Toujours **demander l'abonnement dans le CTA** et le montrer (bouton cliqué).
