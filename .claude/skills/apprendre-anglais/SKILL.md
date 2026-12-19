---
name: apprendre-anglais
description: Fabrique les vidéos de la chaîne « Learn English » de Zaki (audience monde entier, anglais simple, sans traduction). Quatre formats - (1) What if, hook célèbre réel + histoire en images comic Flow ; (2) Say it right, « Don't say / Say », deux bonshommes sur un pont de mots, celui qui dit la faute tombe à l'eau, voix Liam ; (3) Race English, course de bonshommes où chaque événement est une expression (phrasal verbs, idioms), sans voix ; (4) Histoire virale, persos 3D qui parlent (clips Veo à voix d'origine), histoire courte émotionnelle en épisodes (modèle The Log Who Carved Himself) + quiz de fin. Choisit le format, écrit le script, prépare les prompts ou la config, monte en HyperFrames, aperçu, rendu, livraison Drive. Use when Zaki dit "apprendre-anglais", "vidéo anglais", "learn english", "what if", "say it right", "ne dis pas ça dis ça", "course anglais", "race english", "phrasal verbs", "histoire virale", "vidéo virale", "fais-moi une vidéo pour la chaîne anglais", ou donne une star, des fautes, des expressions ou des clips Veo pour ce projet.
---

# Apprendre l'anglais : les vidéos de la chaîne Learn English

Projet lancé le 2026-11-28 (test de 2 à 3 mois). Ce skill regroupe tous les formats. On les enrichit au fur et à mesure : chaque nouveau format ou chaque règle validée va dans `formats/`.

## Règles pour tous les formats
- **Audience monde entier** : anglais simple (A2-B1), phrases courtes, présent surtout. **Pas de traduction en français** : le sens passe par l'image, une définition en anglais simple ou le contexte.
- **Plus de 60 s** par vidéo (monétisation TikTok). Si le format est trop court : deux manches, ou le quiz de fin.
- **Faire commenter à la fin** : quiz A/B/C, faute bonus à corriger, ou « Which one are you? ».
- **Voix de synthèse** : Liam (ElevenLabs `eleven_v4`), voir `references/voices-english.md`. Les clips Veo gardent leur propre voix.
- **Chiffres en toutes lettres** dans tout texte lu par une voix.
- **On copie une mécanique, jamais le texte ni les images** d'un créateur.
- **Aperçu avant tout rendu** (`review_studio.py --live`, lien à Zaki dans son Chrome). Rendu seulement après son OK, en arrière-plan.
- **Après le rendu** : livraison Drive + fiche publication + ressource gratuite, sans question (`references/livraison-video.md`). Pour la chaîne anglaise, la fiche est en anglais et la ressource est une liste de mots en anglais simple.

## Choisir le format

| Format | Quand | Fiche | Durée actuelle |
|---|---|---|---|
| 1. What if | une star, une phrase culte, une histoire de discipline | `formats/what-if.md` | 41-55 s, à allonger |
| 2. Say it right | des fautes d'anglais courantes | `formats/say-it-right.md` | ~79 s |
| 3. Race English | des phrasal verbs, idioms ou mots qui se jouent en course | `formats/race.md` | 34 s, à allonger |
| 4. Histoire virale | une histoire virale (underdog, revanche), une série en épisodes, un remake de TikTok viral | `formats/histoire-virale.md` | 64-85 s |
| 5. Sagesse noir et or | conte moral, loi de vie, liste miroir en voix off, style ReCode Mind | `formats/sagesse-noir-or.md` (skill dédié `/anglais_format_sombre`) | 30-80 s, conte > 60 s |

Si Zaki ne précise pas : un lien de vidéo virale avec des persos ou « une vidéo virale » → 4 ; une liste de fautes → 2 ; une liste d'expressions → 3 ; une star → 1. Sinon, une seule question : « quel format ? ».

**Lire la fiche du format choisi en entier avant de commencer**, puis suivre ses étapes.

## Déroulé commun
1. **Sujet** : ce que Zaki donne, sinon 3 idées en une ligne chacune.
2. **Script ou contenu** (fautes, expressions, répliques) : montré **une fois**, fini. Un seul point d'arrêt.
3. **Production** selon la fiche (prompts Flow dans un Claude Doc, config du build, voix).
4. **Montage** + contrôle sur des images fixes (`npx hyperframes snapshot`) avant de montrer.
5. **Aperçu** → OK de Zaki → **rendu** → **livraison**.

## Outils
- `videos/what-if-hooks/build_wi.py` : format 1.
- `videos/say-it-right/gen_audio.py` + `build_v2.py` : format 2.
- `videos/race-english/build.py` : format 3.
- `tools/serie_ia/verify_clips.py` + `build_serie.py` (quiz, `key_color`, `end_sub`) : format 4.
- `tools/herk_motion/review_studio.py` : aperçu commun.
- `tools/livraison_drive.py` : livraison commune.

## Historique

- 2026-12-05 · ajout · formats/duo-veo.md : voix de chaque perso décrite mot pour mot dans chaque prompt Veo (ligne `Voices:` + rappel à chaque réplique), tableau « Voix fixes » dans le doc des prompts · retour de Zaki sur le remake #7 : Veo change les voix des persos à chaque génération
- 2026-12-06 · modification · format 4 Duo Veo renommé Histoire virale (formats/duo-veo.md → formats/histoire-virale.md), références mises à jour (CLAUDE.md, a-refaire, tools-map) · demande de Zaki
- 2026-12-06 · ajout · formats/histoire-virale.md : modèle A « The Log Who Carved Himself » (#7) comme référence par défaut des vidéos virales (type d'histoire underdog, persos et voix, structure en 11 scènes, détails qui font la différence, méthode pour en créer une nouvelle), leçons Flow et montage (trim pour garder les réactions) · demande de Zaki : s'inspirer de ce travail pour toute création de vidéo virale
- 2026-12-06 · ajout · formats/histoire-virale.md : leçons Flow de « An Alien's First Day on Earth » (crédits vidés après 8 clips, 720p verrouillé sans crédit, refs à rejoindre à chaque scène, piège case Fin) · premier épisode généré en pilotant Flow, demande de Zaki
- 2026-12-06 · ajout · formats/histoire-virale.md + tools/serie_ia/build_serie.py (options `intro` et `recap`) + tools/serie_ia/voix_liam.py : intro avatar « Learn English through a story » en voix Liam, récap des mots importants façon quiz avant le quiz final · demande de Zaki sur l'épisode alien-first-day
- 2026-12-06 · ajout · classement Drive des vidéos anglaises : Anglais/Apprendre (alien-first-day) et Anglais/Drama (Log #7, dossier déplacé), option `--categorie` + commande `classer` de tools/livraison_drive.py · demande de Zaki
- 2026-12-06 · ajout · formats/sagesse-noir-or.md (format 5) : style ReCode Mind (fond noir à traits de craie, héros stickman tête jaune, voix off, conte moral / liste miroir / loi), 10 reels analysés, fiche references/viral-library/recode-mind.md · demande de Zaki : garder ce style pour les vidéos anglais et s'en inspirer pour les prochaines histoires
- 2026-12-06 · modification · format 5 : skill dédié /anglais_format_sombre créé, la fiche de style reste ici · demande de Zaki
- 2026-12-18 · modification · formats/sagesse-noir-or.md : caméra « snap » (snap zoom + micro-tilt + Ken Burns + tic léger) à la place du zoom doux par défaut · test v2 validé par Zaki sur And Then What?, whoosh refusé
- 2026-12-18 · modification · formats/sagesse-noir-or.md : réglages exacts de la caméra snap et du tic (Production, point 4), « léger zoom » retiré du rythme, voix par défaut Jeff Wells · demande de Zaki : « ajoute exactement ces animations et effet sonore, retire les anciens »
