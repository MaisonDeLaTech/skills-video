# Format 3 : Race English (la course de bonshommes)

Modèle validé : `videos/race-english/` (6 épisodes rendus dans `renders/` : phrasal verbs ×2, running idioms, comparatives, irregular verbs, feelings). Prototype d'origine : `videos/phrasal-race/` (assets partagés : polices, GSAP).

**Le format, en une ligne** : 4 bonshommes de couleur (MAX, LEO, MIA, SAM…) font une course. Chaque chose qui leur arrive (partir vite, ralentir, abandonner, tomber, se relever, rattraper) **est** l'expression du jour. Elle s'affiche avec son sens en anglais simple et une phrase d'exemple. À la fin, « Which one are you? » et un modèle de réponse pour faire commenter.

## Ce qui est figé
- **Sans voix, monde entier** : tout passe par l'image et le texte en anglais simple. Aucune traduction.
- **6 expressions** par course, une par événement : carte `MOT` + `= sens en anglais simple` + phrase « Max **took off** at the start. ».
- **Bulles** de dialogue courtes (« Let's go! », « I'm tired... ») pour donner de la vie.
- **Zooms** sur les moments forts, pluie en option.
- **Fin** : « Which one are you? » + une ligne par coureur avec son expression, « Answer in English ↓ » + modèle « "I'm like ___ because ___." ».

## Étapes
1. **Thème + 6 expressions** qui racontent une course logique (début → milieu → arrivée). Les montrer à Zaki **une fois**.
2. **Ajouter l'épisode** dans le dict `EPS` de `videos/race-english/build.py` : `tag`, `intro`, `introSub`, `winner`, `finishAt`, `rain`, `zooms`, `runners` (vitesses `k`, `bend`, `fall`, `states`), `bubbles`, `events`, `end`. Le format des champs est décrit en tête du fichier.
3. **Simuler** le classement à chaque événement avant tout : `python videos/race-english/build.py <NN> --sim`. Vérifier que celui dont on parle est bien visible et à la bonne place au moment de sa carte.
4. **Générer** : `python videos/race-english/build.py <NN>` → `videos/race-english/<slug>/index.html`.
5. **Aperçu** : `python tools/herk_motion/review_studio.py videos/race-english/<slug> --live --port <libre>`, lien à Zaki.
6. **Rendu après son OK** :
   ```
   cd videos/race-english/<slug>
   npx hyperframes render -o ../renders/race-<slug>.mp4 --workers 2 --low-memory-mode --protocol-timeout 900000 --sdr --quiet
   ```

## À développer
- **Durée** : les épisodes font **34 s**. Pour passer la minute (monétisation TikTok), il faut deux manches par vidéo, ou une course + le quiz de fin.
- Son : aujourd'hui muet. Piste à tester : sons de pas, sifflet de départ, foule à l'arrivée.
- Variante « tombent dans l'eau » : la mécanique de chute existe déjà dans Say it right (pont + plouf), on peut la réutiliser pour une course d'obstacles.
