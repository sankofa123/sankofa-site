# Routine quotidienne des reels Sankofa

Objectif : 4 reels par jour sur chaque compte Instagram (français et anglais), chaque fois en se servant des statistiques de la veille pour refaire ce qui marche.

## Identifiants (pas secrets)
- Buffer, organisation `6b0c5320d478759a9fc5b824`
  - compte français `sankofa.atlas0` : channelId `6b0c61678541f09ecbe741c7`
  - compte anglais `sankofa.atlas.en` : channelId `6b0eca048541f09ecb0902bd`
- Supabase, projet `crcxgbzenljnolnuriln` (outil MCP Supabase, execute_sql)
- GitHub `sankofa123/sankofa-site` : branche `main` = le site publié, `reels` = hébergement des vidéos, `reel-engine` = ce moteur.
- Identité git pour les commits : `-c user.name="sankofa123" -c user.email="356434651+sankofa123@users.noreply.github.com"`. Ne jamais pousser sur `main` depuis cette routine.

## Règles absolues
- Chiffres pris uniquement dans les fiches du site (objet `C[id].figs` et quiz `C[id].quiz` dans la page), source affichée à l'écran et dans la description.
- Aucune image choquante : du texte, des points, des cartes, le vrai site.
- Écrire « Palestine » en grand. Ne pas mettre Israël dans le titre ou l'accroche. Le périmètre exact de l'ONU peut figurer en petit dans la ligne de source.
- Aucun emoji, pas de jaune (sauf l'œuf doré du logo).
- Ne jamais afficher ni envoyer : la clé service_role de Supabase, les clés VAPID, l'email personnel de Noham, les emails des utilisateurs, le code SKF-SWWB7Q. Noham reste anonyme sur les réseaux : jamais son nom dans une vidéo ou une description.
- Email de contact public autorisé : sankofa.atlas0@gmail.com.

## Créneaux (heure de Paris), au moins 3 h d'écart
- Français : 12 h 30, 15 h 30, 18 h 30, 21 h 30
- Anglais : 14 h 00, 17 h 00, 20 h 00, 23 h 00
Avant de programmer, lister les posts `scheduled` de chaque compte et ne remplir que les créneaux vides de la période « maintenant → fin du lendemain ». L'offre gratuite de Buffer accepte 10 posts programmés par compte : ne pas dépasser.

## Étapes
1. `git clone -q -b reel-engine https://github.com/sankofa123/sankofa-site /tmp/eng && bash /tmp/eng/setup.sh`
2. Statistiques : `mcp__Buffer__list_posts` (status sent, includeMetrics true) pour chaque compte sur les 4 derniers jours. Noter pour chaque reel : vues, portée, temps moyen regardé, j'aime, partages, enregistrements. Les chiffres arrivent avec environ 24 h de retard : juger un reel au moins 20 h après sa sortie.
3. Analyse : classer les reels par vues puis par temps moyen regardé. Garder les formats et les sujets du haut du classement, abandonner ceux du bas. Ajouter un paragraphe daté dans `LOG.md` (ce qui a marché, ce qui change demain, sujets déjà traités).
4. Choisir les sujets du lendemain : faire tourner les 42 pays, ne pas reprendre un pays traité dans les 3 derniers jours, sauf s'il a fait un très gros score.
5. Fabriquer chaque reel en français et en anglais (même vidéo, deux langues). Viser 10 à 15 s, accroche dès la première seconde.
6. Mettre en ligne : copier les MP4 dans `/tmp/reels` sous le nom `AAAA-MM-JJ-<nom>.mp4`, commit, `git -c push.negotiate=true push -q origin reels`, puis dans Supabase :
   `select private.ig_call('upload',jsonb_build_object('src','https://raw.githubusercontent.com/sankofa123/sankofa-site/<SHA_DU_COMMIT>/'||n,'name',n)) from unnest(array['<fichier>.mp4']) n;`
   Utiliser le SHA complet du commit (`git rev-parse HEAD`) et non le nom de branche : juste après un push, l'adresse avec `reels` renvoie souvent une erreur 404 pendant quelques minutes (cache de GitHub).
   Vérifier ensuite la taille dans `storage.objects` (bucket `reels`) : elle doit égaler celle du fichier local.
7. Programmer avec `mcp__Buffer__create_post` : mode customScheduled, dueAt en `+01:00`, schedulingType automatic, metadata.instagram `{type:"reel", shouldShareToFeed:true}`, asset vidéo `https://crcxgbzenljnolnuriln.supabase.co/storage/v1/object/public/reels/<fichier>.mp4`, thumbnailOffset sur une image forte. Pas de firstComment (offre payante).
8. Pousser `LOG.md` mis à jour sur la branche `reel-engine`.
9. Envoyer à Noham un court message en français, sans tableau : le meilleur reel de la veille avec ses chiffres, ce qui change, et la liste des 8 reels programmés avec leurs heures.

## Les formats du moteur
Tous rendent en 1080×1920, 30 i/s. Serveur local du site : `. /tmp/srv.sh` (port 8765). Les scripts utilisent `setup(pg)` de `/home/claude/ad/common.py`.

- **Quiz joué sur le vrai site** : `python3 /home/claude/reel/afg/render3.py <cfg.json>` (ajouter une liste de temps en 2e argument pour des images de contrôle). Sortie `/home/claude/reel/out_<name>/video.mp4`, puis ajouter le son `afg_n.wav` (19 s). Exemples de cfg : `cfg_soudan.json` (français), `cfg_en_soudan.json` (anglais : ajoute locale, showall, cd, e1, e2, e3). Champs : cid (id pays), slug, q (texte exact de la question du site dans la langue), pos (position de la bonne réponse 0-3), eb, h1-h4 (accroche), a/b (révélation), src, card1/card2 (texte présent dans deux cartes de la fiche, de haut en bas), c1s/c1, c2s/c2 (bandeaux).
- **Animation de points** : `/home/claude/reel/ad/gaza.html` et `gaza_en.html` (1 point = 100 personnes qui remplissent la forme du territoire), rendu `python3 /tmp/eng/tools/render_page.py <page> <dossier> 22`, son `gaza_n.wav`. Pour un autre pays, copier la page et changer le contour, les textes et le nombre de points.
- **Présentation des 3 peuples** : `render2.py` / `render2_en.py` avec `overlay2.js` / `overlay2_en.js`, son `pres_n.wav` (23 s).
- **Pages autonomes** (quiz illustré `qz.html`, chiffre-battement `chiffre.html`, ambiance sombre `dark.html`, top 3 `top3.html`) : rendu avec `render_page.py`.
- **Son** : scripts numpy dans `/home/claude/reel/*_sfx.py` (impacts, tics, souffles, piano). Normaliser avec `ffmpeg -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000`. Assemblage final : `ffmpeg -i video.mp4 -i son.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart sortie.mp4`.
- Toujours regarder quelques images avant de publier (accroche, révélation, fin) : textes coupés, chevauchements, fenêtres du site restées ouvertes. Pièges connus : la page d'avertissement des fiches (bouton « Tout afficher » / « Show everything »), l'écran de veille du globe (`#veille`), les classes CSS du site qui entrent en collision avec celles des calques (préfixer les classes et identifiants des calques par `r`).

## Descriptions
Accroche dans la première ligne (seule visible), puis 2 ou 3 faits sourcés, une ligne sur Sankofa (« 42 pays, 5 niveaux, chaque chiffre avec sa source. Gratuit, sans pub. Lien en bio. »), une question pour faire commenter, une invitation à partager, la ligne des sources, puis 5 hashtags. En anglais : même structure, hashtags anglais, nombres au format anglais.

## Carrousels (posts de 4 pages)
Format 1080×1350. Générateur : `/tmp/eng/caro/carousel.html` + `specs.js` (un objet par carrousel et par langue : carte, motif de points ou cadran, frise, chiffre final), rendu `python3 shot2.py palestine_fr,palestine_en` depuis le dossier copié dans `/home/claude/reel/caro` (y copier aussi les polices, d3, topojson et topo50.json de `/home/claude/reel/ad`). Ancien modèle : `/tmp/eng/caro/haiti.html` (français) et `haiti_en.html` (anglais), rendu des 4 pages avec `python3 /tmp/eng/caro/shot.py <page> <préfixe>` (lancer depuis `/home/claude/reel/caro`, après copie du dossier). Style éditorial : fond encre ou papier, grain, carte gravée en hachures, guilloché, registre. Pas de photos de presse (droits). Publication Buffer : metadata.instagram `{type:"post", shouldShareToFeed:true}` et 4 assets image avec altText. Un carrousel par compte au maximum tous les deux jours, jamais le même sujet qu'un reel du même jour.
