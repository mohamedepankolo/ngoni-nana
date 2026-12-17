# N'GONI NANA — Contexte complet du projet (pour une autre IA / une reprise)

Document écrit le 2026-12-12 parce que Mohamed (porteur du projet) approche sa
limite d'usage hebdomadaire Claude et veut pouvoir reprendre le travail (avec
une autre IA, ou une autre session) sans perdre le contexte accumulé.
Destiné à une IA qui devra mettre à jour des documents, des slides, rédiger
des mails, des messages Slack, etc. — pas seulement à relire passivement.

## 1. Le projet en une phrase

N'GONI NANA est une application mobile Android vocale en bambara, destinée
aux commerçantes du marché de Dioïla (Mali) peu/pas lettrées, pour tenir leur
comptabilité (ventes, dépenses, capital, crédits, stock, microfinance SFD) à
la voix plutôt qu'à l'écrit. Porté par Mohamed avec ABIC Dioïla, dans le
cadre du programme GAIC
(Gender & AI Innovation Collective) de l'A+ Alliance, avec Code for Africa
comme partenaire technique/financeur.

## 2. Architecture technique réelle (à ne jamais déformer dans un document externe)

**Il n'y a PAS de LLM dans la boucle de décision.** C'est un point sensible :
un ancien deck interne (A+ Alliance, 1er décembre 2026) mentionnait un LLM
local (Mistral 7B/Ollama) et des canaux WhatsApp/USSD — **faux aujourd'hui**,
corrigé dans la présentation refaite (section 7). Ne jamais réintroduire ces
affirmations.

Ce qui est réellement construit et déployé :
- **Reconnaissance vocale (ASR)** : modèle NeMo (RobotsMali), spécifique au
  bambara. Voir `moteur/asr_robotsmali.py`.
- **Moteur de décision** : un moteur à règles déterministe (pas d'IA
  générative), voir `moteur/moteur_decision.py` et `moteur/agent_vocal.py`.
- **Synthèse vocale (TTS)** : `MALIBA-AI/MalianTTS`, un Space Gradio hébergé
  sur Hugging Face (pas un modèle local), voir `moteur/tts_maliba.py`. Licence
  CC-BY-NC-4.0 : usage recherche/test couvert, usage production NON confirmé
  par écrit à ce jour (risque relancé auprès d'Isaak sans réponse).
- **Backend** : FastAPI/uvicorn (`moteur/api.py`), SQLAlchemy + SQLite
  (`moteur/base_donnees.py`).
- **App mobile** : Capacitor (Android), dossier `mobile_app/`.
- **Hébergement production** : VPS Contabo, domaine
  `ngoninana.abic-dioila.com`, alias SSH `ngoni-nana-contabo`
  (`root@77.216.196.243`). APK public :
  `https://ngoninana.abic-dioila.com/apk/ngoni-nana.apk`.
- **Repo** : `https://github.com/mohamedepankolo/ngoni-nana`, branche de
  travail actuelle `v2-audit-protocole8`.

Le menu vocal/numérique a 12 items (voir `moteur/dictionnaire_mots_cles.py`
pour `MENU_NUMERIQUE`, `moteur/web/index.html` pour l'affichage, et
`moteur/messages_bambara.py` pour les messages parlés) : Feere (vente),
Musakaw (dépense), Jagokun (capital), Fereli-djourou (vente à crédit),
Sani-djourou (achat à crédit), Djourousarata-hake (dette fournisseur),
Djourourasata-toh (reste à payer), Minaw/Minaw-koura (stock),
Warimarasow-djourou × 3 (crédit SFD / échéance / reste à payer). Les mots
bambara des items 4-12 viennent de Fadima (GERME), transmis le 2026-11-21,
affichés à l'écran mais pas tous reconnus à l'oral encore.

**Les messages parlés ne sont jamais écrits en FCFA brut** : un montant est
toujours reconverti en dɔrɔmɛ (÷5) avant d'être énoncé en bambara
(`moteur/messages_bambara.py::_montant_bambara`) — c'est la convention réelle
d'énonciation des prix, indépendante de l'unité réellement enregistrée en
base.

## 3. Chantier en cours : conformité technique GAIC / Code for Africa

**C'est le sujet actif au moment où ce document est écrit.** Contexte complet
dans la mémoire Claude (voir section 6 ci-dessous pour le fichier détaillé,
copié dans ce même dossier) — résumé ici :

### Qui demande quoi
- **Sarah Gowon** (Code for Africa, chef de projet) : coordination
  administrative, échéances.
- **Isaak Kamau** (Code for Africa, technique) : exigences techniques
  précises, outil d'évaluation.

### Échéances
- **7 janvier 2027** (Isaak) : inventaire des modèles utilisés, suite
  d'évaluation (sélection de modèle, RAG si applicable, sécurité/red-team,
  seuils d'acceptation), golden dataset (30-100 lignes réelles/langue/tâche).
- **11 janvier 2027** (Sarah) : documentation technique à jour dans le repo,
  revue de la base de connaissances/données, narratif des décisions de
  développement.
- Slides plan janvier-mars 2027 : réclamées "today" le 2026-12-08, à vérifier
  si envoyées.

### Outil officiel : `CodeForAfrica/ai-sandbox-evals`
Repo GitHub cloné et exploré le 2026-12-12 (invitation acceptée). Points
importants, vérifiés en lisant le code/README/docs du repo (pas supposés) :
- Toute "inference IA" côté **chat/LLM** doit passer par le "Sandbox gateway"
  avec des modèles open-weight listés sur ce gateway.
- **La TTS n'a PAS besoin du gateway** : la suite `tts` tourne en local
  (Colab GPU ou machine locale), sans clé d'équipe, sans budget, avec
  n'importe quel ID de modèle Hugging Face OU une fonction Python custom
  (`synthesizers={}`) pour un modèle qui n'est pas un modèle `transformers`
  chargeable directement — c'est le cas de MALIBA-AI/MalianTTS (Space Gradio
  distant), voir `eval/synthesizer_maliba.py`.
- **Il n'existe AUCUNE suite pour évaluer l'ASR** (reconnaissance vocale)
  dans cet outil — vérifié en cherchant "asr/speech-to-text/whisper/nemo"
  dans tout le repo, zéro résultat pertinent. Le "reconnaisseur vocal" (MMS)
  n'apparaît que comme juge interne pour noter la TTS, jamais comme système
  évalué lui-même.
- Le moteur de décision N'GONI NANA étant un moteur à règles (pas un LLM),
  les suites `general-qa`/`safety`/`rag-qa` ne s'appliquent probablement pas
  au cœur de l'app — à documenter comme "non applicable" plutôt qu'ignoré.

### Message envoyé à Isaak sur Slack (2026-12-12, le jour même)
Exposait ces trois points : (1) confirmation que la TTS sera évaluée via
`evaluate-tts.ipynb` sans gateway, (2) question sur comment évaluer l'ASR
puisqu'aucune suite ne le couvre, (3) confirmation que le moteur à règles
sera marqué "non applicable" aux suites chat/LLM sauf avis contraire.
**Pas encore de réponse d'Isaak au moment de la rédaction de ce document.**
À relire le fil Slack avant toute action dépendant de sa réponse.

### Évaluation TTS : en cours, bloquée par la RAM, retry programmé
- `eval/tts_bambara.csv` : 46 phrases réelles générées depuis
  `messages_bambara.py` (pas retapées à la main), couvrant toutes les
  catégories (menu, vente, dépense, crédit, capital, stock, SFD, demandes,
  confirmations, reformulations). Commité (`de19bfb`).
- `eval/synthesizer_maliba.py` : connecteur Python vers MALIBA-AI/MalianTTS
  pour la suite `tts`. Commité (`de19bfb`).
- `eval/run_tts_eval.py` : script qui lance `sandbox_eval.run("tts", ...)`
  comparant `facebook/mms-tts-bam` (baseline) et `maliba-malian-tts` (notre
  TTS prod), 92 clips au total.
- **Premier essai (2026-12-12 ~13h14) a échoué** : `memory allocation of
  67055439 bytes failed` — PAS un problème de disque, un problème de RAM.
  Machine à 15,8 Go de RAM totale, seulement 1,1 Go libre au moment du crash
  (modèle MMS-1b-all, ~4 Go, n'a pas pu se charger). Un processus Python de
  l'utilisateur (`python -m scripts.evaluate --ffr .tmp_ffr/ffr_pairs.csv
  --n 200`, ~3,3 Go de RAM) tournait en parallèle — **ne jamais le tuer sans
  demander**, ce n'est pas lié à ce projet.
- **Une tâche planifiée (cron one-shot, côté session Claude uniquement, donc
  perdue si la session se termine) est programmée pour ~14h53 le 2026-12-12**
  pour revérifier la RAM libre et relancer `python eval/run_tts_eval.py` si
  possible. Si cette tâche ne s'est jamais déclenchée (session fermée avant),
  relancer manuellement : vérifier la RAM libre (`Get-CimInstance
  Win32_OperatingSystem`), puis `cd` dans le repo et exécuter
  `python eval/run_tts_eval.py` (idéalement avec quelques Go de RAM libres,
  sinon basculer sur Google Colab avec `notebooks/evaluate-tts.ipynb` du repo
  `ai-sandbox-evals`, en uploadant `eval/tts_bambara.csv` et en collant
  `eval/synthesizer_maliba.py` dans la cellule 4b).
- Une fois le run terminé : lire `runs/bm-tts/report.html`, organiser le test
  d'écoute à l'aveugle avec 2-3 locuteurs natifs (`runs/bm-tts/review/`),
  puis archiver `runs/bm-tts/` pour la soumission du 7 janvier.

## 4. Autre chantier GAIC en parallèle (administratif, pas technique)

Fadima a transféré (2026-12-09) un message Airtable automatisé : la facture
et le "PoD" (preuve de livraison) soumis étaient au mauvais format, deux
modèles Google Docs fournis pour les corriger, resoumission des deux
documents ensemble requise. **Statut inconnu au moment de la rédaction** — à
vérifier avec Fadima si c'est réglé.

## 5. Dossier de présentation pour partenaires/financeurs — déjà livré

Construit le 2026-12-09, dans
`C:\Users\HomePC\Documents\GAI-GERME\ngoni-nana-presentation\` et zippé en
`C:\Users\HomePC\Documents\GAI-GERME\NGONI_NANA_Dossier_Presentation.zip`
(~1,96 Mo). Contient : un scénario Word complet (18 diapositives, notes
orateur, 2 pauses démo en direct), les logos N'GONI NANA + ABIC, 5 captures
d'écran réelles (brutes + en mockup de téléphone), et `LISEZMOI_IA.md` — les
instructions pour l'IA qui montera le diaporama final (charte graphique,
usage des logos, et surtout une section "ce qu'il ne faut pas changer" sur
l'exactitude du contenu technique). Une copie de ce `LISEZMOI_IA.md` est
incluse dans ce même dossier de contexte.

Points de vigilance déjà documentés dans ce README (à ne pas re-découvrir) :
deux captures d'écran modifiées pour la confidentialité (nom/photo réels
remplacés par la persona démo "Fatoumata", écran Profil exclu), logos
partenaires (A+ Alliance, Code for Africa, Women at the Table) absents et à
récupérer officiellement, docx seulement validé structurellement (pas de
rendu visuel possible, pas de LibreOffice/pandoc sur cette machine).

## 6. Mémoire accumulée (pistes, décisions, contexte) — fichiers inclus dans ce dossier

Ces fichiers viennent du système de mémoire persistante de Claude
(`C:\Users\HomePC\.claude\projects\...\memory\`), copiés ici pour qu'une
autre IA (sans accès à cette mémoire) en ait le contenu :

- `memoire_gaic_echeances_eval_technique_jan2027.md` — version détaillée de
  la section 3 ci-dessus (échéances, exigences, erreurs déjà corrigées).
- `memoire_piste_maliba_llm_bambara.md` — 1er LLM open-source bambara, jamais
  testé, piste pour dépasser l'échec de 42 modèles généralistes essayés.
- `memoire_video_formation_voix_bambara.md` — 4 voix TTS masculines retenues
  pour les vidéos de formation (Amadou/Ibrahima/Moussa/Seydou), aucune voix
  féminine IA disponible à ce jour (cohérent avec la difficulté mentionnée à
  l'équipe GAIC le 2026-12-08 : voix féminine TTS pas assez adaptée,
  enregistrement interne en cours pour contourner).
- `memoire_menu_9_items_ngoni_nana.md` — détail des mots bambara reçus de
  Fadima pour les items 4-12 du menu, risque de collision à l'oral
  ("juru").
- `memoire_auth_biometrie_voix_en_attente.md` — empreinte digitale et
  reconnaissance vocale envisagées pour remplacer le code PIN, mises en
  attente (2026-11-30), le PIN reste la méthode principale.

## 7. Comment travailler avec Mohamed (pour une autre IA)

- Il communique en français, parfois en majuscules/phrases courtes par
  impatience ou urgence — ce n'est pas un signal d'insatisfaction.
- Il valide volontiers des décisions autonomes réversibles (ex. anonymiser
  une capture d'écran) si elles sont ensuite expliquées clairement, plutôt
  que de tout bloquer sur des questions.
- Il travaille souvent avec le téléphone Android branché en direct (ADB/CDP)
  pour tester en conditions réelles plutôt que sur un émulateur.
- Beaucoup de contenu bambara dans ce projet est marqué "pas validé par une
  personne bambaraphone" dans le code (voir les docstrings de
  `messages_bambara.py`) — ne jamais présenter ce contenu comme définitif à
  un partenaire externe sans ce rappel.
- Cette machine Windows est **ressource-contrainte** : disque et RAM
  limités (un nettoyage de disque a déjà été fait le 2026-12-09, un blocage
  RAM vient d'arriver le 2026-12-12). Vérifier l'espace/la RAM disponibles
  avant toute opération lourde (build Android, installation de gros paquets
  Python comme torch/transformers, téléchargement de modèles).
