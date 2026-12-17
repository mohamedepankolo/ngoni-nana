# NLP bambara : organisations, publications académiques et corpus/datasets publics

## Qui travaille sur le NLP bambara (RobotsMali, MALIBA-AI, DJELIA, Masakhane) — historique, financement, statut

### Takeaway
Le paysage actif du NLP bambara est dominé par **RobotsMali** (laboratoire de recherche à but non lucratif basé à Bamako, financé via AI4D/IDRC) et par **MALIBA-AI** (communauté/collectif open-source), qui semblent liés via des contributeurs communs (notamment le compte Hugging Face `sudoping01`) ; une startup commerciale, **DJELIA**, exploite aussi le bambara ; aucune trace fiable d'une organisation nommée « Jeli AI » n'a été trouvée — ce nom correspond en réalité au dataset **Jeli-ASR** de RobotsMali. Masakhane (initiative panafricaine) est cité comme référence/inspiration dans plusieurs papiers bambara mais n'a pas de programme ni de dataset bambara dédié identifié ; il héberge en revanche d'anciens modèles de traduction bambara-français sur Hugging Face.

### Cited Findings
- **RobotsMali AI4D Lab** est décrit comme « a Bamako-based pedagogical research laboratory focused on developing uses of AI to further the social and economic development of Mali », avec Michael Leventhal comme « Founder and Principal Investigator » — [AI4D projects page](https://www.ai4d.ai/projects/robotsmali-ai4d-lab) ; profil : [Michael Leventhal, AI4D](https://www.ai4d.ai/experts/michael-leventhal)
- Le projet RobotsMali AI4D Lab est répertorié comme un projet soutenu par le **CRDI/IDRC** (Centre de recherches pour le développement international, Canada) — [IDRC project page](https://idrc-crdi.ca/en/what-we-do/projects-we-support/project/robotsmali-ai4d-lab)
- Sur Hugging Face, l'organisation RobotsMali est listée comme une organisation **à but non lucratif** (non-profit) — [huggingface.co/RobotsMali](https://huggingface.co/RobotsMali)
- RobotsMali est largement connu pour avoir produit **107 livres pour enfants** générés par IA, culturellement ancrés, en moins d'un an, dans le cadre du passage du Mali à l'enseignement en langues locales — [africanews.com, 26/11/2025](https://www.africanews.com/2025/11/26/mali-uses-ai-to-teach-school-children-in-bambara/)
- Michael Leventhal dirige par ailleurs le programme de formation au **Meltwater Entrepreneurial School of Technology (MEST)** à Accra, Ghana — [sudoping01.github.io/resume](https://sudoping01.github.io/resume) (profil tiers, à recouper)
- Aucune source trouvée ne mentionne de lien entre RobotsMali et **Code for Africa** ; cette hypothèse n'est pas confirmée — recherche dédiée sans résultat
- Aucune date de fondation précise de RobotsMali n'a pu être trouvée dans les sources consultées
- **MALIBA-AI**, sur sa page Hugging Face, se décrit comme « une communauté indépendante qui utilise l'IA open source pour réduire la fracture numérique et soutenir les communautés linguistiques du Mali », devise « No Malian Left Behind », avec un focus sur les technologies linguistiques, l'inclusion communautaire et la formation locale en IA — [huggingface.co/MALIBA-AI](https://huggingface.co/MALIBA-AI)
- MALIBA-AI liste au moins 12 modèles (dont `bambara-tts`, `bambara-tts-gguf`, `bambara-asr-v1/v2/v3`, `bambara-embeddings`, `malian-tts`, `maliba-llm`, `songhoy-asr`, `bomu-asr`) et au moins 4 datasets (`bambara-asr-benchmark`, `bambara-mt-dataset`, `D4Pret`, `D4Pret2`) — [huggingface.co/MALIBA-AI/models](https://huggingface.co/MALIBA-AI/models), [huggingface.co/MALIBA-AI/datasets](https://huggingface.co/MALIBA-AI/datasets)
- Le modèle **maliba-llm** (5B, mis à jour 09/11/2025 sur la page org MALIBA-AI) est un fine-tune de `google/gemma-3n-E2B-it` pour le suivi d'instructions et la génération de texte en bambara ; il est hébergé sous le compte `sudoping01` (lié à MALIBA-AI), licence Gemma selon un agrégateur tiers — [toolify.ai (agrégateur, à recouper)](https://www.toolify.ai/ai-model/sudoping01-maliba-llm)
- Le modèle `MALIBA-AI/bambara-tts` est **gated** (accès soumis à partage d'informations de contact) — [huggingface.co/MALIBA-AI/bambara-tts](https://huggingface.co/MALIBA-AI/bambara-tts)
- **DJELIA** est une plateforme/startup qui « enables businesses and developers to integrate African languages, like Bambara, into their digital products », lancée sur Product Hunt le 15 avril 2025 — [producthunt.com/products/djelia](https://www.producthunt.com/products/djelia/launches)
- Le README officiel de DJELIA indique que son focus actuel est le bambara, avec développement d'ASR, de NLP et de génération de texte, en collaboration avec « researchers, linguists, and organizations » — [djelia-readme.static.hf.space/README.md](https://djelia-readme.static.hf.space/README.md)
- Un co-fondateur de DJELIA (via son CV) est également lié à MALIBA-AI, qui a publié un système TTS bambara sur Hugging Face — [sudoping01.github.io/resume](https://sudoping01.github.io/resume)
- Aucune information sur un financement (levée de fonds, montant) de DJELIA n'a été trouvée dans les sources consultées
- Aucune organisation nommée précisément **« Jeli AI »** n'a été identifiée ; le nom le plus proche est le dataset **Jeli-ASR** de RobotsMali (voir section corpus) — recherche dédiée sans résultat probant
- **Masakhane** se décrit comme « a grassroots organisation whose mission is to strengthen and spur NLP research in African languages, for Africans, by Africans », avec un dépôt communautaire GitHub et un Slack — [github.com/masakhane-io/masakhane-community](https://www.Github.com/masakhane-io/masakhane-community)
- Plusieurs papiers bambara (Bayelemabaga, Kumatigi) citent Masakhane comme référence d'initiative pour langues à faibles ressources mais sans projet bambara dédié explicitement attribué à Masakhane — [Bayelemabaga, NAACL 2025](https://aclanthology.org/2025.naacl-long.602)
- Hugging Face héberge sous l'organisation `masakhane` d'anciens modèles de traduction bambara-français : `masakhane/afrimbart_bam_fr_news` et `masakhane/m2m100_418M_fr_bam_rel_news` — [huggingface.co/masakhane/afrimbart_bam_fr_news](https://huggingface.co/masakhane/afrimbart_bam_fr_news/discussions), [huggingface.co/masakhane/m2m100_418M_fr_bam_rel_news](https://huggingface.co/masakhane/m2m100_418M_fr_bam_rel_news/discussions)
- Lors d'une shared task WMT-style franco-bambara (2023), le travail s'est organisé via un Slack Masakhane-affilié ; environ 50 personnes ont rejoint la communauté en ligne et 14 personnes en 6 équipes ont participé à la compétition — [2023.loresmt-1.9](https://preview.aclanthology.org/fix_video/2023.loresmt-1.9.pdf)

### Inferences
- MALIBA-AI et RobotsMali semblent être des entités distinctes mais socialement/techniquement connectées (contributeurs partagés sur Hugging Face, notamment `sudoping01`), plutôt que la même organisation sous deux noms — à confirmer par une source institutionnelle directe.
- RobotsMali apparaît comme le projet le plus institutionnellement établi (financement AI4D/IDRC, publications académiques peer-reviewed), alors que MALIBA-AI et DJELIA ressemblent davantage à des initiatives communautaires/startup sans financement institutionnel documenté.
- Le statut de toutes ces organisations semble **actif en 2025-2026** (mises à jour récentes de modèles/datasets, publications à AfricaNLP 2026 et ACL Findings 2026), contrairement à l'hypothèse d'un abandon.

### Gaps
- Pas de date de fondation précise pour RobotsMali, ni pour MALIBA-AI ou DJELIA.
- Aucune confirmation ou infirmation d'un lien avec Code for Africa pour l'une de ces organisations.
- Pas de détails sur le financement de MALIBA-AI ou DJELIA (montants, bailleurs).
- La relation organisationnelle exacte entre MALIBA-AI et RobotsMali (même équipe ? partenariat formel ? simple chevauchement de contributeurs ?) n'a pas pu être établie avec certitude.
- Impossible de vérifier directement la page officielle ai4d.ai/innovations/robotsmali (erreur 404 lors de la tentative de consultation).

---

## Publications académiques sur le bambara (ACL Anthology, AfricaNLP, NAACL, arXiv)

### Takeaway
Il existe un corpus croissant mais encore restreint de publications peer-reviewed spécifiquement dédiées au bambara, concentrées sur la traduction automatique et l'ASR, publiées majoritairement en 2025-2026 (NAACL 2025, AfricaNLP 2026, ACL Findings 2026) et portées très largement par l'équipe RobotsMali AI4D Lab.

### Cited Findings
- **Bayelemabaga: Creating Resources for Bambara NLP** — Allahsera Auguste Tapo, Kevin Assogba, Christopher M. Homan, M. Mustafa Rafique, Marcos Zampieri. NAACL 2025 (Albuquerque), pages 12060–12070, DOI 10.18653/v1/2025.naacl-long.602. Jeu de données de **47 000 phrases parallèles bambara-français**, curées à partir de **231 sources** (histoires courtes, documents formels, littérature religieuse). Évaluation de sept modèles transformers (NLLB-200, M2M-100, MT5, MBART, Mistral-7B, Open-Llama-7B, Meta-Llama3-8B) : gains jusqu'à **+4,5 BLEU, +11,4 chrF++, +0,27 AfriCOMET** sur quatre jeux de test bambara-français ; les modèles encodeur-décodeur restent les meilleurs — [aclanthology.org/2025.naacl-long.602](https://aclanthology.org/2025.naacl-long.602)
- **Kumatigi: Quality-Driven Data Augmentation for Low-Resource Machine Translation** — auteurs incluant Cheick Tidiani Cissé (listé ACL Anthology), Findings of ACL 2026, pages 24433–24446 (conférence tenue 2-7 juillet 2026). Corpus franco-bambara annoté en qualité de **67 000 paires** scorées, conçu pour filtrer les données et corriger les problèmes récurrents de normalisation orthographique du bambara ; positionné comme dépassant Bayelemabaga (47k paires). Méthode : traduction aller-retour (round-trip) et back-translation pour générer des paires synthétiques + augmentation orthographique. Avec fine-tuning LoRA : gains jusqu'à **+3-4 BLEU** par rapport aux baselines fortes ; la génération/augmentation de données apporte **+1-2 BLEU** supplémentaires au-delà des données parallèles de haute qualité seules. Évaluation humaine native également reportée — [aclanthology.org/2026.findings-acl.1223](https://aclanthology.org/2026.findings-acl.1223.pdf) (détails tirés de résumé/extraits de recherche, papier complet non entièrement vérifié)
- **Kunnafonidilaw ka Cadeau: an ASR dataset of present-day Bambara** (corpus « Kunkado ») — Yacouba Diarra, Nouhoum Souleymane Coulibaly, Panga Azazia Kamaté, Michael Leventhal, RobotsMali AI4D Lab, Bamako, Mali. arXiv 2512.19400v1, publié le 22 décembre 2025 (également référencé comme AfricaNLP 2026, aclanthology.org/2026.africanlp-main.18). Corpus ASR d'environ **161,15 heures / 118 925 segments**, dont **33,47 h relues par des humains** pour l'entraînement, et ~40h annotées utilisées dans les limitations. Source : archives radio/TV maliennes (Radio Benkouma, Mousso TV, ORTM, Radio Sahel FM). Méthode : segmentation automatique par silence (pydub, seuil -35dBFS/600ms, segments 600ms-45s) sur ~300h de programmes, transcription automatique par le modèle « soloni » puis correction par 7 annotateurs humains avec balises pour événements acoustiques et code-switching. **Licence CC BY-SA 4.0**. Résultats : WER passe de 44,47% à 37,12% (soloni-v2→v3) sur le test Kunkado ; de 36,07% à 32,33% sur Nyana-Eval — [arxiv.org/html/2512.19400v1](https://arxiv.org/html/2512.19400v1), dataset [huggingface.co/datasets/RobotsMali/kunkado](https://huggingface.co/datasets/RobotsMali/kunkado)
- **Dealing with the Hard Facts of Low-Resource African NLP** — arXiv 2511.18557, introduit le benchmark **Nyana Eval** (45 extraits hétérogènes, 15 chacun issus de Kunkado, interviews de rue de Jeli-ASR, lectures GAIfE) et le jeu de test **Afvoices Test** (~3h, 5175 échantillons). Documente les défis du bambara : langue majoritairement orale (faible littératie), code-switching fréquent avec le français, bruit acoustique réel (71,75% des enregistrements à SNR élevé/très élevé), disfluences, déséquilibre de genre des locuteurs pour raisons culturelles/sécuritaires, écart entre métriques WER et jugement humain natif — [arxiv.org/html/2511.18557v1](https://arxiv.org/html/2511.18557v1)
- **Neural Machine Translation for Extremely Low-Resource African Languages: A Case Study on Bambara** — arXiv 2011.05284 (étude de cas NMT bambara, antérieure, citée dans plusieurs travaux récents comme référence historique) — [arxiv.org/pdf/2011.05284](https://arxiv.org/pdf/2011.05284)
- **Bambara Language Dataset for Sentiment Analysis** (2021) — premier jeu de données bambara dédié à l'analyse de sentiment, construit à partir de Common Crawl ("the first common-crawl-based Bambara dialectal dataset dedicated for Sentiment Analysis") — [arxiv.org/pdf/2108.02524](https://arxiv.org/pdf/2108.02524)
- Jeu de données parallèle bambara-français de domaine médical (2021) : **1 923 phrases parallèles** bambara-français — mentionné dans les résultats de recherche sans URL d'article directement vérifiée dans cette session (à recouper)
- Travaux antérieurs sur le TAL du bambara côté francophone/académique : le **projet MANTAL** (ERTIM/Inalco) vise à appliquer des traitements NLP classiques (désambiguïsation lexicale, étiquetage morphosyntaxique, marquage tonal) au **Corpus de Référence du Bambara (CRB)** — [ertim.inalco.fr PDF](https://ertim.inalco.fr/sites/default/files/Projet%20MANTAL%201.pdf)
- Un **treebank Universal Dependencies pour le bambara** (UD Bambara CRB) existe, dérivé du CRB et annoté nativement en UD — [universaldependencies.org/treebanks/bm_crb](https://universaldependencies.org/treebanks/bm_crb)
- Un article de Vydrin (TALAf 2014) décrit la difficulté de l'étiquetage automatique pour les langues manding (isolantes, très peu de morphologie flexionnelle) et un analyseur morphologique bambara basé sur dictionnaire — [talnarchives.atala.org/ateliers/2014/TALAf/3.pdf](https://talnarchives.atala.org/ateliers/2014/TALAf/3.pdf)
- Un correcteur orthographique bambara basé sur le moteur **Hunspell** est distribué avec des logiciels bureautiques/navigateurs courants (OpenOffice, LibreOffice) — mentionné dans les résultats de recherche, source primaire non vérifiée directement dans cette session
- Thèse de master (Université de Guelma, Algérie) sur la détection automatique de contenu offensant en bambara, langue à faibles ressources avec déséquilibres de données — [dspace.univ-guelma.dz PDF](https://dspace.univ-guelma.dz/jspui/bitstream/123456789/18150/1/F1_7_BAH_Mamadou%20aliou.pdf)

### Inferences
- La production académique peer-reviewed sur le bambara s'est nettement accélérée en 2025-2026, portée presque exclusivement par l'équipe RobotsMali AI4D Lab (Diarra, Coulibaly, Kamaté, Leventhal, Tapo, Assogba) et des co-auteurs universitaires (Rochester Institute of Technology probable pour Homan/Rafique/Zampieri, à vérifier).
- La tendance de recherche va de la constitution de corpus de traduction (Bayelemabaga, Kumatigi) vers l'ASR en conditions réelles (Kunkado, Nyana Eval, African Next Voices), signe d'une maturation progressive des ressources.

### Gaps
- Affiliation universitaire exacte des co-auteurs de Bayelemabaga (Homan, Rafique, Zampieri) non confirmée dans cette session (probable RIT — Rochester Institute of Technology — mais non vérifié directement).
- Le papier Kumatigi n'a pas pu être lu intégralement (PDF non accessible en texte ; informations tirées des résultats de recherche/résumé uniquement) — à vérifier directement sur aclanthology.org/2026.findings-acl.1223.
- Pas de preuve trouvée d'un papier Masakhane/AfricaNLP workshop dédié spécifiquement et uniquement au bambara (hors mentions dans des papiers d'autres équipes).
- Détails du dataset médical bambara-français (1 923 phrases, 2021) non vérifiés avec une URL directe.

---

## Universités et instituts maliens (ULSHB, DNAFLA) et projets linguistiques pertinents

### Takeaway
Aucune preuve directe d'un projet NLP actif à l'Université des Lettres et des Sciences Humaines de Bamako (ULSHB) n'a été trouvée ; le **DNAFLA** (Direction Nationale de l'Alphabétisation Fonctionnelle et de la Linguistique Appliquée) apparaît surtout comme producteur historique de ressources lexicographiques/linguistiques (pas de NLP computationnel direct identifié), et semble documenté uniquement via des sources tierces anciennes plutôt que des publications institutionnelles récentes.

### Cited Findings
- Le DNAFLA est défini comme la « Direction nationale de l'alphabétisation fonctionnelle et de la linguistique appliquée », basée à Bamako — [ifeas.uni-mainz.de, AP-211 Tröbs](https://www.ifeas.uni-mainz.de/files/2025/02/AP-211_Troebs.pdf)
- Une thèse de Leiden sur la phonologie du fulfulde et du bambara a utilisé un lexique fulfulde de 6 630 entrées daté de 1993 et produit par le DNAFLA ; le même travail note qu'« à l'époque, le bambara n'avait pas de ressources lexicales comparables », ce qui a contraint l'auteur à s'appuyer sur un locuteur natif pour la syllabification — [scholarlypublications.universiteitleiden.nl, item 2964357](https://scholarlypublications.universiteitleiden.nl/access/item%3A2964357/view)
- Une étude de terrain (ère SIL) sur les langues du Mali rapporte que des tests de compréhension entre dialectes bomu ont été menés par le DNAFLA en 1982, avec des résultats jugés non concluants — [archives.au.int, Languages Territoire Mali](https://archives.au.int/bitstream/123456789/1434/1/Languages_Territoire_Mali_F.pdf)
- Aucune publication ou projet NLP récent attribué directement à l'ULSHB n'a été trouvé dans les recherches effectuées.
- Les ressources de recherche académique sur le TAL bambara identifiées proviennent majoritairement d'institutions non-maliennes : **Inalco/ERTIM** (France, projet MANTAL, Corpus de Référence du Bambara), et des contributions individuelles (Vydrin) — [ertim.inalco.fr](https://ertim.inalco.fr/sites/default/files/Projet%20MANTAL%201.pdf)

### Inferences
- Le DNAFLA semble avoir eu un rôle historique important (années 1980-1990) dans la production de ressources linguistiques bambara (lexiques, enquêtes dialectales) mais sans continuité visible dans le NLP computationnel moderne, du moins dans les sources consultées.
- Le centre de gravité académique du TAL bambara semble actuellement situé hors du Mali (RobotsMali reste malien mais fonctionne comme laboratoire de recherche appliquée/IA plutôt que département universitaire ; Inalco en France pour la linguistique de corpus).

### Gaps
- Aucune information trouvée sur un département ou laboratoire NLP actif à l'ULSHB (Université des Lettres et des Sciences Humaines de Bamako).
- Statut actuel du DNAFLA (actif/restructuré/dissous) non confirmé — les seules sources trouvées sont anciennes ou indirectes (citations dans des travaux académiques tiers, pas de source institutionnelle propre).
- Pas de preuve de collaboration formelle entre DNAFLA/ULSHB et les acteurs NLP actuels (RobotsMali, MALIBA-AI, DJELIA).

---

## Corpus/datasets bambara publics disponibles (texte et parole)

### Takeaway
Plusieurs corpus bambara publics existent désormais sur Hugging Face, couvrant à la fois la traduction (texte) et la reconnaissance vocale (parole) ; le dataset ASR le plus important actuellement documenté est **African Next Voices (ANV) Bambara** avec environ 612 heures traitées, largement supérieur aux corpus antérieurs (Jeli-ASR, 30h ; Kunkado, ~161h). Le bambara ne semble **pas** être confirmé dans Mozilla Common Voice (statut non vérifié avec certitude faute d'accès direct à la page officielle des langues).

### Cited Findings
- **Jeli-ASR** (Diarra et al., 2022) — corpus de **30 heures** de narrations de griots avec transcriptions et traductions françaises ; dépôt GitHub : [github.com/robotsmali-ai/jeli-asr](https://github.com/robotsmali-ai/jeli-asr) ; a longtemps été le seul corpus ASR ouvert pour le bambara — [arxiv.org/html/2511.18557v1](https://arxiv.org/html/2511.18557v1)
- **Kunkado** (RobotsMali) — ~161 heures, 118 925 segments, licence **CC BY-SA 4.0**, dataset Hugging Face : [huggingface.co/datasets/RobotsMali/kunkado](https://huggingface.co/datasets/RobotsMali/kunkado) (détails complets ci-dessus, section publications)
- **African Next Voices (ANV) Bambara** — **612 heures** de parole traitées (626,32h brutes collectées), 423h de segments, 874 762 énoncés, 512 locuteurs, 1 777 enregistrements bruts. Sous-ensembles : 159h corrigées par des humains (260 008 énoncés), 212h annotées par modèle (355 571 énoncés), 52h de segments courts (259 183 énoncés). Parole spontanée collectée dans le sud du Mali. Licence du dataset non précisée dans le texte consulté (seule la licence CC BY 4.0 de l'article est confirmée). Code/métadonnées : [github.com/RobotsMali-AI/afvoices](https://github.com/RobotsMali-AI/afvoices) (enregistrements annoncés comme disponibles via Google Cloud Storage référencé dans ce dépôt) — [arxiv.org/html/2511.18557v1](https://arxiv.org/html/2511.18557v1)
- **Nyana Eval** — benchmark ASR hétérogène de 45 extraits (15 chacun : Kunkado, interviews de rue Jeli-ASR, lectures GAIfE) — [huggingface.co/datasets/RobotsMali/nyana-eval](https://huggingface.co/datasets/RobotsMali/nyana-eval)
- **Bayelemabaga** — 47 000 phrases parallèles bambara-français, 231 sources — (voir détails complets section publications) — [aclanthology.org/2025.naacl-long.602](https://aclanthology.org/2025.naacl-long.602)
- **Kumatigi** — 67 000 paires franco-bambara scorées en qualité — [aclanthology.org/2026.findings-acl.1223](https://aclanthology.org/2026.findings-acl.1223.pdf)
- Autres datasets RobotsMali sur Hugging Face (tailles affichées non qualifiées avec certitude — nombre de lignes probable, pas d'heures ni d'octets confirmés) : `RobotsMali/an-be-kalan-bench` (35,4k), `RobotsMali/finBamSpeech` (800), `RobotsMali/afvoices-notag` (22,4k), `RobotsMali/afvoices` (875k), `RobotsMali/lau-eval` (1,22k), `RobotsMali/nyana-eval` (45), `RobotsMali/Bam_ASR_Eval_500` (500), `RobotsMali/transcription-scorer` (1,2k), `RobotsMali/bam-asr-early` (79,8k) — [huggingface.co/RobotsMali](https://huggingface.co/RobotsMali)
- Modèles de synthèse vocale (TTS) bambara RobotsMali : famille **bam-vits** (39,6M à 80,7M paramètres), modèle **Wuro** (TTS) — licences non indiquées sur les pages consultées — [huggingface.co/RobotsMali/bam-vits/discussions](https://huggingface.co/RobotsMali/bam-vits/discussions)
- Datasets MALIBA-AI sur Hugging Face : `bambara-asr-benchmark` (500), `bambara-mt-dataset` (186k), `D4Pret2` (93k), `D4Pret` (667k) — nature exacte des tailles (lignes/volume) non précisée sur les pages — [huggingface.co/MALIBA-AI/datasets](https://huggingface.co/MALIBA-AI/datasets)
- Dataset `oza75/bambara-tts` sur Hugging Face : paires de transcriptions bambara + traductions françaises pour TTS, **accès gated** (nécessite accord de partage d'informations de contact) — [huggingface.co/datasets/oza75/bambara-tts](https://huggingface.co/datasets/oza75/bambara-tts)
- Dataset de sentiment bambara (2021) basé sur Common Crawl — [arxiv.org/pdf/2108.02524](https://arxiv.org/pdf/2108.02524)
- Corpus ancien mentionné : **CMU Wilderness Multilingual Speech Dataset**, incluant le bambara via des lectures du Nouveau Testament, **jamais publié en accès libre** — [arxiv.org/html/2511.18557v1](https://arxiv.org/html/2511.18557v1)
- Un enregistrement « Griots Interviews, Bambara Language WAV, 30 hours, Recorded 2022 » est déposé sur **Zenodo**, décrit comme ressource culturelle et d'entraînement ASR — [zenodo.org/record/7296317](https://zenodo.org/record/7296317) (probablement la source brute de Jeli-ASR, à confirmer — même volume de 30h)
- Anciens modèles de traduction bambara-français sous l'organisation `masakhane` sur Hugging Face : `masakhane/afrimbart_bam_fr_news`, `masakhane/m2m100_418M_fr_bam_rel_news` — [huggingface.co/masakhane/afrimbart_bam_fr_news](https://huggingface.co/masakhane/afrimbart_bam_fr_news/discussions)
- Concernant **Mozilla Common Voice** : aucune confirmation directe trouvée que le bambara (code ISO 639-1 `bm` / ISO 639-2 `bam`) figure dans la liste des langues supportées. La tentative de consultation directe de la page officielle des langues (commonvoice.mozilla.org/en/languages) n'a pas renvoyé de contenu exploitable dans cette session.

### Inferences
- L'écosystème de corpus bambara a connu une croissance très rapide entre 2022 (Jeli-ASR, 30h) et fin 2025/2026 (ANV, ~612h ; Kunkado, ~161h), soit une multiplication par ~20 du volume de parole ouverte en environ 3 ans.
- La plupart des corpus récents et de qualité proviennent d'un seul acteur (RobotsMali) ou de ses contributeurs affiliés, ce qui crée une dépendance significative à cette organisation pour l'entraînement de modèles bambara.
- Pour le fine-tuning d'un LLM bambara, les ressources texte les plus solides et citées comme état de l'art sont Bayelemabaga (47k paires) et Kumatigi (67k paires, orienté qualité) ; pour la parole/ASR, Kunkado (~161h, CC BY-SA 4.0, directement téléchargeable) et African Next Voices (~612h, accès via GitHub/Google Cloud Storage) sont les plus volumineux.

### Gaps
- Statut exact du bambara dans Mozilla Common Voice non confirmé (ni présence ni absence formellement établie) — nécessite une vérification directe ultérieure de commonvoice.mozilla.org/en/languages ou de la liste des datasets Common Voice sur Hugging Face (mozilla-foundation/common_voice_*).
- Licence précise du dataset African Next Voices Bambara non confirmée (seule la licence de l'article, CC BY 4.0, est connue ; celle des données audio elles-mêmes n'est pas explicitée dans les extraits consultés).
- Nature exacte des « tailles » affichées sur les pages Hugging Face de RobotsMali et MALIBA-AI (lignes, Mo, téléchargements ?) non confirmée — nécessiterait de consulter chaque fiche dataset individuellement.
- Lien entre le dataset Zenodo « Griots Interviews, 30h » et Jeli-ASR non formellement confirmé (coïncidence de durée probable mais pas vérifiée).
- OPUS (corpus de traduction automatique) n'a pas pu être vérifié spécifiquement pour le bambara dans le temps disponible pour cette recherche — gap à combler si nécessaire.
