# Modèles TTS (synthèse vocale) pour le bambara — inventaire

## Qui a créé MALIBA-AI ? Organisation, financement, architecture, voix disponibles, feuille de route voix féminine ?

### Takeaway
MALIBA-AI est une initiative communautaire bénévole (pas une entreprise financée officiellement identifiable), sans fondateur nommé publiquement de façon certaine — un CV en ligne associé au pseudonyme GitHub "sudoping01" se revendique fondateur. Le TTS "officiel" MALIBA-AI/bambara-tts est basé sur Spark-TTS (modèle LLM-based, fondation Qwen2.5, ~0.5B paramètres), propose 10 voix nommées (aucune indiquée explicitement comme féminine), licence non-commerciale, et aucune feuille de route publique pour une voix féminine n'a été trouvée. Attention : le Space distant utilisé par le projet (`https://maliba-ai-maliantts.hf.space`, nommé "MalianTTS") semble en réalité reposer sur un modèle différent — un fine-tuning de Meta MMS/VITS — et non sur le modèle Spark-TTS "bambara-tts" gated ; les deux coexistent sous l'organisation MALIBA-AI et il ne faut pas les confondre.

### Cited Findings
- Page de présentation MALIBA-AI : initiative "communautaire", nom = "Mali Ba" (grand Mali) + IA, motto "No Malian Left Behind", se décrit comme indépendante, "libre de toute influence externe", sans financeur ni sponsor mentionné — [MALIBA-AI README](https://maliba-ai-readme.static.hf.space/README.md)
- Un CV personnel en ligne associé au pseudo GitHub "sudoping01" se présente comme fondateur de MALIBA-AI et co-fondateur de Djelia, et développeur principal du LLM MALIBA-LLM et du TTS bambara — [sudoping01 CV](https://sudoping01.github.io/resume) (lien non vérifié directement, trouvé via recherche web)
- Le SDK PyPI `maliba-ai` crédite une "Maliba-AI Engineering Team" (contact@maliba-ai.com, site maliba-ai.com) et un mainteneur unique listé sur PyPI (sudoping01) — [PyPI maliba-ai](https://pypi.org/project/maliba-ai/)
- Modèle `MALIBA-AI/bambara-tts` : architecture = Spark-TTS (SparkAudio/Spark-TTS-0.5B), fondation Qwen2.5, ~500M paramètres (F32) — [HF MALIBA-AI/bambara-tts](https://huggingface.co/MALIBA-AI/bambara-tts)
- Ce modèle liste 10 locuteurs nommés : Adama, Moussa, Bourama, Modibo, Seydou, Amadou, Bakary, Ngolo, Ibrahima, Amara — aucun genre n'est précisé sur la fiche, et tous les noms listés sont des prénoms masculins maliens courants — [HF MALIBA-AI/bambara-tts](https://huggingface.co/MALIBA-AI/bambara-tts)
- Licence du modèle : "MALIBA-AI Research Licence" (non-commercial), tag HF = CC-BY-NC-SA-4.0 (incohérence de nommage entre le texte et le tag) ; accès gated (partage d'informations de contact requis) — [HF MALIBA-AI/bambara-tts](https://huggingface.co/MALIBA-AI/bambara-tts)
- Sortie audio : 16 kHz, 16-bit PCM, mono. Auto-évaluation revendiquée : MOS 4.2, naturalité 4.1, similarité de locuteur "élevée" (chiffres auto-déclarés, non audités par un tiers) — [HF MALIBA-AI/bambara-tts](https://huggingface.co/MALIBA-AI/bambara-tts)
- Aucune mention de roadmap ou de voix féminine sur la fiche modèle ; seule mise à jour notée = intégration d'un normalisateur de texte bambara (chiffres, dates, heures) — [HF MALIBA-AI/bambara-tts](https://huggingface.co/MALIBA-AI/bambara-tts)
- Le SDK `maliba-ai` (PyPI, licence MIT, v0.1.0 le 11 juin 2025, pré-versions jusqu'à 2.0.0b0 le 20 janvier 2026) liste 5 voix : Adame, Moussa, Bourama, Modibo, Seydou — recommande Bourama comme "la plus stable et précise" pour la production ; aucun genre indiqué ; section "Contributing" invite à soumettre des "enregistrements vocaux additionnels" pour la diversité des voix, sans engagement concret sur une voix féminine — [PyPI maliba-ai](https://pypi.org/project/maliba-ai/)
- Le code source du Space HF `MALIBA-AI/MalianTTS` (celui dont l'URL correspond à `maliba-ai-maliantts.hf.space`, utilisé par le projet) ne charge PAS Spark-TTS : il charge en local, via `transformers`, `VitsModel.from_pretrained("MALIBA-AI/malian-tts", subfolder="models/{lang}")` — donc un modèle VITS distinct nommé `malian-tts`, avec un sous-dossier par langue (bambara, bomu, dogon, pular, songhoy, tamasheq). Le pied de page crédite sudoping01 et indique "fine-tuned on Meta's MMS, CC BY-NC 4.0, non-commercial". Aucune métadonnée de genre de locuteur dans le code — [HF Space MalianTTS app.py](https://huggingface.co/spaces/MALIBA-AI/MalianTTS/blob/7f7805ad29d17d91c330cb8bb127705a78c2812a/app.py)
- Un GGUF de bambara-tts existe pour l'inférence locale type llama.cpp : `MALIBA-AI/bambara-tts-gguf` — [HF bambara-tts-gguf](https://huggingface.co/MALIBA-AI/bambara-tts-gguf)
- Un Space public de démo distinct, `MALIBA-AI/BambaraText2Speech`, est qualifié d'"expérimental" — [HF Space BambaraText2Speech](https://huggingface.co/spaces/MALIBA-AI/BambaraText2Speech/blob/main/app.py)

### Inferences
- Le projet utilisateur appelle actuellement très probablement un modèle VITS fine-tuné sur Meta MMS (via le Space `MalianTTS`/`malian-tts`), pas le modèle Spark-TTS `bambara-tts` à 10 voix nommées — à vérifier côté projet si les "4 voix masculines retenues (Amadou/Ibrahima/Moussa/Seydou)" mentionnées dans la mémoire du projet proviennent bien de cette liste Spark-TTS (ces 4 noms apparaissent effectivement dans la liste des 10 locuteurs de `MALIBA-AI/bambara-tts`), ce qui suggère que le Space `MalianTTS` sert peut-être de façade à plusieurs backends, ou que le projet a par le passé utilisé le modèle gated Spark-TTS plutôt que (ou en plus de) le Space actuel.
- Aucune voix est explicitement étiquetée comme féminine dans l'écosystème MALIBA-AI/malian-tts à ce jour ; tous les noms de locuteurs recensés sont masculins.

### Gaps
- Impossible de confirmer l'identité réelle (nom civil) du ou des fondateurs de MALIBA-AI, ni une structure juridique/financement (ONG, association, financement de bailleur) — aucune source officielle (site maliba-ai.com non consulté directement, hors d'atteinte via les outils de recherche utilisés).
- Aucune confirmation officielle du genre des 10 locuteurs de Spark-TTS bambara-tts (déduit seulement des prénoms).
- Aucune feuille de route publique (blog, discussion HF, roadmap GitHub) mentionnant explicitement un projet de voix féminine pour MALIBA-AI/malian-tts n'a été localisée dans le temps imparti.

---

## Autres projets TTS bambara (Hugging Face, GitHub, publications académiques)

### Takeaway
Au moins cinq projets concurrents/alternatifs à MALIBA-AI existent publiquement sur Hugging Face : Meta `facebook/mms-tts-bam` (VITS officiel Meta), `RobotsMali/bam-vits` et dérivés (VITS expérimental, recherche), `oza75/bambara-tts` (XTTS/Coqui, gated), `Danube/bambara-tts` (SpeechT5), et la plateforme `Djelia` (TTS annoncé mais non documenté publiquement). Tous sont soit expérimentaux/non-production, soit sous licence non-commerciale, soit peu documentés.

### Cited Findings
- `facebook/mms-tts-bam` : checkpoint VITS officiel Meta pour le bambara (code ISO 639-3 `bam`), 36.3M paramètres, licence CC-BY-NC 4.0, utilisable via `transformers>=4.33` (`VitsModel` + `AutoTokenizer`), aucune métrique de qualité ni info de genre/locuteur publiée sur la fiche — [HF facebook/mms-tts-bam](https://huggingface.co/facebook/mms-tts-bam)
- `RobotsMali/bam-vits` : VITS expérimental multi-locuteurs (20 embeddings de locuteurs, IDs 0–19 non mappés à des noms/genres), adapté depuis un checkpoint anglais VCTK, entraîné sur le corpus AfVoices (`RobotsMali/afvoices-notag`, parole spontanée bruitée collectée pour l'ASR, pas pour le TTS), 39.6M paramètres, licence CC-BY-4.0. Les auteurs qualifient eux-mêmes le modèle de "substantially undertrained" (200 epochs vs ~200 000 steps de référence), sans évaluation MOS — prononciation instable, bruit, sorties parfois inintelligibles. Code source : `RobotsMali-AI/vits-bam` — [HF RobotsMali/bam-vits](https://huggingface.co/RobotsMali/bam-vits)
- Variante `RobotsMali/bam-vits-fintech` : continuation entraînée sur un corpus mono-locuteur de 800 phrases lues sur le thème finance — à but de recherche sur l'adaptation de domaine — [source web search, non re-vérifiée par fetch direct]
- `oza75/bambara-tts` : dépôt gated, créateur individuel "oza75" (pas d'organisation nommée), projet visant à donner accès à la connaissance mondiale aux locuteurs bambara sans barrière de langue ; couvre bambara/français/anglais ; dataset associé ≈275k entrées (mis à jour 18 janvier 2025) ; fiche modèle peu documentée (pas d'architecture précisée sur la fiche modèle elle-même, pas de métrique, pas de genre de voix) ; a 5 "likes", aucun Inference Provider actif, avertissement de parsing JSON invalide dans `config.json` — [HF oza75/bambara-tts](https://huggingface.co/oza75/bambara-tts)
- Un commit du dépôt `oza75/bambara-tts` contient une configuration Coqui XTTS v2 (`GPT_XTTS_v2.0_BAM_FT`, daté avril 2024, langue "bm") — c'est la seule trace d'un fine-tuning Coqui XTTS pour le bambara trouvée ; le commit ne documente aucun résultat d'évaluation — [HF commit oza75/bambara-tts](https://huggingface.co/oza75/bambara-tts/commit/4b6aadec141304c34027dc40466a932352b868a9)
- Le dataset d'entraînement `oza75/bambara-tts` crédite "Mali Pense" comme fournisseur des sources textuelles — [source: résultats de recherche web, résumé agrégé]
- `Danube/bambara-tts` : modèle basé sur SpeechT5 fine-tuné pour le bambara ; fiche modèle quasi vide, générée automatiquement, sans détails d'évaluation — [HF Danube/bambara-tts] (page non fetchée directement, info via résultats de recherche)
- Djelia (plateforme distincte, `huggingface.co/djelia`) : se positionne sur ASR, NLP et génération de texte bambara/français/anglais ; la page README publique ne mentionne PAS de capacité TTS documentée malgré des mentions tierces (ProductHunt, agrégateurs) suggérant une offre "transcription, traduction et text-to-speech" — contact via support@djelia.cloud pour collaboration, aucun détail technique public sur un éventuel TTS — [Djelia README](https://djelia-readme.static.hf.space/README.md)
- Dataset `djelia/bambara-audio` : gated, décrit comme ressource audio bambara complète pour la recherche, avec métadonnées de locuteur issues de diarisation PyAnnote (donc attribution de locuteur automatique, non vérifiée manuellement) — [source: résultats de recherche web]
- Aucun modèle Masakhane dédié au TTS bambara n'a été trouvé : le corpus BibleTTS de Masakhane couvre 10 langues (Akuapem Twi, Asante Twi, Chichewa, Ewe, Hausa, Kikuyu, Lingala, Luganda, Luo, Yoruba) et n'inclut pas le bambara — [recherche web, Masakhane BibleTTS Interspeech2022]
- Pas de modèle Coqui TTS communautaire bambara "officiel"/packagé trouvé au-delà de la config XTTS isolée mentionnée ci-dessus — [recherche web ciblée "Coqui TTS bambara"]
- Langue proche à signaler : `goaicorp/dyu-mms-tts` existe pour le dioula/dyula (langue mandingue proche du bambara, forte intercompréhension), basé également sur MMS — piste possible d'inspiration/adaptation mais pas directement utilisable pour du bambara — [résultat de recherche, titre de page HF, non vérifié en détail]

### Inferences
- L'écosystème bambara TTS est fragmenté entre plusieurs petites équipes/individus (MALIBA-AI, RobotsMali AI4D Lab, oza75, Djelia), toutes partant de la même poignée de corpus de base (MMS/VITS ou Spark-TTS/XTTS), sans consolidation ni modèle de référence clairement supérieur aux autres en qualité démontrée publiquement.
- Aucun de ces projets n'offre aujourd'hui de voix explicitement féminine prête à l'emploi.

### Gaps
- Qualité comparative réelle (MOS indépendant, tests d'écoute) entre MALIBA-AI, RobotsMali/bam-vits, oza75/bambara-tts, et Meta MMS : aucune évaluation tierce comparative trouvée ; seules les auto-déclarations de MALIBA-AI (MOS 4.2) existent, non auditées.
- Détails techniques de Djelia TTS (s'il existe réellement en service) : non documentés publiquement dans les sources consultées.
- Statut exact et paternité de `Danube/bambara-tts` (SpeechT5) : non vérifié par fetch direct, info de seconde main uniquement.

---

## Meta MMS-TTS couvre-t-il le bambara ? Qualité, auto-hébergement ?

### Takeaway
Oui : Meta MMS-TTS inclut un checkpoint bambara officiel (`facebook/mms-tts-bam`), basé sur VITS, léger (36.3M paramètres), facilement auto-hébergeable y compris sur CPU grâce à sa petite taille, mais sans aucune évaluation de qualité spécifique au bambara publiée, et sous licence non-commerciale (CC-BY-NC 4.0). C'est la base de plusieurs des modèles "alternatifs" déjà recensés (dont le Space MalianTTS de MALIBA-AI lui-même).

### Cited Findings
- MMS couvre 1 107 langues pour l'ASR et le TTS selon le papier de recherche Meta — [Meta MMS paper](https://research.facebook.com/file/6486163864750413/Scaling-Speech-Technology-to-1,000+-Languages.pdf)
- Checkpoint dédié bambara : `facebook/mms-tts-bam`, architecture VITS (encodeur de texte Transformer, décodeur type HiFi-GAN, prédicteur de durée stochastique), 36.3M paramètres en F32/Safetensors, utilisable via `transformers>=4.33` avec `VitsModel`/`AutoTokenizer`, sortie exploitable directement en `.wav` via `scipy.io.wavfile.write` — [HF facebook/mms-tts-bam](https://huggingface.co/facebook/mms-tts-bam)
- Licence : CC-BY-NC 4.0 (non-commercial) — [HF facebook/mms-tts-bam](https://huggingface.co/facebook/mms-tts-bam)
- Aucune métrique de qualité (MOS, intelligibilité) spécifique au bambara publiée sur la fiche ; genre de la voix non précisé (vraisemblablement mono-locuteur, comme c'est l'approche standard MMS "un checkpoint VITS par langue") — [HF facebook/mms-tts-bam](https://huggingface.co/facebook/mms-tts-bam)
- Le Space `MALIBA-AI/MalianTTS` (celui utilisé par le projet, `maliba-ai-maliantts.hf.space`) charge en réalité un modèle VITS "fine-tuned on Meta's MMS" (`MALIBA-AI/malian-tts`), confirmant que MMS est déjà, indirectement, à la racine du pipeline TTS actuel du projet — [code app.py du Space](https://huggingface.co/spaces/MALIBA-AI/MalianTTS/blob/7f7805ad29d17d91c330cb8bb127705a78c2812a/app.py)
- Aucun "Inference Provider" hébergé n'est actuellement proposé pour ce modèle sur Hugging Face (donc pas d'API managée gratuite immédiate ; il faut l'auto-héberger ou le faire tourner soi-même via `transformers`) — [HF facebook/mms-tts-bam](https://huggingface.co/facebook/mms-tts-bam)

### Inferences
- Avec seulement ~36M paramètres, `facebook/mms-tts-bam` est largement assez léger pour tourner en inférence CPU en temps quasi réel sur un serveur standard (ordre de grandeur bien inférieur à Spark-TTS 0.5B ou à XTTS) — c'est une inférence raisonnable au vu de la taille, mais aucun benchmark CPU précis (latence, RTF) n'a été trouvé pour confirmer un chiffre exact.
- Puisque MALIBA-AI/malian-tts est déjà un fine-tuning de MMS, l'intérêt d'ajouter directement `facebook/mms-tts-bam` "brut" en parallèle est limité pour la voix masculine ; son intérêt principal serait comme base pour entraîner soi-même une voix féminine bambara (fine-tuning VITS sur un corpus féminin dédié), vu sa légèreté et son architecture mono-locuteur bien documentée.

### Gaps
- Aucun chiffre de latence/RTF (real-time factor) CPU mesuré trouvé pour `mms-tts-bam`.
- Aucune évaluation d'intelligibilité ou de naturalité spécifique au bambara (par un tiers) n'a été localisée — seule l'architecture générique MMS est documentée.

---

## Autres initiatives TTS pour langues africaines à faibles ressources (Masakhane, Coqui communautaire, autres) — couverture ou adaptabilité au bambara

### Takeaway
Masakhane n'a pas de couverture bambara pour le TTS (son corpus BibleTTS couvre 10 autres langues africaines) ; le récent corpus Google/WAXAL (WaxalNLP) est une piste prometteuse — multilingue africain avec un volet TTS équilibré en genre (36 hommes/36 femmes au total) — mais sa couverture précise du bambara n'a pas pu être confirmée avec les outils disponibles. Aucun modèle Coqui TTS bambara "officiel" packagé n'existe, seulement une configuration XTTS isolée et non documentée.

### Cited Findings
- Masakhane BibleTTS (Interspeech 2022) : 10 langues africaines (Akuapem Twi, Asante Twi, Chichewa, Ewe, Hausa, Kikuyu, Lingala, Luganda, Luo, Yoruba), licence CC-BY-SA — bambara absent — [Masakhane BibleTTS paper](https://www.lsv.uni-saarland.de/wp-content/uploads/2022/07/Interspeech2022_BibleTTS.pdf)
- Corpus WAXAL (arXiv 2602.02734, publié par/avec Google) : volet TTS basé sur 72 participants communautaires (36 hommes, 36 femmes), ~235 heures d'audio TTS au total sur un ensemble de langues (chiffres incohérents entre l'introduction du papier — "10 langues, >180h" — et le Tableau 1 — "13 langues, ~235h" — à vérifier directement sur la fiche du dataset), publié sous licence permissive CC-BY-4.0 sur `huggingface.co/datasets/google/WaxalNLP` — [WAXAL paper](https://arxiv.org/html/2602.02734v3)
- La couverture précise du bambara dans WAXAL n'a pas pu être confirmée depuis le texte du papier (les détails par langue sont dans une figure image non lisible par l'outil de fetch utilisé) — [WAXAL paper](https://arxiv.org/html/2602.02734v3)
- Aucun modèle Coqui TTS bambara packagé/documenté trouvé ; seule trace = une configuration d'entraînement XTTS v2 isolée dans l'historique de commits du dépôt `oza75/bambara-tts`, sans poids ni évaluation documentés — [HF commit oza75/bambara-tts](https://huggingface.co/oza75/bambara-tts/commit/4b6aadec141304c34027dc40466a932352b868a9)
- Le papier "Dealing with the Hard Facts of Low-Resource African NLP" (arXiv 2511.18557) référence en liens (sans discussion textuelle extractible) les dépôts oza75 et RobotsMali, confirmant que ces projets sont repérés dans la littérature académique sur le NLP africain à faibles ressources, mais sans contenu d'analyse qualité extrait par l'outil de fetch utilisé (PDF difficile à parser) — [arXiv 2511.18557](https://www.arxiv.org/pdf/2511.18557)

### Inferences
- WAXAL/WaxalNLP, étant équilibré en genre et sous licence permissive (CC-BY-4.0, donc réutilisation commerciale possible contrairement à MMS/MALIBA-AI qui sont NC), est la piste la plus prometteuse identifiée pour obtenir des données vocales féminines bambara en vue d'un fine-tuning — SI le bambara y est effectivement couvert, ce qui reste à confirmer directement sur la fiche HF du dataset.
- Le fait que RobotsMali AI4D Lab et son corpus AfVoices (financé/supporté par IDRC/CRDI selon un résultat de recherche sur "robotsmali ai4d lab") existent suggère un écosystème de recherche actif autour du bambara à l'Université ou institut malien, mais leurs locuteurs actuels (20 IDs anonymes) ne sont pas étiquetés par genre — un ré-étiquetage manuel du corpus AfVoices pourrait potentiellement isoler des locutrices existantes si certaines des 20 voix sont déjà féminines (non vérifié).

### Gaps
- Couverture bambara exacte de WAXAL/WaxalNLP (nombre d'heures, nombre de locuteurs/locutrices) : non confirmée — nécessite de consulter directement `huggingface.co/datasets/google/WaxalNLP` (non fait, hors budget d'outils de cette recherche).
- Aucune autre initiative "Masakhane-like" bambara-spécifique identifiée au-delà de ce qui précède.

---

## Corpus de parole bambara avec locuteurs/locutrices identifié·e·s par genre, utilisables pour entraîner une voix féminine

### Takeaway
Aucun corpus bambara public et correctement étiqueté par genre n'a été identifié avec certitude dans le temps de recherche imparti. Le corpus RobotsMali AfVoices a 20 locuteurs anonymisés sans étiquette de genre documentée ; le dataset oza75/bambara-tts utilise un clustering automatique (HDBSCAN) des embeddings de locuteurs — explicitement qualifié de "faillible" par ses propres auteurs — sans étiquette de genre non plus ; Djelia/bambara-audio utilise une diarisation automatique (PyAnnote) également sans confirmation de genre. WAXAL est équilibré en genre au niveau global mais sa couverture bambara reste à vérifier.

### Cited Findings
- `RobotsMali/afvoices-notag` : parole spontanée bruitée collectée à l'origine pour l'ASR (pas pour le TTS), 20 locuteurs identifiés seulement par ID numérique (0–19), pas de métadonnée de genre documentée sur la fiche consultée — [HF RobotsMali/bam-vits](https://huggingface.co/RobotsMali/bam-vits)
- `oza75/bambara-tts` (dataset) : identité des locuteurs déduite par clustering d'embeddings (algorithme HDBSCAN), les auteurs précisant eux-mêmes que "ce clustering n'est pas infaillible" — aucune étiquette de genre mentionnée — [résultats de recherche web ciblée, résumé agrégé de la fiche dataset]
- `djelia/bambara-audio` : clips issus de YouTube, métadonnées de locuteur obtenues par diarisation PyAnnote (automatique) ; dataset gated, décrit comme adapté à l'ASR et au TTS, mais sans confirmation d'étiquetage de genre — [résultats de recherche web ciblée]
- WAXAL/WaxalNLP : 36 hommes et 36 femmes au total sur l'ensemble du corpus TTS multilingue (toutes langues confondues), licence CC-BY-4.0 — couverture bambara précise non confirmée — [arXiv WAXAL paper](https://arxiv.org/html/2602.02734v3)
- "African Next Voices" (ANV) Bambara : mentionné dans les résultats de recherche comme un corpus bambara, mais explicitement qualifié d'orienté ASR, avec une distribution de locuteurs non équilibrée par genre — aucun lien direct vérifié par fetch — [résultat de recherche web, non vérifié directement]
- Jeli-ASR : corpus de 30h de narrations de griots (genre des locuteurs non précisé dans les résultats trouvés), orienté ASR — [résultat de recherche web, non vérifié directement]

### Inferences
- Pour obtenir une voix féminine bambara de qualité, les options réalistes identifiées sont, par ordre de faisabilité : (1) vérifier et exploiter WAXAL/WaxalNLP si le bambara y est couvert avec des locutrices identifiées (licence permissive, donc fine-tuning VITS/MMS possible sans contrainte commerciale) ; (2) ré-analyser manuellement le corpus AfVoices de RobotsMali pour repérer si certains des 20 IDs correspondent à des locutrices (nécessiterait d'écouter les échantillons) ; (3) solliciter directement MALIBA-AI, RobotsMali ou Djelia (tous actifs et contactables) pour un enregistrement dédié d'une voix féminine, étant donné qu'aucun ne semble avoir aujourd'hui cette ressource en interne de façon déclarée.
- Aucune solution "clé en main" (voix féminine bambara pré-entraînée, prête à appeler via API) n'existe à ce jour dans l'écosystème public recensé — toute voix féminine nécessiterait soit un fine-tuning sur corpus existant à vérifier/ré-étiqueter, soit une collecte de données dédiée.

### Gaps
- Aucune confirmation définitive de l'existence d'un corpus bambara public avec locutrices clairement identifiées et exploitables immédiatement pour un fine-tuning TTS.
- Impossible de vérifier dans le temps imparti si WAXAL inclut effectivement le bambara (nécessiterait de consulter directement la fiche dataset `google/WaxalNLP` sur Hugging Face).
