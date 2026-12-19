# Style « Metics Media - Build Your First AI Agent »

Source : `Downloads/YouTube/Build Your First AI Agent in 20 Minutes (No Coding) [rCkYVxOX-dI].mp4`
4K 16:9, 30 fps, 21 min 13 s. Analyse : 37 coupes détectées, 1 frame / 5 s sur toute la vidéo, 30 fps sur la transition, l'entrée de carte et le compteur.
Frames de référence dans ce dossier (01 à 09).

## Identité en une phrase
Motion design « SaaS premium » : fond blanc lavande très clair, cartes UI blanches en 3D légère, un seul accent bleu électrique, typo grotesque très grasse, et un volet diagonal bleu entre chaque séquence.

## Palette (valeurs mesurées)
- Bleu accent : `#0201E5` (pleins, gros chiffres, mot clé du titre, boutons, pastilles d'étape)
- Bleu UI doux : `#3B47F0` env. (bulles de chat utilisateur)
- Lavande : `#9C96EE` (bande du milieu du volet, lignes, labyrinthe, contours serveurs)
- Blanc lavande : `#EEECFA` (bande claire du volet, fond)
- Fond : `#F6F6FB` → blanc au centre, vignette radiale lavande, **sol en grille de points** en perspective dans le bas
- Texte : `#0B0B1A` (quasi noir)
- Vert succès : `#22B356` (check, « Online », prix baissé)
- Rouge erreur : `#E5484D` (croix, « No model », trial and error)
- Écrans réels : laissés tels quels (sombres ou clairs), aucun habillage

## Typographie
- **Titres** : grotesque très grasse, approches serrées (≈ -2 %), type Inter Display Black / Satoshi Black. Ligne 1 noire, ligne 2 **bleue et plus grosse** (« Your first » / « AI agent »).
- **Gros chiffres** : même famille, énormes, bleus (« 20+ », « 24 », « $22 »), légende en noir gras dessous.
- **Labels / surtitres** : mono, capitales, très espacées (≈ +20 %), bleu (« LET'S BUILD », « STEP 3 · CHAPTER 06 »). Mono aussi pour les horaires dans des pilules lavande (« daily 8:00 »).
- **Cartes de chapitre** : plein écran bleu `#0201E5`, surtitre mono blanc + titre **serif** blanc fin (« Connect an AI Model »). Seul endroit où il y a du serif.
- Texte d'UI : Inter Regular/Medium.

## Composants récurrents
1. **Carte titre sur face caméra** : carte blanche coins 24 px, ombre douce, posée à gauche sur la moitié du cadre. Icône robot dans un carré lavande + surtitre mono, titre 2 lignes, puis 2 pilules grises (« ⏱ 20 min », « </> No code »).
2. **Pilule check en haut à gauche** sur face caméra : « ✓ Beginners », puis « ✓ No experience » qui s'empile dessous.
3. **Nom** en bas à gauche : petite pilule blanche, nom en gras + sous-titre gris.
4. **Pilule URL** en bas au centre : blanche, texte noir gras (« meticsmedia.com/hermes-MEG »).
5. **Sticker prix** : badge bleu à bord dentelé, légèrement tourné, en haut à droite (« $15 »).
6. **Carte description YouTube** recréée en bas à gauche avec les liens cochés.
7. **Étapes numérotées** : pastille bleue ronde + chiffre blanc + halo bleu, titre noir à droite, carte blanche dessous avec icône en carré lavande.
8. **Cartes UI fictives** : fenêtre avec 3 points gris et titre centré, chat (bulle bleue à droite, grise à gauche), champ de saisie + bouton envoyer rond bleu, téléphone en mockup, serveurs empilés avec LED vertes, liste de jobs avec heure en mono et check vert.
9. **Logos de marques** en pilules blanches alignées (Hetzner, IONOS, …), vrais logos.
10. **Métaphores visuelles** : labyrinthe en traits lavande, chemin rouge (essai-erreur) puis bleu (agent), schéma de nœuds barré d'une croix rouge, lune et étoiles dans une carte « while you sleep ».

## Profondeur et caméra
- Tout est en **3D légère** : cartes inclinées (rotateY ≈ 8-15°, rotateX ≈ 5°), ombres portées lavande douces et larges.
- **Push-in lent permanent** (scale 1.00 → 1.05 sur la scène) : rien n'est jamais figé.
- Flou de profondeur sur les éléments au bord du cadre (haut et bas de la liste de jobs).
- Texture de fond très discrète : carte du monde en points gris clair (dans le corps de la vidéo).

## Animations (relevées au frame près, 30 fps)
- **Volet diagonal (signature)**, ≈ 16 frames / 0,53 s : 3 bandes à ≈ -12° montent du bas dans l'ordre blanc lavande → lavande → bleu (≈ 6 frames). Le bleu tient plein écran 2 frames, puis **redescend** et découvre la scène suivante par le haut avec le même angle (≈ 8 frames). Easing in-out marqué. Utilisé à **chaque** changement face caméra ↔ motion design.
- **Entrée de carte** : la carte arrive de la gauche avec un **gros flou de mouvement** et une rotation 3D (≈ 8 frames), petit rebond, puis se stabilise.
- **Révélation du texte** : chaque ligne monte à travers un **masque** (texte coupé en bas pendant qu'il monte), ≈ 6 frames par ligne. Ligne suivante ≈ 10 frames après. Le mot bleu arrive lettre par lettre en glissant. L'icône pop après le texte (scale 0 → 1 avec rebond), les pilules en dernier.
- **Compteur** : le chiffre change par paliers (2 → 7 → 18 → 20+) pendant que la liste à droite défile vers le haut avec flou de mouvement et que de nouvelles lignes s'empilent.
- **Liste / étapes** : défilement horizontal en carrousel 3D d'une étape à l'autre, transition par **whip** (flou horizontal fort, ≈ 6 frames).
- **Éléments d'UI vivants** : bouton « Deploy » cliqué par un curseur, puis devient « Online ✓ » vert ; chiffres barrés (€62 → €30 vert) ; ligne de connexion qui se dessine entre serveur et téléphone ; badges qui popent (« FREE » tourné, « 200+ »).
- **Croix d'erreur** : rond rouge plein avec ✕ blanc, pop avec rebond au centre de l'élément.

## Rythme et structure
- Intro 0:00-1:05 = **hook 100 % motion design**, quasi une coupe toutes les 3-8 s, alternance face caméra / scène animée, chaque alternance par volet bleu.
- Corps : face caméra plan large ou serré (alterne les deux) + **captures d'écran réelles plein écran** pour les démos + scènes motion pour expliquer chaque concept avant de le montrer.
- Chaque chapitre ouvre sur une **carte bleue plein écran** (mono + serif).
- Tournage : face caméra 16:9, lumière chaude de lampe en arrière-plan, plante, fond gris, micro sur bras visible.

## Kit construit (2026-11-08)
`herk-edit-kit/video-projects/metics-kit/index.html` : démo 28 s, 6 scènes, toutes les pièces ci-dessous en place. Fonctions JS réutilisables : `wipe(t)`, `cardIn(sel,t)`, `lineUp(sel,t)`, `pop(sel,t)`, `rise(sel,t,stagger)`. Face caméra = emplacement `.fc` à remplacer par la vraie vidéo.

## Pour le reproduire chez Zaki (HyperFrames)
- Composant `VoletDiagonal` (3 divs `skewY(-12deg)`, timeline GSAP montée puis descente) = la pièce maîtresse.
- Composant `CarteTitre` (masque par ligne + entrée floue en 3D).
- Scène de base : fond radial + sol en points + `perspective: 1600px` + push-in lent.
- Bibliothèque de cartes UI : chat, téléphone, serveur, liste de jobs, étape numérotée, carte chapitre.
- Polices : Inter Display Black (titres), JetBrains Mono (labels), un serif fin pour les chapitres (Instrument Serif).
- Remplacer `#0201E5` par une couleur M.TECH seulement si Zaki le décide : le bleu fait l'identité de ce style.
