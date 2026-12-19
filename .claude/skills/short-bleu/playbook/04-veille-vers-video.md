# Playbook 4 : de la veille à la vidéo virale + offre

Entrée : le tableau de veille du jour `veille/briefs/AAAA-MM-JJ.json` (champ `rows` : source, titre, url, resume, score, theme) ou `news/news-*.md` (côté cible TPE / artisans), ou un sujet que Zaki donne.

## Étape 1 : trier les sujets (5 min, sans rien demander)
Pour chaque ligne (score ≥ 4 en priorité), noter de 0 à 2 :
| Critère | Question |
|---|---|
| Désir | Le public veut-il ce résultat (gagner du temps, de l'argent, des clients, des vues) ? |
| Ennemi | Y a-t-il un ennemi à nommer (formation payante, logiciel cher, croyance, perte de temps) ? |
| Preuve visible | Peut-on le **montrer** à l'écran (avant/après, chiffre, la vidéo elle-même) ? |
| Offre | Peut-on en tirer une ressource **à notre nom** (niveau 4-5 du playbook offre) ? |
| Cible | Parle-t-il aux prospects de Zaki (TPE, artisans, recruteurs) ou aux créateurs ? |
Garder les 3 meilleurs (total sur 10).

## Étape 2 : une fiche par sujet retenu
```
SUJET        : …                                     (source + lien)
BUT          : AUDIENCE / VENTE
CIBLE        : créateurs / artisans / TPE / RH / …
FORMAT       : A tuto · B court méta · C vitrine · D liste · E un outil · F framework · G diagnostic
DURÉE        : … s
HOOK         : (mécanique + phrase)                 → playbook 01, section 2
CHAÎNE OFFRE : douleur → résultat → preuve → ressource → MOT-CLÉ → offre payante → pont   → playbook 02
SCRIPT       : texte oral complet, style Zaki
STORYBOARD   : une ligne par phrase : mot dit → animation (code du catalogue 03-animations.md)
BARRE DE PROGRESSION : stepper / segments / interrupteurs / verbes / pagination / chrono
DM           : modèle 1, 2 ou 3, texte prêt
RESSOURCE    : titre + plan (à fabriquer avec /ressource)
MINIATURE    : ligne 1 noire + ligne 2 étiquette bleue + carte centrale
```
Livrer les 3 fiches d'un bloc. Zaki choisit, puis on enchaîne sur la voix (ElevenLabs) et le montage.

## Étape 3 : produire
1. Zaki valide le script dans le Claude Doc → je génère la voix via l'API ElevenLabs (SKILL.md étape 3) → il écoute le MP3 → OK = on continue.
2. Montage selon le format (gabarits dans `tools/short_bleu/`), animations piochées dans le catalogue.
3. `/ressource` fabrique la ressource et enregistre le mot-clé.
4. Publication : `/instagram-post` ou `/planificateur`.

## Exemple (veille du 2026-11-14)
Ligne : « 71 agents pour Claude Code, gratuits : installe-les en 2 lignes » (Dr. Firas, score 5).
```
BUT          : VENTE (créateurs + devs indépendants)
FORMAT       : B court méta (25 s)
HOOK         : Interdit / gratuit → « Tu paies un développeur ? Claude Code a maintenant 71 agents gratuits qui font le travail d'une équipe. »
CHAÎNE       : douleur = coder seul, lent → résultat = une équipe qui planifie et relit →
               preuve = /plan puis /code review à l'écran → ressource = « Le setup M.TECH des 71 agents (2 lignes + 3 commandes) » →
               AGENTS → offre = skill / installation 27 € → pont = le guide installe, le skill configure ton projet pour toi
BARRE        : chrono 25 s
DM           : modèle 2 (en 2 temps)
```
