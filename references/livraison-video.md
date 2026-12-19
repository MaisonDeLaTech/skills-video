# Livraison d'une vidéo finie (tous les skills de montage)

Règle de Zaki du 2026-12-03 : **dès qu'un MP4 final est rendu, avec n'importe quel skill**, tout part dans son Google Drive, sans question. Le rendu final validé = le feu vert pour toute la livraison.

## Ordre

1. **Ressource gratuite** (à chaque vidéo, d'office, sans demander)
   - Google Doc via le connecteur Drive (`create_file`, contenu HTML), structure du kit `Kit gratuit : ton monteur vidéo IA` (voir `/short-bleu` étape 12), partage « tout le monde avec le lien, lecteur » (`share_file`, `anyoneWithLink`).
   - Lien court : `python tools/lien_court.py "<url du Doc>" --alias kit-<slug>`.
   - LinkDM : seulement quand la vidéo est publiée (sinon le noter dans la fiche, « à brancher après publication »). Dès le post Instagram fait : brancher LinkDM, déroulé dans `.claude/skills/instagram-post/SKILL.md` (« Après chaque post Instagram »). Le Studio Vidéos affiche « LinkDM à brancher » tant que ce n'est pas fait.

2. **Miniature**
   - **Short (9:16)** : je la génère avec **Higgsfield** (`generate_image`), avec **exactement le prompt** écrit dans la fiche, format 9:16. Image de référence : `assets/head.png` du projet (upload `media_upload` → `media_confirm`, puis passée en référence). Je télécharge le résultat en `renders/<slug>-miniature.png`. Pas de question avant.
   - **Vidéo longue (16:9)** : je ne génère rien. Je donne le prompt dans la fiche, Zaki la fait lui-même.

3. **Fiche publication** `renders/<slug>-publication.md`, une section par plateforme :
   - **YouTube** : 2 titres, description (lien court de la ressource, lien du skill payant si `/short-bleu`, Instagram), tags, chapitres horodatés si vidéo longue, #shorts si short.
   - **Instagram** : légende (accroche, contenu, « 💬 Commente <MOT> », « 🔔 Abonne-toi »), 8 à 10 hashtags.
   - **TikTok** : légende courte + 4 à 6 hashtags.
   - **Facebook** : texte + lien court.
   - **LinkedIn** : post court, ton pro, lien court.
   - Bas de fiche : mot-clé, lien du Doc ressource, lien court, message DM LinkDM, prompt miniature, crédits des rushs tiers.

4. **Envoi Drive**
   ```bash
   python tools/livraison_drive.py envoi --slug <slug> --video <MP4 final> --publication renders/<slug>-publication.md [--miniature renders/<slug>-miniature.png] [--refaire <n°>]
   ```
   Crée `Vidéos M.TECH/<AAAA-MM-JJ> <slug>/` dans son Drive : MP4 + fiche en Google Doc + miniature.
   **Classement** (règle de Zaki du 2026-12-06) : `--categorie "<Chaîne>/<Type>"` range le dossier dans des sous-dossiers de « Vidéos M.TECH ». Chaîne Learn English : `Anglais/Apprendre` (histoire pour apprendre des mots, ex. alien-first-day) ou `Anglais/Drama` (histoire virale émotionnelle, ex. le Log #7). Ressource en `.md` passée en `--fichier` = Google Doc.
   Ranger un dossier déjà livré : `python tools/livraison_drive.py classer --dossier <id ou lien> --categorie "Anglais/Drama"`.
   Vidéo venue de `/a-refaire` : passe `--refaire <n°>` ; le lien du dossier va tout seul dans la colonne « Drive » du Sheet « Inspiration ».
   Première fois seulement : `python tools/livraison_drive.py token` (Zaki se connecte dans le navigateur, compte du Drive voulu).

   L'envoi ajoute aussi la vidéo au **Studio Vidéos** (`tools/videos_studio.py`, port 4760, `Videos.bat`) : Zaki la voit « À poster » et publie depuis les boutons réseaux. Elle a aussi sa ligne dans l'onglet « Vidéos » du Sheet (cases par réseau, synchro dans les deux sens). Si la vidéo n'est pas passée par l'envoi : `python tools/videos_studio.py add --video <mp4> --publication <fiche> --drive <lien> --categorie <cat>`.

5. **Réponse** : lien du dossier Drive, lien de la fiche, lien de la ressource + lien court, miniature (SendUserFile). Rien d'autre à valider.

## Pièges
- `livraison_drive.py` est en accès `drive.file` : il ne voit que ce qu'il a créé. Le dossier racine est mémorisé dans `.env` (`DRIVE_VIDEOS_FOLDER`).
- Le connecteur Drive (Claude) et `livraison_drive.py` peuvent être connectés à deux comptes différents : la ressource est un Doc public par lien, ça ne gêne pas.
