# Inventaire des modèles ASR (reconnaissance vocale) pour le bambara

Contexte : le projet utilise déjà `RobotsMali/soloni-be-kalan-v0` (NeMo, EncDecHybridRNNTCTCBPEModel, inférence CPU sur petit VPS). Ces notes couvrent tout ce qui existe D'AUTRE, pour comparaison.

## Quels modèles ASR bambara existent sur Hugging Face (RobotsMali et autres) ?

### Takeaway
RobotsMali est l'organisation la plus active et a publié de nombreuses variantes/versions (QuartzNet, puis une lignée FastConformer-TDT-CTC appelée "Soloni"/"Soloba"), toutes en licence ouverte (CC-BY-4.0) et open-source ; un benchmark indépendant de février 2026 place ces modèles RobotsMali en tête des systèmes open-source, devant les géants multilingues (MMS, Meta Omnilingual ASR, Whisper, NVIDIA Canary/Parakeet), mais derrière deux modèles propriétaires de la startup Djelia. Le modèle déjà utilisé par le projet (`soloni-be-kalan-v0`) est un dérivé fine-tuné sur un corpus de lecture enfantine, distinct de la lignée principale « soloni-114m-tdt-ctc-v* » benchmarkée.

### Cited Findings
- Le modèle actuellement utilisé, `RobotsMali/soloni-be-kalan-v0`, est une architecture Hybrid FastConformer-TDT-CTC de 114M paramètres, fine-tunée depuis `RobotsMali/soloni-114m-tdt-ctc-v2` (qui dérive de `nvidia/parakeet-tdt_ctc-110m`), sur 45,6h du corpus `RobotsMali/an-be-kalan-bench` (1,6h de lecture propre + 44h de lecture multi-locuteurs/enfants). WER rapporté : 22,0% (branche CTC) vs 42,0% pour le modèle de base, sur le "An be Kalan Children's Reading Benchmark" (CER 8,0% vs 15,0%). Licence CC-BY-4.0. — [Model card](https://huggingface.co/RobotsMali/soloni-be-kalan-v0)
- La lignée principale "Soloni" (FastConformer-TDT-CTC, 114M) a plusieurs versions v0 à v3 ; `soloni-114m-tdt-ctc-v0` (37h d'entraînement, dont 87% issus de Jeli-ASR, 16 296 steps NeMo) rapporte WER 40,56%/CER 22,01% (CTC) ou WER 36,58%/CER 21,41% (TDT) sur son propre set "Bam ASR Early", et WER 40,75%/47,10% sur "Nyana Eval" selon le décodeur. Licence CC-BY-4.0. — [Model card soloni-114m-tdt-ctc](https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc)
- Il existe aussi une lignée "Soloba" plus grosse (0.6B paramètres, CTC), versions v0 à v3, et une ancienne lignée QuartzNet 15x5 (fine-tune d'un QuartzNet français NVIDIA, ~37h d'entraînement majoritairement issues de Jeli-ASR), versions v0 à v2, toutes en CC-BY-4.0/open-source. — [Benchmark AfricaNLP 2026](https://arxiv.org/html/2602.09785v1)
- Sur le benchmark indépendant AfricaNLP 2026 (1h de constitution malienne lue en studio, 500 utterances), classement des modèles RobotsMali : `soloba-ctc-0.6b-v3` (WER 46,76%, CER 16,02%, combiné 30,66% — 3e sur 37), `soloni-114m-tdt-ctc-v3` (WER 48,32%, CER 14,81%, combiné 30,77% — 4e), `soloni-114m-tdt-ctc-v2` (combiné 31,70%), `soloba-ctc-0.6b-v0.5` (31,81%), `soloba-ctc-0.6b-v2` (31,89%), jusqu'aux versions les plus anciennes nettement moins bonnes (`stt-bm-quartznet15x5-v0`, combiné 49,32%). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- `anbekalanNet` est explicitement marqué comme modèle legacy/déprécié sur sa page Hugging Face. — [Model page](https://huggingface.co/RobotsMali/anbekalanNet)
- Deux modèles propriétaires de la startup malienne **Djelia** (plateforme IA dédiée au bambara, transcription/traduction/TTS, lancée en avril 2025) dominent le classement global : `djelia/asr-v2` (WER 47,50%, CER 13,56%, combiné 29,73% — 1er sur 37) et `djelia/asr-v1` (WER 48,56%, CER 13,00%, combiné 29,94% — 2e). Ce sont les meilleurs scores combinés toutes catégories, mais en licence propriétaire (non accessible librement). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1); [Djelia / Product Hunt](https://www.producthunt.com/products/djelia)
- Djelia héberge aussi un fine-tune Whisper large-v2 + LoRA (`djelia/bm-whisper-large-v2-lora`), WER 59,17%/CER 25,85%, combiné 41,72%, moins performant que leurs modèles ASR dédiés. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- D'autres équipes ont aussi des modèles bambara sur HF, moins bien classés : `sudoping01/bambara-asr-v2` (combiné 37,88%), `MALIBA-AI/bambara-asr-v1` (combiné 38,78%, open-source), `Panga-Azazia/bambara-asr*` (plusieurs variantes, combiné 40,59% à 44,01%), `sudoping01/maliba-asr-v0` (combiné 82,73%, très faible). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Corpus d'entraînement bambara disponibles : Jeli-ASR (2022, corpus ouvert fondateur, base de beaucoup des modèles RobotsMali), un dataset "African Next Voices" de 612h publié fin 2025, et un corpus radio malien "Kunkado" de 160h (arXiv:2512.19400). — [arXiv:2511.18557](https://arxiv.org/html/2511.18557v1); [arXiv:2512.19400](https://arxiv.org/pdf/2512.19400v1)

### Inferences
- Le modèle du projet (`soloni-be-kalan-v0`) est optimisé pour un cas d'usage spécifique (lecture d'enfants/littérature claire) et n'a pas été inclus tel quel dans le benchmark comparatif AfricaNLP 2026 — ses chiffres de WER (22%) ne sont donc pas directement comparables à ceux du classement général (qui porte sur de la parole adulte lue, conditions studio). Une évaluation du projet sur le même jeu de test (constitution malienne) serait nécessaire pour une comparaison honnête.
- Les versions "v3" les plus récentes de `soloni-114m-tdt-ctc` et `soloba-ctc-0.6b` semblent être des alternatives ouvertes crédibles à tester en remplacement ou complément du modèle actuel, puisqu'elles sont déjà en tête des systèmes open-source sur un benchmark indépendant.

### Gaps
- Aucune date de publication précise (mois/année) n'est indiquée sur les pages HF pour la plupart des modèles RobotsMali (seulement "last updated" sans année dans certains cas).
- Pas de détail trouvé sur la taille exacte en Mo/Go des checkpoints (utile pour l'estimation RAM/latence CPU), ni sur le nombre de téléchargements pour la plupart des modèles autres que `soloni-114m-tdt-ctc-v0` (75/mois).
- Licence et conditions d'accès exactes des modèles Djelia (`asr-v1`, `asr-v2`) non confirmées au-delà de "propriétaire" — pas trouvé si une API payante ou gratuite y donne accès.

## Meta MMS couvre-t-il le bambara ? Quelle performance rapportée ?

### Takeaway
MMS couvre bien le bambara en TTS (checkpoint public `facebook/mms-tts-bam`), et son modèle ASR généraliste `facebook/mms-1b-all` (1B paramètres, confirmé évalué) obtient WER 61,06% / CER 14,71% sur le benchmark indépendant AfricaNLP 2026 — nettement moins bon que les modèles bambara dédiés (WER ~47-49%) mais bien meilleur que Whisper générique.

### Cited Findings
- Meta décrit MMS comme couvrant la reconnaissance et synthèse vocale pour 1 107 langues, et l'identification de langue pour plus de 4 000 langues. — [Meta AI blog MMS](https://ai.meta.com/blog/multilingual-model-speech-recognition/)
- Un checkpoint TTS bambara officiel existe : `facebook/mms-tts-bam`. — [HF facebook/mms-tts-bam](https://huggingface.co/facebook/mms-tts-bam)
- Sur le benchmark AfricaNLP 2026 (1h constitution malienne, 500 utterances, conditions studio), `facebook/mms-1b-all` obtient WER 61,06%, CER 14,71%, score combiné 36,78% — classé 9e sur 37 modèles testés, open-source, loin derrière les modèles bambara dédiés (~30-31% combiné) mais bien devant tous les Whisper testés. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Le papier note : « même une quantité négligeable de données bambara dans l'entraînement peut radicalement changer ces chiffres », en comparant MMS aux modèles sans aucune donnée bambara (comme Whisper). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Meta a depuis publié un successeur, Omnilingual ASR (2025), basé sur un encodeur wav2vec2 scalé jusqu'à 7B paramètres avec décodeurs CTC ou LLM ; les variantes `omniASR_LLM_300M` à `omniASR_LLM_7B` et `omniASR_CTC_1B_v2` à `omniASR_CTC_7B` sont aussi testées dans le même benchmark bambara : la meilleure (`omniASR_LLM_7B`, 7,8 milliards de paramètres) atteint un score combiné de 37,70% (WER 62,57%, CER 15,08%) — comparable à MMS mais toujours bien derrière les modèles bambara dédiés, malgré une taille ~8x plus grande. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1); [Meta blog Omnilingual ASR](https://ai.meta.com/blog/omnilingual-asr-advancing-automatic-speech-recognition/)

### Inferences
- MMS/Omnilingual ASR sont des choix raisonnables comme "fallback" généraliste (ils gèrent nativement le bambara sans fine-tuning), mais pour ce projet où un modèle bambara dédié CPU-only est déjà en place et mieux classé, il n'y a pas d'argument de performance pour basculer vers MMS ou Omnilingual ASR — seulement un éventuel intérêt de robustesse/couverture si le domaine audio change (bruit, accents non couverts par les corpus RobotsMali).

### Gaps
- Pas trouvé de WER MMS spécifique au bambara publié par Meta lui-même (seulement via le benchmark indépendant tiers).
- Pas de confirmation si le dataset d'entraînement MMS contient réellement des données parole bambara annotées ASR (vs seulement TTS/LID) — à vérifier dans le papier MMS original si besoin.

## Whisper (OpenAI) a-t-il été fine-tuné sur le bambara ? Benchmarks vs modèles spécialisés ?

### Takeaway
Whisper de base (toutes tailles, non fine-tuné) est très mauvais en bambara — WER >100% sur le benchmark indépendant, en raison d'hallucinations dans d'autres langues/écritures (birman, arabe). Plusieurs fine-tunes communautaires existent (oza75, Djelia, YMEA, whisper-bambara-sts) avec des WER très variables selon le jeu de test (de ~5% à ~53%, non comparables entre eux), mais un seul (Djelia, fine-tune LoRA de Whisper large-v2) a été inclus dans le benchmark indépendant, où il reste nettement moins bon (combiné 41,72%) que les modèles bambara dédiés non-Whisper.

### Cited Findings
- Sur le benchmark indépendant AfricaNLP 2026, tous les Whisper non fine-tunés testés dépassent 100% de WER : `whisper-large-v2` (WER 106,84%), `whisper-tiny` (112,72%), `whisper-small` (109,97%), `whisper-large-v3` (121,06%), `whisper-medium` (123,18%) — pires scores du classement. Le papier attribue cela à des hallucinations, donnant des exemples de sorties en écriture birmane ou arabe. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- `djelia/bm-whisper-large-v2-lora` (fine-tune LoRA de Whisper large-v2 sur bambara) obtient WER 59,17%, CER 25,85%, combiné 41,72% — nettement amélioré par rapport à Whisper nu, mais toujours moins bon que les modèles RobotsMali/Djelia dédiés non-Whisper (~30-31% combiné). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- `oza75/whisper-bambara-asr-001` ("Whisper Medium Bambara") revendique un WER de ~5,4% sur son propre jeu d'évaluation (taille non précisée), avec tokenizer bambara personnalisé. — [HF oza75/whisper-bambara-asr-001](https://huggingface.co/oza75/whisper-bambara-asr-001)
- `oza75/whisper-bambara-asr-002` revendique un WER de ~53% sur un très petit jeu d'évaluation, explicitement marqué "pour la recherche uniquement". — [HF oza75/whisper-bambara-asr-002](https://huggingface.co/oza75/whisper-bambara-asr-002)
- Le package PyPI `whisper-bambara-sts` (basé sur Whisper Small, licence MIT, support CLI) revendique WER 37,38% / CER 16,45%, entraîné sur ~50h de bambara. — [PyPI whisper-bambara-sts](https://pypi.org/project/whisper-bambara-sts/)
- `YMEA/ASR_whisper_lena_bam-bam_25` est un fine-tune de Whisper medium sur un dataset TTS bambara, mais sa fiche modèle est quasi vide ("More information needed"). — [HF YMEA model](https://huggingface.co/tensorboard/YMEA/ASR_whisper_lena_bam-bam_25)

### Inferences
- Les écarts énormes entre fine-tunes Whisper communautaires (5% à 53% de WER) sur des jeux de test différents et non standardisés rendent ces chiffres non fiables pour une comparaison directe ; seul le chiffre du benchmark indépendant (Djelia LoRA, 59% WER / combiné 41,72%) est crédible pour situer Whisper fine-tuné face aux modèles dédiés.
- Même fine-tuné, Whisper ne semble pas surpasser les architectures CTC/TDT légères spécialisées (RobotsMali, Djelia natif) sur bambara — pas d'argument pour migrer vers Whisper.

### Gaps
- Pas de benchmark indépendant tiers pour `oza75/whisper-bambara-asr-001/002` ni pour `whisper-bambara-sts` — leurs chiffres auto-rapportés ne sont pas vérifiables ni comparables au benchmark AfricaNLP 2026.
- Taille des jeux d'évaluation `oza75` non précisée ("très petit" pour le 002 selon la recherche), ce qui fragilise la fiabilité statistique de leurs WER.

## Google USM / XLS-R (Meta Wav2Vec2) couvrent-ils le bambara ?

### Takeaway
XLS-R a été entraîné sur 128 langues à partir de corpus publics (MLS, CommonVoice, BABEL, VoxLingua107) mais la présence spécifique du bambara dans cette liste n'a pas pu être confirmée directement ; aucune performance bambara rapportée pour XLS-R n'a été trouvée dans le benchmark indépendant AfricaNLP 2026 (absent du classement des 37 modèles). Pour Google USM, aucune information sur une couverture bambara n'a été trouvée.

### Cited Findings
- XLS-R (Meta/Facebook AI) a été pré-entraîné sur près de 500 000 heures de parole publique dans 128 langues, assemblées à partir de MLS, CommonVoice, BABEL et VoxLingua107. — [Meta AI blog XLS-R](https://ai.meta.com/blog/xls-r-self-supervised-speech-processing-for-128-languages/); [arXiv:2111.09296](https://ar5iv.arxiv.org/html/2111.09296)
- Le benchmark indépendant AfricaNLP 2026 sur 37 modèles bambara ne mentionne pas XLS-R dans son classement — absent des résultats disponibles. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Un autre papier (« Benchmarking ASR Models for African Languages », déc. 2025, arXiv:2512.10968) cite XLS-R, wav2vec2, MMS et w2v-BERT comme modèles de référence pour des langues africaines, mais le contenu détaillé (WER par langue/taille de données) n'a pas pu être extrait du PDF brut lors de cette recherche. — [arXiv:2512.10968 (PDF)](https://arxiv.org/pdf/2512.10968)

### Inferences
- Aucune.

### Gaps
- Non confirmé si "bam" (bambara) figure dans les 128 langues de pré-entraînement XLS-R — nécessiterait de consulter le Tableau 1 du papier XLS-R (arXiv:2111.09296) directement, non extrait lors de cette recherche.
- Le contenu complet d'arXiv:2512.10968 (résultats XLS-R/MMS/w2v-BERT par taille de corpus bambara) n'a pas pu être lu : le PDF s'est révélé non extractible par l'outil de récupération web utilisé (flux compressés). Une relecture via la version HTML arXiv ou un outil PDF dédié serait nécessaire pour obtenir les chiffres WER par taille de données mentionnés dans le résumé de recherche initial.
- Aucune information trouvée sur Google USM et le bambara (aucun résultat pertinent dans les recherches effectuées) — à creuser spécifiquement si cette piste est jugée prioritaire.

## Existe-t-il des comparatifs/benchmarks publiés comparant plusieurs modèles ASR bambara ?

### Takeaway
Oui : un benchmark indépendant et standardisé existe, publié en février 2026 par Diallo et al. (atelier AfricaNLP 2026), comparant 37 systèmes ASR bambara (monolingues, multilingues, commerciaux) sur un jeu de test unique — c'est la source la plus complète et la plus récente pour comparer objectivement RobotsMali à toutes les alternatives.

### Cited Findings
- Titre : « Where Are We At with Automatic Speech Recognition for the Bambara Language? », arXiv:2602.09785, soumis le 10 février 2026, accepté à l'atelier AfricaNLP 2026. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Jeu de test : ~1h de constitution malienne traduite et enregistrée en studio par la Direction Nationale de l'Éducation Non Formelle et des Langues Nationales (DNENF-LN), 500 énoncés (492 parole + 8 silence/musique pour tester les hallucinations), un seul locuteur adulte masculin, 99% des énoncés avec SNR ≥ 15 dB (conditions quasi optimales). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Méthodologie de score : texte normalisé en minuscules sans ponctuation, score combiné = 0,5×WER + 0,5×CER. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Conclusion principale du papier : aucun système testé n'atteint la fourchette 5-15% de WER jugée nécessaire pour un déploiement en production ; "les systèmes ASR bambara actuels ne sont pas encore prêts pour un déploiement en production" (traduction). Le papier observe aussi que « un développement ciblé semble plus efficace qu'une dépendance au transfert depuis un entraînement massif multilingue » — les modèles monolingues RobotsMali (114M-600M) battent des systèmes multilingues bien plus gros (Meta Omnilingual ASR jusqu'à 7B, MMS 1B). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Les auteurs précisent que le jeu de test reflète des conditions acoustiques quasi optimales, donc la performance réelle sur le terrain est probablement pire que les chiffres rapportés. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Un leaderboard public accompagne le benchmark (mentionné dans le papier, lien non vérifié indépendamment dans cette recherche). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Un second papier plus large, « Benchmarking Automatic Speech Recognition Models for African Languages » (arXiv:2512.10968, déc. 2025, Nahabwe et al.), couvre plusieurs langues africaines et cite MMS/XLS-R/w2v-BERT/Whisper comme références, mais son contenu bambara détaillé n'a pas pu être extrait (PDF non lisible par l'outil utilisé). — [arXiv:2512.10968](https://arxiv.org/pdf/2512.10968)

### Inferences
- Le benchmark AfricaNLP 2026 (arXiv:2602.09785) est la référence à utiliser pour toute décision de choix de modèle ASR bambara dans le projet — il est le seul comparatif indépendant, standardisé et récent trouvé qui inclut explicitement le modèle actuel de la même famille (lignée "soloni"/"soloba" RobotsMali) côte à côte avec MMS, Omnilingual ASR, Whisper, Djelia, Canary, Parakeet.

### Gaps
- Le leaderboard public exact (URL, mise à jour continue ou figée) n'a pas été vérifié directement.
- Le contenu détaillé d'arXiv:2512.10968 (chiffres WER par taille de corpus pour MMS/XLS-R/w2v-BERT) reste à récupérer via une méthode d'extraction PDF différente.

## Faisabilité d'inférence CPU pour chaque modèle trouvé ?

### Takeaway
Aucune des sources consultées (pages modèles HF, benchmark AfricaNLP 2026) ne documente explicitement la latence CPU ou la faisabilité CPU-only pour un modèle bambara donné ; c'est un angle mort de toute la littérature trouvée. On peut seulement raisonner par architecture/taille de paramètres, à vérifier empiriquement.

### Cited Findings
- Aucune page modèle RobotsMali consultée (`soloni-114m-tdt-ctc`, `soloni-be-kalan-v0`) ne mentionne la faisabilité ou la latence CPU ; elles ne documentent que des soucis liés à CUDA Graphs sur GPU (erreur `RuntimeError: CUDA error: invalid argument` sur certaines combinaisons GPU/CUDA, contournable en désactivant `use_cuda_graph_decoder`). — [Model card soloni-114m-tdt-ctc](https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc); [Model card soloni-be-kalan-v0](https://huggingface.co/RobotsMali/soloni-be-kalan-v0)
- Le benchmark AfricaNLP 2026 (arXiv:2602.09785) ne discute pas la faisabilité d'inférence CPU dans son texte — confirmé absent du contenu extrait. — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)
- Tailles de paramètres connues (facteur dominant pour la charge CPU) : modèles RobotsMali/Djelia dédiés 114M à 600M (lignées Soloni/Soloba) ; `facebook/mms-1b-all` 1B ; Meta Omnilingual ASR CTC/LLM de 300M à 7,8B (ex. `omniASR_LLM_7B` ≈ 7,8 milliards de paramètres, `omniASR_CTC_7B` ≈ 6,5 milliards) ; Whisper de 39M (tiny) à ~1,5B (large). — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1); [Meta Omnilingual ASR / HF](https://huggingface.co/facebook/omniASR-LLM-7B)

### Inferences
- Par construction d'architecture (CTC/TDT, pas d'autoregression lourde type LLM-décodeur), les modèles RobotsMali actuels (114M-600M) et QuartzNet (CTC pur) sont a priori les plus adaptés à de l'inférence CPU à faible latence sur un petit VPS, cohérent avec le choix actuel du projet — mais ceci est une inférence architecturale, non un chiffre mesuré trouvé dans la littérature.
- Les modèles Meta Omnilingual ASR en variante LLM (1B à 7,8B paramètres) sont vraisemblablement impraticables en CPU-only sur un petit VPS, de même que Whisper large/large-v3 (~1,5B) pour du temps réel ; mais ceci reste une déduction de taille, pas une mesure.
- Pour trancher ce point, une mesure empirique directe sur l'infrastructure du projet (VPS CPU-only) serait nécessaire pour chaque candidat retenu (ex. `soloni-114m-tdt-ctc-v3`, `soloba-ctc-0.6b-v3`, `facebook/mms-1b-all`) — aucune source externe ne fournit cette latence.

### Gaps
- Aucune latence CPU mesurée ou rapportée trouvée pour aucun modèle de l'inventaire, RobotsMali inclus. C'est la lacune la plus importante de cette recherche : toutes les comparaisons de performance trouvées portent sur WER/CER, jamais sur le coût de calcul ou la latence d'inférence CPU.
- Taille exacte des checkpoints en Mo/Go (empreinte mémoire RAM réelle) non trouvée pour la plupart des modèles.
