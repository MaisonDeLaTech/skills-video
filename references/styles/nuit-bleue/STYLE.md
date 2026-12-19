# Style « nuit bleue » (tutos IA 16:9)

Déroulé complet : skill `/nuit-bleue`.

Demandé par Zaki le 2026-12-10 : « copie chaque animation de la vidéo originale » (MAVEN, youtu.be/U1SeVzpFUeE), identité visuelle gardée.
Moteur et exemple complet : `tools/nuit_bleue/exemple_antigravity.py` (74 scènes). Aperçu : `apercu.jpg`.

## Identité
- Fond nuit (#05070d → #101a33) avec points bleus. Aucune scène claire.
- Texte blanc Inter 900, mot clé bleu #5b9dff qui brille, mots secondaires gris ; corail pour Claude.
- Chaque mot arrive quand il est dit. Caméra qui avance lentement sur chaque scène.

## Animations (fonction du moteur)
- **Vidéo à gauche, écriture à droite** (ou l'inverse) : `phone(...)` + `txt(...)` / `title(...)`. Demandée explicitement : à utiliser pour chaque style ou exemple cité.
- Duel de logos avec cercles et « VS » : `tile` + `rings`.
- Mur de vidéos incliné qui glisse : `mur`.
- Éventail de 5 téléphones : `phone` avec rotation.
- Loupe ronde sur une vidéo ; document barré ; vidéo avec bords flous, barre de lecture et onde (`wave`).
- Panneau de discussion avec frappe lettre par lettre et étapes qui s'allument (`type`, `.panel`).
- Timeline avec point rouge à la seconde, qui passe au vert.
- Tampon « GRATUIT » (`stamp`), sommaire en puces reliées, zoom plein écran sur le logo (`zoom`).
- Capture d'écran inclinée avec cadres bleus et zoom (`shot`).
- Jauge de quota (`gauge`), cases d'outils qui se remplissent (`slot` / `tool`), carte fichier crème (`paper`).

## Règles
- Les vidéos dans les cadres sont des vignettes en planche d'images (`data-spr`), jamais des balises video (sinon rien ne peut passer dessus).
- Vrais logos (svgl).
- Effets sonores AU MINIMUM (Zaki, 2026-12-10, après deux essais trop chargés) : seulement sur les clics, la frappe au clavier et l'introduction (3 whoosh au plus) (`tools/nuit_bleue/sons_riches.py`).
