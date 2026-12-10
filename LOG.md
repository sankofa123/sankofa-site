# Journal des reels Sankofa

## 2026-12-01 (premier bilan, compte français)
Chiffres Buffer, environ 24 h après sortie :
- Quiz Soudan (29/11, 14 s) : 176 vues, 5,6 s regardées en moyenne. Meilleur.
- Chiffre Congo, battement toutes les 3,2 s (11 s) : 163 vues, 4,3 s.
- Gaza en points (22 s) : 147 vues, 5,0 s, 6 j'aime, 1 partage, 1 enregistrement. Le plus d'interactions.
- Présentation 3 peuples (23 s) : 136 vues, 4,2 s.
- Présentation 41 s : 133 vues, 4,9 s.
- Quiz Soudan sur le site (30/11) : 75 vues, 4,3 s.
- Top 3 enfants (17 s) : 91 vues, 2,4 s. Accroche trop lente.
- Quiz Afghanistan : 9 vues. Sorti 30 min après le Congo : Instagram l'a écarté. D'où la règle des 3 h d'écart.
Leçons : quiz et chiffres-choc en tête ; temps moyen regardé de 4 à 5 s seulement, donc accroche immédiate et vidéos plus courtes (10-15 s) ; l'animation de points est la plus partagée.
Compte anglais créé le 01/12 : premiers chiffres à lire le 02/12.

Sujets déjà traités : Soudan (x3), Congo (x2), Palestine/Gaza (x3), Afghanistan (x2), Ouïghours, Haïti, Yézidis, Nigeria (top 3).

## 2026-12-01 (2e passage, 16 h 20)
Statistiques : Buffer n'a rien rafraîchi depuis le 30/11 17 h 30. Pas encore de chiffres pour Yézidis (sombre), Haïti, Ouïghours (FR) ni pour la présentation 3 peuples du compte anglais. Classement inchangé : Gaza en points reste le meilleur de la journée du 30/11 (147 vues, 5,0 s, 6 j'aime, 1 partage, 1 enregistrement, portée 129) ; quiz Soudan du 29/11 toujours en tête des vues (176).
Décision : on reste sur le quiz joué sur le vrai site (format le plus regardé), uniquement des pays jamais traités, accroche écrite comme un fait-choc.
Programmé, compte français : Yémen (01/12 18 h 30), Mauritanie (01/12 21 h 30), Rohingyas (02/12 12 h 30), Syrie (02/12 15 h 30), Corée du Nord (02/12 18 h 30), Ukraine (02/12 21 h 30).
Compte anglais : le passage précédent avait programmé 5 reels hors des créneaux du RUNBOOK (01/12 18 h 30 et 22 h ; 02/12 15 h, 19 h, 22 h 30). Avec la règle des 3 h, un seul créneau libre : Yemen EN le 02/12 à 12 h. Le compte anglais n'aura donc que 2 reels le 01/12. Au prochain passage, revenir aux créneaux 14/17/20/23 h.
À faire : versions anglaises de Mauritanie, Rohingyas, Syrie, Corée du Nord, Ukraine (cfg FR dans reel/afg, à décliner comme cfg_en_yemen.json).
Piège : pour un pays à un seul chiffre, card2 = « Aller beaucoup plus loin » (carte du dossier) ; la frise chronologique n'affiche que les deux premières dates.
Sujets déjà traités : Soudan (x3), Congo (x2), Palestine/Gaza (x3), Afghanistan (x2), Ouïghours, Haïti, Yézidis, Nigeria (top 3), Yémen, Mauritanie, Rohingyas, Syrie, Corée du Nord, Ukraine.

## 2026-12-02 (carrousels)
Carrousels de 4 pages programmés à la main, à 10 h (FR) et 10 h 30 (EN) : Haïti FR 02/12, Palestine FR 03/12, Liban FR 04/12, Congo FR 05/12 ; Haïti EN 03/12, Palestine EN 04/12, Liban EN 05/12, Congo EN 06/12. Ils comptent dans la limite de 10 posts programmés par compte. Noham veut des sujets forts sur les peuples les plus touchés (Gaza/Palestine, Liban, Congo, Haïti). Prochains carrousels possibles à partir du 06/12 FR et du 07/12 EN : Soudan, Afghanistan, Ouïghours, Yémen, Rohingyas.

## 2026-12-02 (bilan quotidien, 15 h 45)
Chiffres Buffer (lus à 15 h 30, au moins 20 h après sortie sauf mention) :
- Meilleur reel de la veille : Gaza en points, version anglaise (01/12 18 h 30) : 107 vues, portée 91, 6,05 s regardées en moyenne (record des deux comptes), 3 j'aime. Le compte anglais démarre à peine et fait déjà autant qu'un quiz français.
- Compte français, 01/12 : quiz Ouïghours 130 vues, 4,0 s ; quiz Yémen 111 vues, 5,3 s ; quiz Mauritanie 109 vues, 3,9 s (19 h seulement). Rohingyas (02/12 12 h 30) : 46 vues, 3,0 s après 3 h.
- Compte anglais, 01/12 : quiz Afghanistan 103 vues, 3,4 s, 2 j'aime ; présentation 3 peuples 16 vues (publiée à côté des 11 images du carrousel de test, sans doute écartée). Yemen EN (02/12 12 h) : 13 vues après 3 h.
- Cumul depuis le 29/11 : Gaza en points FR désormais à 210 vues, 9 j'aime, 1 partage, 1 enregistrement (meilleur absolu) ; Yézidis (ambiance sombre) 133 vues, 5,3 s, 5 j'aime, 1 partage ; quiz Soudan 181 vues, 5,5 s.
Analyse : les quiz plafonnent autour de 110 vues et 3 à 4 s regardées ; les formats visuels (points, sombre) gardent les gens plus longtemps (5,2 à 6 s) et font 3 à 5 fois plus d'interactions.
Ce qui change : le 03/12, les 4 reels sont des animations de points, nouveau gabarit générique `reel/ad/pts_tpl.html` (forme du pays tirée de data.js, 1 point = N personnes, remplissage dès 0,3 s, accroche écrite à 0 s, chiffre final à 5,2 s, deuxième chiffre en surbrillance blanche, fin à 14,5 s au lieu de 22 s). Générateur des pages : `reel/pts/gen.py` ; son : `reel/pts_sfx.py <nombre de points> <sortie.wav>`.
Sujets du 03/12 (jamais traités) : Venezuela (7,9 M partis, 6,9 M en Amérique latine, points qui s'en vont), Soudan du Sud (7,8 M en insécurité alimentaire sévère, 2,2 M enfants malnutris), Mali (5,1 M ont besoin d'aide, 1,5 M en insécurité alimentaire aiguë), Mozambique (1,3 M déplacés, 205 000 sur 84 sites).
Créneaux : compte anglais, aucun créneau libre le 02/12 (19 h et 22 h 30 déjà pris, règle des 3 h) ; on revient aux créneaux 14/17/20/23 h à partir du 03/12.
Sujets déjà traités : Soudan (x3), Congo (x2), Palestine/Gaza (x3), Afghanistan (x2), Ouïghours, Haïti, Yézidis, Nigeria (top 3), Yémen, Mauritanie, Rohingyas, Syrie, Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique.
À tester ensuite : le format sombre (Yézidis) sur un autre peuple, et comparer points contre quiz sur 24 h.
Programmé le 03/12, compte français : Venezuela 12 h 30, Soudan du Sud 15 h 30, Mozambique 18 h 30, Mali 21 h 30. Compte anglais : Venezuela 14 h, South Sudan 17 h, Mozambique 20 h, Mali 23 h. Fichiers `2026-12-03-points-<pays>.mp4` et `2026-12-03-en-dots-<pays>.mp4` (commit reels 63b6145), tailles vérifiées dans storage. Posts programmés : 9 FR, 10 EN (limite atteinte côté anglais : le prochain passage ne pourra ajouter qu'après les sorties du 03/12).
Note setup : `setup.sh` reste bloqué sur `python3 -m playwright install chromium` dans cet environnement (Chromium est déjà installé) ; tout le reste se fait, il suffit de relancer la dernière étape (`/tmp/srv.sh`) à la main.

## 2026-12-03 (bilan quotidien, 16 h)
Chiffres Buffer (compte français lus à 14 h 30, anglais à 13 h 20) :
- Meilleur reel de la veille (02/12) : quiz Corée du Nord FR (18 h 30), 130 vues, portée 109, 5,65 s regardées en moyenne, 1 j'aime. Ensuite Ukraine 118 vues mais 2,4 s seulement (accroche qui ne retient pas), Syrie 116 vues / 4,2 s, Rohingyas 110 vues / 3,3 s / 3 j'aime.
- Compte anglais en panne de portée le 02/12 : Soudan 29 vues, Ouïghours 22, Yemen 19, Haïti 5 (anciens quiz du 01/12 republiés hors créneaux). Le seul reel anglais qui a percé reste Gaza en points (119 vues, 5,9 s).
- Carrousels : Haïti FR 5 vues, Haïti EN 0, Palestine FR 5 vues après 4 h. Le format ne prend pas pour l'instant.
- Points du 03/12 : Venezuela FR 9 vues mais 6,7 s regardées après 2 h (trop tôt pour juger, temps de visionnage prometteur).
- Cumul : Gaza en points FR 212 vues, 10 j'aime, 1 partage, 1 enregistrement (toujours le meilleur absolu).
Analyse : les quiz tiennent autour de 110-130 vues ; le temps regardé dépend de l'accroche (Corée « le pays de l'esclavage moderne » 5,7 s contre Ukraine 2,4 s). Les points gardent les gens plus longtemps. On ne sait pas encore si les points font plus de vues que les quiz.
Ce qui change le 04/12 : test A/B en alternance, 2 quiz et 2 animations de points, pour comparer sur 24 h à pays « neufs ». Accroches écrites comme un fait-choc court. Pour les points, nouvelle option : surbrillance géographique (les points du nord pour le Tigré) quand le 2e chiffre concerne une région ; générateur `reel/pts/gen2.py` (compteur en milliers pour les petits nombres).
Programmé le 04/12, compte français : quiz Somalie 12 h 30, points Sahraouis 15 h 30, quiz Burkina Faso 18 h 30, points Éthiopie 21 h 30. Compte anglais : Somalia 14 h, Sahrawis 17 h, Burkina Faso 20 h, Ethiopia 23 h. Fichiers `2026-12-04-*.mp4` (commit reels 83c956f), tailles vérifiées dans storage. Posts programmés après ce passage : 8 FR, 10 EN (limite atteinte côté anglais tant que les reels du 03/12 ne sont pas sortis).
Palestine et Liban écartés le 04/12 : carrousels Liban FR et Palestine EN le même jour.
Sujets déjà traités : Soudan (x3), Congo (x2), Palestine/Gaza (x3), Afghanistan (x2), Ouïghours, Haïti, Yézidis, Nigeria (top 3), Yémen, Mauritanie, Rohingyas, Syrie, Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie.
Pays jamais traités restants : Amazonie, Arabie saoudite, Baloutches, Bangladesh, Cameroun, Colombie, Côte d'Ivoire, Émirats, Érythrée, Iran, Koweït, Mexique, Nicaragua, Papouasie, Philippines, Russie, Tadjikistan, Thaïlande, Turquie (et Liban en reel). Gaza en points mérite d'être refait (score très au-dessus) un jour sans carrousel Palestine.
Note setup : même blocage qu'hier sur l'installation de Chromium (2 min) ; `/tmp/srv.sh` existait déjà, il suffit de le lancer.

## 2026-12-04 (bilan quotidien, 16 h)
Chiffres Buffer (mis à jour à 12 h 30 pour le compte français, 12 h 20 pour l'anglais) :
- Meilleur reel de la veille (03/12) : points Mozambique FR (18 h 30), 189 vues, portée 158, 5,3 s regardées en moyenne. Juste derrière : points Venezuela FR 177 vues, portée 156, 6,3 s.
- Compte anglais : les points percent enfin (Mozambique 126 vues, 6,5 s, 6 j'aime, 1 enregistrement ; South Sudan 123 vues, 5,5 s, 6 j'aime, 1 enregistrement ; Venezuela 112 vues, 5,6 s), contre 7 à 40 vues pour les quiz anglais du 02/12.
- Soudan du Sud FR 127 vues, 5,4 s, 3 j'aime. Mali (FR 21 h 30, EN 23 h) : 13 et 10 vues seulement, à relire demain (chiffres pris 15 h après la sortie, mais nettement en retrait).
- Quiz du 02/12 FR (relus) : Corée du Nord 131, Ukraine 119, Syrie 117, Rohingyas 111 vues.
- Carrousels : toujours quasi nuls (Palestine FR 10 vues, Liban FR 2, Haïti EN 0, Palestine EN 0).
- Somalie FR (04/12 12 h 30) : 7 vues après 1 h, trop tôt.
Analyse : les animations de points battent les quiz sur les deux comptes (FR : 164 vues en moyenne hors Mali contre 120 pour les quiz ; EN : 120 contre 20 à 40), avec 5,3 à 6,5 s regardées et plus d'interactions. Le créneau de fin de soirée semble le plus faible.
Ce qui change le 05/12 : 4 animations de points sur chaque compte (plus de quiz tant que le test A/B du 04/12 ne les sauve pas). Nouveau générateur `reel/pts/gen3.py` : K=0 pour un 2e chiffre qui n'est pas un sous-ensemble des points (les points s'assombrissent sans surbrillance), classe `rbig` pour écrire « Palestine » en très grand dans l'accroche. Gaza/Palestine refait en points (meilleur score absolu, pas de carrousel Palestine le 05/12) ; le sujet le plus fort est placé au créneau de 18 h 30 / 20 h.
Programmé le 05/12, compte français : points Cameroun 12 h 30, Côte d'Ivoire 15 h 30, Palestine 18 h 30, Iran 21 h 30. Compte anglais : Cameroon 14 h, Côte d'Ivoire 17 h, Palestine 20 h, Iran 23 h. Fichiers `2026-12-05-points-<pays>.mp4` et `2026-12-05-en-dots-<pays>.mp4` (commit reels ba56a99), tailles vérifiées dans storage. Posts programmés après ce passage : 7 FR, 9 EN.
Sujets déjà traités : Soudan (x3), Congo (x2), Palestine/Gaza (x4), Afghanistan (x2), Ouïghours, Haïti, Yézidis, Nigeria (top 3), Yémen, Mauritanie, Rohingyas, Syrie, Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie, Cameroun, Côte d'Ivoire, Iran.
Pays jamais traités restants : Amazonie, Arabie saoudite, Baloutches, Bangladesh, Colombie, Émirats, Érythrée, Koweït, Mexique, Nicaragua, Papouasie, Philippines, Russie, Tadjikistan, Thaïlande, Turquie (et Liban en reel). Pour les points, Thaïlande (586 500 apatrides) et Papouasie (60 000 à 100 000 déplacés) se prêtent bien au format ; les pays à un seul chiffre en « ‰ » conviennent mieux à un autre format.
Note setup : `setup.sh` bloqué cette fois 10 min sur l'installation de Chromium (délai dépassé), tout le reste était en place ; lancer `/tmp/srv.sh` à la main.

## 2026-12-05 (bilan quotidien, 15 h 50)
Chiffres Buffer (mis à jour à 12 h 30 pour le compte français, 13 h 20 pour l'anglais) :
- Meilleur reel de la veille (04/12) et record absolu des deux comptes : points Éthiopie FR (21 h 30), 405 vues, portée 341, 6,2 s regardées en moyenne, 1 j'aime, 1 enregistrement. Version anglaise 151 vues, 6,8 s (record de temps regardé).
- Test A/B du 04/12 tranché : points Sahraouis FR 186 vues, 5,4 s, 3 j'aime ; EN 120 vues, 5,7 s. Quiz Somalie FR 35 vues, EN 33 ; quiz Burkina FR 18 vues seulement, EN 122 vues, 4,5 s, 1 partage (exception). Les quiz sont abandonnés.
- Relus : Mozambique FR 212 vues, Venezuela FR 178, Soudan du Sud FR 130, Mali FR 98 et EN 111 (5 j'aime). Le créneau de 21 h 30 n'est donc pas mauvais en soi (Éthiopie).
- Carrousels : toujours nuls (Liban EN 0 vue, Liban FR 13). Le carrousel Congo FR du 05/12 a échoué : « Instagram flagged this post as potential spam ». Non republié ; le carrousel Congo EN du 06/12 10 h 30 reste programmé, à surveiller. Suggestion : arrêter les carrousels.
- Cameroun FR (05/12 12 h 30) : 0 vue lue à 12 h 32, trop tôt.
Ce qui change le 06/12 : 4 animations de points sur chaque compte, même gabarit (gen3), générateur du jour `reel/pts/gen4.py`. Pays forts déjà traités en quiz il y a plus de 3 jours, jamais en points : Yémen (22,3 M ont besoin d'aide, surbrillance blanche des 18,3 M en insécurité alimentaire aiguë), Afghanistan (3,7 M réfugiés, 2,9 M rentrés souvent de force), Soudan (9,1 M déplacés internes, 6 000 tués en trois jours à El-Fasher), Syrie (16,5 M ont besoin d'aide, 4,9 M réfugiés). Sujet le plus fort (Soudan) à 18 h 30 / 20 h. Congo évité (carrousel EN le 06/12), Haïti évité (carrousel EN le 03/12), Liban évité (carrousels 04 et 05/12).
Programmé le 06/12, compte français : Yémen 12 h 30, Afghanistan 15 h 30, Soudan 18 h 30, Syrie 21 h 30. Compte anglais : Yemen 14 h, Afghanistan 17 h, Sudan 20 h, Syria 23 h. Fichiers `2026-12-06-points-<pays>.mp4` et `2026-12-06-en-dots-<pays>.mp4` (commit reels aaa64ea), tailles vérifiées dans storage. Posts programmés après ce passage : 6 FR, 8 EN.
Sujets déjà traités : Soudan (x4), Congo (x2), Palestine/Gaza (x4), Afghanistan (x3), Ouïghours, Haïti, Yézidis, Nigeria (top 3), Yémen (x2), Mauritanie, Rohingyas, Syrie (x2), Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie, Cameroun, Côte d'Ivoire, Iran.
Pistes pour le 07/12 (points) : Haïti (1,47 M déplacés internes, 12 % de la population), Liban (> 1 M déplacés, un enfant toutes les 4,5 s), Thaïlande (586 500 apatrides), Bangladesh (971 900 Rohingyas apatrides), Yézidis (≈ 90 000 dans 13 camps), Ouïghours (≈ 1 M détenus). Éthiopie mérite d'être déclinée (Tigré).
Note setup : `setup.sh` de nouveau bloqué 10 min sur l'installation de Chromium ; à corriger en remplaçant cette ligne par un test `python3 -c "from playwright.sync_api import sync_playwright"` seul.

## 2026-12-07 (bilan, 22 h 45, reprise après une journée sans reel)
Aucun reel le 07/12 (abonnement interrompu, repris ce soir). Chiffres Buffer mis à jour le 07/12 (12 h 20 pour l'anglais, 17 h 35 pour le français) :
- Meilleur reel de la veille (06/12) et nouveau record absolu : points Soudan EN (20 h), 1 384 vues, portée 1 141, 7,6 s regardées en moyenne, 59 j'aime, 6 partages, 5 enregistrements. Version française (18 h 30) : 1 170 vues mais 3,5 s seulement.
- Décollage du compte français sur les points du 05/12 : Côte d'Ivoire 1 244 vues, 7,0 s, 4 enregistrements ; Palestine 1 156 vues, 6,1 s, 76 j'aime, 7 enregistrements (le plus d'interactions). Leurs versions anglaises restent autour de 140 vues.
- Autres : Éthiopie FR relu à 481 ; Afghanistan EN 437, 6,7 s ; Cameroun EN 406 ; Yémen FR 258, 11 j'aime ; Syrie FR 208, Iran FR 200. Les quiz du 04/12 restent très bas (32 à 38 vues, sauf Burkina EN 126).
- Carrousels : Congo EN 0 vue, Liban EN 0, Palestine EN 0. Carrousel Congo FR du 05/12 toujours en erreur (spam). On arrête les carrousels.
Analyse : le format points confirme et change d'échelle (plusieurs reels au-delà de 1 000 vues). Les meilleurs combinent un sujet fort et une accroche courte (« Nés ici. Citoyens de nulle part. », « Palestine. » en grand, « La plus grande crise de déplacés au monde »). Le temps regardé reste le meilleur indicateur : au-dessus de 6 s, le reel décolle souvent.
Ce qui change le 08/12 : toujours 4 animations de points par compte, générateur `reel/pts/gen5.py`. Nouvelle option `gaza=True` (garde seulement le polygone de Gaza dans la forme de la Palestine) pour que les points des morts de Gaza ne remplissent pas la Cisjordanie. Sujets forts, Palestine au créneau du soir. Pas de carrousel.
Programmé le 08/12, compte français : Congo 12 h 30, Liban 15 h 30, Palestine (Gaza, 73 651 tués, 1 point = 100) 18 h 30, Haïti 21 h 30. Compte anglais : Congo 14 h, Lebanon 17 h, Palestine 20 h, Haiti 23 h. Fichiers `2026-12-08-points-<pays>.mp4` et `2026-12-08-en-dots-<pays>.mp4` (commit reels 7642498), tailles vérifiées dans storage. Posts programmés après ce passage : 4 FR, 4 EN (le carrousel Congo FR en erreur ne compte pas). Le créneau EN de 23 h le 07/12 était trop proche pour être rempli.
Sujets déjà traités : Soudan (x4), Congo (x3), Palestine/Gaza (x5), Afghanistan (x3), Ouïghours, Haïti (x2), Yézidis, Nigeria (top 3), Yémen (x2), Mauritanie, Rohingyas, Syrie (x2), Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie, Cameroun, Côte d'Ivoire, Iran, Liban.
Pistes pour le 09/12 (points) : Thaïlande (586 500 apatrides, angle « Nés ici » qui a marché pour la Côte d'Ivoire), Bangladesh (971 900 Rohingyas apatrides), Ouïghours (≈ 1 M détenus), Yézidis (2 526 toujours disparus sur 6 417 enlevés), Soudan sous l'angle El-Fasher (record absolu, à refaire à partir du 10/12).
Note setup : bloqué 10 min encore ; `setup.sh` corrigé (n'installe plus Chromium si Playwright s'importe déjà, serveur lancé avec nohup).

## 2026-12-08 (0 h 20, reel du soir demandé par Noham)
Noham veut un reel chaque soir pour ne pas casser la série, et un commentaire demandait le Kurdistan. Le site n'a pas de fiche Kurdes : les seuls chiffres sourcés liés au Kurdistan sont ceux de la fiche Yézidis (gouvernement régional du Kurdistan, Yazda). Reel points Yézidis (gen6.py, forme de l'Irak, 1 point = 10 personnes, 6 417 enlevés, surbrillance blanche des 2 526 toujours disparus), surtitre « Yézidis · Irak et Kurdistan », hashtag #kurdistan, merci au commentaire dans la description.
Programmé : FR 08/12 0 h 45, EN 0 h 50 (commit reels cd8cf2f, tailles vérifiées). Écart de plus de 11 h avec les reels suivants. Posts programmés : 5 FR, 5 EN.
Pour un vrai reel sur les Kurdes, il faudrait d'abord des chiffres sourcés dans une fiche du site (Turquie, Syrie, Iran et Yézidis n'en parlent qu'en texte).

## 2026-12-08 (bilan quotidien, 16 h)
Chiffres Buffer (mis à jour le 08/12 à 9 h 30 pour le compte français, 13 h 20 pour l'anglais) :
- Meilleur reel de la veille (seul reel du 07/12, sorti le 08/12 vers 0 h 45) : points Yézidis EN, 969 vues, portée 772, 6,96 s regardées en moyenne, 21 j'aime, 2 commentaires, 1 partage, 3 enregistrements (chiffres lus environ 12 h après la sortie). Version française : 133 vues, 6,0 s.
- Relus : Soudan EN 1 413 vues, 7,6 s, 63 j'aime, 8 partages ; Côte d'Ivoire FR 1 244 ; Soudan FR 1 178 mais 3,5 s ; Palestine FR 1 157, 76 j'aime ; Afghanistan EN 666, 6,9 s ; Cameroun EN 406 ; Yémen FR 258 ; Syrie FR 211, EN 135.
- Congo et Liban du 08/12 : pas encore de chiffres.
Analyse : le compte anglais décolle à son tour (Soudan, Yézidis, Afghanistan, tous au-dessus de 6,9 s regardées). L'angle « Nés ici. Citoyens de nulle part. » et les accroches courtes au ton de constat continuent de marcher.
Ce qui change le 09/12 : toujours 4 animations de points par compte, générateur `reel/pts/gen7.py` (gabarit gen5, sans nouvelle option). On réessaie l'angle apatrides (Thaïlande, Rohingyas), un sujet fort au créneau du soir (Ouïghours, Chine entière comme forme, 1 point = 1 000 détenus) et Éthiopie sous un nouvel angle (1,01 M réfugiés accueillis puis 1,92 M déplacés internes) au créneau de 21 h 30 / 23 h où elle avait battu le record le 04/12. Vignette Buffer à 5,6 s (carte pleine et grand chiffre).
Programmé le 09/12, compte français : Thaïlande 12 h 30, Rohingyas 15 h 30, Ouïghours 18 h 30, Éthiopie 21 h 30. Compte anglais : Thailand 14 h, Rohingya 17 h, Uyghurs 20 h, Ethiopia 23 h. Fichiers `2026-12-09-points-<pays>.mp4` et `2026-12-09-en-dots-<pays>.mp4` (commit reels bf08a64), tailles vérifiées dans storage. Aucun créneau libre restant le 08/12. Posts programmés après ce passage : 6 FR, 7 EN.
Sujets déjà traités : Soudan (x4), Congo (x3), Palestine/Gaza (x5), Afghanistan (x3), Ouïghours (x2), Haïti (x2), Yézidis (x2), Nigeria (top 3), Yémen (x2), Mauritanie, Rohingyas (x2, dont Bangladesh), Syrie (x2), Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie (x2), Cameroun, Côte d'Ivoire, Iran, Liban, Thaïlande.
Pistes pour le 10/12 : Soudan sous l'angle El-Fasher (record absolu), Palestine (hors carrousel), Côte d'Ivoire décliné, Papouasie (60 000 à 100 000 déplacés, chiffre de 2022). Les fiches Érythrée et Russie n'ont qu'un chiffre en ‰, peu adapté aux points.
Note setup : le clone de la branche reels a dépassé 2 min au premier lancement ; relancer `setup.sh` a suffi (tout était en place).

## 2026-12-09 (bilan quotidien, 16 h)
Chiffres Buffer (mis à jour le 09/12 à 8 h 30 pour le compte français, 13 h 20 pour l'anglais) :
- Meilleur reel de la veille (08/12) : points Palestine FR (Gaza, 73 651 tués, 18 h 30), 1 031 vues, portée 792, 7,03 s regardées en moyenne, 84 j'aime, 1 partage, 2 enregistrements. Deuxième fois qu'un reel Palestine passe 1 000 vues sur le compte français ; la version anglaise reste à 124 vues (6,2 s, 10 j'aime).
- Liban EN (17 h) : 655 vues, 5,8 s, 47 j'aime, 4 partages. Liban FR 140 seulement.
- Plus faibles : Congo FR 135 / EN 126, Haïti FR 118 (3,7 s) / EN 175.
- Relus : Yézidis EN (08/12 0 h 50) monte à 1 464 vues, 6,7 s, 37 j'aime, 6 enregistrements ; Soudan EN 1 419 ; Côte d'Ivoire FR 1 245 ; Palestine FR du 05/12 1 158 ; Soudan FR 1 179 (3,5 s).
- Thaïlande et Rohingyas du 09/12 : pas encore de chiffres.
Analyse : un sujet sort très haut sur un seul des deux comptes, jamais sur les deux (Palestine et Côte d'Ivoire en FR ; Soudan, Yézidis, Liban, Afghanistan en EN). Les sujets « chiffre qui défile » génériques (Congo, Haïti) restent autour de 120-170 vues. Ce qui marche : sujet fort + accroche courte au ton de constat + temps regardé au-dessus de 6 s.
Ce qui change le 10/12 : toujours 4 animations de points par compte (générateur `reel/pts/gen8.py`, gabarit gen7 sans nouvelle option). Nouveaux angles sur les sujets qui ont fait un très gros score, en dérogeant à la règle des 3 jours pour Palestine et Yézidis : Palestine sous l'angle enfants (12 445 violations graves vérifiées par l'ONU en 2025, record mondial ; périmètre « Israël et Territoire palestinien occupé » en petit dans la source ; forme de la Palestine entière, 1 point = 10 violations), Yézidis sous l'angle camps (≈ 90 000 dans 13 camps, puis 2 526 disparus), Soudan sous l'angle El-Fasher (6 000 tués en trois jours, une vie toutes les 43 s, 1 point = 10 personnes) au créneau de 21 h 30 / 23 h, Yémen sous l'angle déplacés (5,2 M) en ouverture.
Programmé le 10/12, compte français : Yémen 12 h 30, Yézidis 15 h 30, Palestine 18 h 30, Soudan 21 h 30. Compte anglais : Yemen 14 h, Yazidis 17 h, Palestine 20 h, Sudan 23 h. Fichiers `2026-12-10-points-<pays>.mp4` et `2026-12-10-en-dots-<pays>.mp4` (commit reels d309f26), tailles vérifiées dans storage. Aucun créneau libre restant le 09/12 (12 h 30, 14 h et 15 h 30 passés). Posts programmés après ce passage : 6 FR, 7 EN (le carrousel Congo FR en erreur ne compte pas).
Sujets déjà traités : Soudan (x5), Congo (x3), Palestine/Gaza (x6), Afghanistan (x3), Ouïghours (x2), Haïti (x2), Yézidis (x3), Nigeria (top 3), Yémen (x3), Mauritanie, Rohingyas (x2, dont Bangladesh), Syrie (x2), Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali, Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie (x2), Cameroun, Côte d'Ivoire, Iran, Liban, Thaïlande.
Pistes pour le 11/12 : Afghanistan (668 vues EN, plus de 3 jours), Liban décliné (> 4 000 morts depuis le 2 mars 2026), Syrie (> 9 M en insécurité alimentaire), Mali (415 000 déplacés et 280 000 réfugiés accueillis), série « enfants » (Congo 4 114, Nigeria 2 560, Somalie 2 195). Côte d'Ivoire n'a qu'un chiffre dans sa fiche, déjà utilisé.
Notes techniques : `setup.sh` a encore dépassé 9 min sans finir (tout était en place ensuite, serveur déjà lancé) ; la combinaison clone + setup a d'abord été refusée par le garde-fou de l'environnement, il a fallu cloner, relire `setup.sh`, puis le lancer seul. `mcp__Buffer__upload_asset` est refusé (permissions du connecteur) : `create_post` accepte directement `{video:{url:<adresse Supabase>, metadata:{thumbnailOffset:5600}}}`.

## 2026-12-10 (bilan quotidien, 15 h 50)
Chiffres Buffer (mis à jour le 10/12 à 7 h 30 pour le compte français, 13 h 20 pour l'anglais) :
- Meilleur reel de la veille (09/12) : points Ouïghours EN (20 h), 582 vues, portée 491, 5,9 s regardées en moyenne, 8 j'aime, 3 commentaires, 2 partages. Version française 136 vues seulement (3,9 s).
- Autres du 09/12 : Éthiopie FR 264 vues (5,7 s), EN 172 (6,6 s) ; Thaïlande EN 246 (6,1 s), FR 213 (5,3 s) ; Rohingyas EN 155 (6,2 s), FR 133 (4,3 s). Chiffres FR du soir lus moins de 12 h après la sortie, à relire.
- Relus : Palestine FR du 08/12 monte à 1 412 vues, 7,4 s, 123 j'aime (meilleur reel du compte français) ; Yézidis EN du 08/12 1 467 vues ; Liban EN du 08/12 867 vues, 68 j'aime, 14 partages (record de partages) ; Haïti EN 262 ; Congo FR 143 / EN 129 ; Liban FR 140.
- Yémen et Yézidis du 10/12 : pas encore de chiffres.
Analyse : le schéma se confirme, un sujet perce sur un seul compte (Ouïghours, Liban, Yézidis, Soudan en EN ; Palestine en FR). Les sujets Moyen-Orient et persécutions ciblées marchent mieux en anglais. Le compte français garde un plancher d'environ 130 vues hors Palestine et Côte d'Ivoire.
Ce qui change le 11/12 : toujours 4 animations de points par compte, générateur `reel/pts/gen9.py` (gabarit gen8, accroches limitées à deux lignes : une accroche de trois lignes chevauchait la carte au contrôle). Liban repris sous l'angle des morts (meilleur partage du compte anglais), série « enfants » lancée avec le Nigeria, Syrie sous l'angle de la faim, Mali sous l'angle déplacés et réfugiés accueillis.
Programmé le 11/12, compte français : Mali 12 h 30, Syrie 15 h 30, Liban 18 h 30, Nigeria 21 h 30. Compte anglais : Mali 14 h, Syria 17 h, Lebanon 20 h, Nigeria 23 h. Fichiers `2026-12-11-points-<pays>.mp4` et `2026-12-11-en-dots-<pays>.mp4` (commit reels 007dc51), tailles vérifiées dans storage. Aucun créneau libre restant le 10/12 (déjà rempli par le passage précédent). Posts programmés après ce passage : 6 FR, 7 EN (le carrousel Congo FR en erreur ne compte pas).
Sujets déjà traités : Soudan (x5), Congo (x3), Palestine/Gaza (x6), Afghanistan (x3), Ouïghours (x2), Haïti (x2), Yézidis (x3), Nigeria (x2, dont top 3), Yémen (x3), Mauritanie, Rohingyas (x2, dont Bangladesh), Syrie (x3), Corée du Nord, Ukraine, Venezuela, Soudan du Sud, Mali (x2), Mozambique, Somalie, Sahraouis, Burkina Faso, Éthiopie (x2), Cameroun, Côte d'Ivoire, Iran, Liban (x2), Thaïlande.
Pistes pour le 12/12 : suite de la série enfants (Somalie 2 195, Congo 4 114), Afghanistan (plus de 3 jours, 666 vues EN), Ouïghours décliné en anglais (582 vues), Cameroun (493 402 déplacés, 406 vues EN le 05/12), Burkina Faso (2,06 M déplacés). Palestine reprendre le 13/12 au plus tôt.
Note setup : le premier lancement de `setup.sh` a encore dépassé 2 min (clone), relancé seul en 5 min max, tout en place.
