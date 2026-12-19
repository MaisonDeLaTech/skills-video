# Format 2 : Say it right (« Ne dis pas ça, dis ça »)

Modèle validé : `videos/say-it-right/02-voice` (v2, 78,7 s, rendu `renders/say-it-right-02-final.mp4`, 2026-12-03).
La v1 `01-common-mistakes` (sans voix, cartes) est gardée comme archive : on ne la refait plus.

**Le format, en une ligne** : 5 fautes d'anglais très courantes. Pour chaque faute, deux bonshommes traversent chacun un pont dont les planches sont les mots de la phrase. Celui du haut dit la phrase fausse, la planche du mot faux casse et il tombe à l'eau. Celui du bas dit la bonne phrase et traverse. Puis la règle en une ligne. À la fin, une faute bonus à corriger en commentaire.

## Ce qui est figé
- **Une manche** = mot clé en haut (« Number one. Agree. ») → « Don't say: I am agree. » + marche + planche qui casse + chute dans l'eau → buzzer → « Wrong! Say: I agree. » + traversée → son de victoire + carte règle (« agree is already a verb. No "am". »).
- **5 manches** par vidéo, puis l'outro : « Bonus mistake! Can you fix this one? Put your correction in the comments, and follow for more English. » + la phrase bonus à l'écran + l'avatar.
- **Voix** : Liam (ElevenLabs, `eleven_v4`), réglages dans `references/voices-english.md`. Une piste par segment.
- **Sons de jeu** : pop, craquement, plouf, buzzer d'échec, carillon de victoire, petit jingle d'outro. Générés par `gen_audio.py --sfx`.
- **Durée** : environ 75 à 80 s avec 5 manches, donc au-dessus de la minute.
- **Tout en anglais**, aucune traduction : la règle est dite en anglais très simple.

## Étapes
1. **Choisir les 5 fautes + la faute bonus** (anglais de base, fautes que tout le monde fait, quelle que soit la langue maternelle). Les montrer à Zaki **une fois**, en liste, avec la règle de chacune.
2. **Ajouter l'épisode** dans `videos/say-it-right/build_v2.py` : une liste `ROUNDS` (key, bad, badIdx, good, goodIdx, sayBad, sayGood, rule, ruleTxt), `BONUS`, puis une entrée dans `EPS`.
   - `badIdx` / `goodIdx` = index du mot qui casse / du mot corrigé (en partant de 0).
   - Chiffres en toutes lettres dans `sayBad` / `sayGood` (« twenty »), sinon la voix les lit mal.
3. **Voix + sons** (ElevenLabs, quelques centimes) : `python videos/say-it-right/gen_audio.py <slug> --sfx`
4. **Montage** : `python videos/say-it-right/build_v2.py <slug>` → `index.html` calé sur les durées + `assets/mix.mp3` (voix + sons sur une seule piste).
5. **Aperçu** : `python tools/herk_motion/review_studio.py videos/say-it-right/<slug> --live --port <libre>`. Lien à Zaki (il ne voit pas le panneau navigateur de l'app).
6. **Rendu après son OK** : rendu muet, puis on colle `mix.mp3` dessus :
   ```
   cd videos/say-it-right/<slug>
   npx hyperframes render -o renders/<slug>-silent.mp4 --workers 2 --low-memory-mode --protocol-timeout 900000 --sdr --quiet
   ffmpeg -i renders/<slug>-silent.mp4 -i assets/mix.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart renders/<slug>-final.mp4
   ```

## À développer
- Thèmes de séries : verbes, prépositions, faux amis universels, prononciation.
