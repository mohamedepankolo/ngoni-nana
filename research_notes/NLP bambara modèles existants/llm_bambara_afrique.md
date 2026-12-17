# LLM bambara et alternatives pour les langues ouest-africaines à faibles ressources

## MALIBA-LLM : qui, quand, architecture, taille, corpus, benchmarks, licence, disponibilité, faisabilité CPU

### Takeaway
MALIBA-LLM existe réellement et est téléchargeable sur Hugging Face, mais c'est un modèle **expérimental**, auto-décrit comme "preliminary", sans aucun benchmark standardisé publié, dont la seule métrique est une perte de validation (loss) — pas une mesure de compréhension réelle du bambara. Il n'y a aucune évaluation indépendante trouvée, et des incohérences existent dans sa propre fiche (licence, nom de dépôt source, taille effective).

### Cited Findings
- MALIBA-LLM est publié sous le compte `sudoping01/maliba-llm` (et mentionné, mais pas clairement listé, sous l'organisation `MALIBA-AI` sur Hugging Face) — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Créateur principal : Seydou Diallo, décrit comme "Lead Developer" / "founder" de MALIBA-AI, affilié aussi à DJELIA et à la Dakar American University of Science and Technology — [résumé de sudoping01](https://sudoping01.github.io/resume)
- Le modèle est un fine-tune LoRA de `google/gemma-3n-E2B-it` (architecture MatFormer de Google, instruction-tunée) — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Taille : "Effective 2B" selon la fiche, mais les métadonnées du Hub indiquent 5B de paramètres en BF16 (c'est la nature du design Gemma 3n E2B : 5B de poids totaux, ~2B "effectifs" actifs au calcul) — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Fenêtre de contexte : 4096 tokens — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Corpus d'entraînement : sous-ensemble nettoyé du dataset "MALIBA-Instructions", décrit comme ~1M exemples dans la fiche du modèle (le dataset lié affiche en réalité 3,72M lignes) ; données au format instruction/chat (rôles), pas du texte brut ni des paires de traduction pures ; 1% retenu pour validation — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Aucun benchmark standard n'est rapporté. Seule métrique : perte de validation tombée à 0,4952 contre 7,4595 initialement (réduction de 93,4%, selon la fiche elle-même) — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Évaluation qualitative : "human assessments by native speakers indicate reasonable quality in conversational and knowledge-based tasks" — affirmation non sourcée, aucun protocole d'évaluation décrit, aucun chiffre — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- La fiche qualifie elle-même la capacité de traduction bambara↔français/anglais de "preliminary", mentionne des "potential grammatical inconsistencies" et prévient que les sorties "may not fully reflect all Bambara dialects or nuances" — recommandant une vérification par locuteur natif — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Incohérences internes : la licence est indiquée "gemma" dans les métadonnées mais "MIT" dans la section Model Details ; le code d'exemple pointe vers un autre dépôt (`sudoping01/bambara-llm-exp3`) non résolu dans la fiche — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Accès : nécessite d'accepter de partager ses coordonnées (modèle "gated") — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Disponibilité : poids en Safetensors + adaptateur PEFT/LoRA ; exécution locale documentée via vLLM, SGLang, Docker Model Runner ; aucun "Inference Provider" hébergé ; **aucune version GGUF ou pré-quantifiée mentionnée** pour ce modèle précis ; config indique `load_in_4bit: false` — [sudoping01/maliba-llm](https://huggingface.co/sudoping01/maliba-llm)
- Faisabilité CPU : la base `google/gemma-3n-E2B-it` existe en GGUF communautaire (quantifications Q5_K_M ≈ 3,27 Go, Q4_0 ≈ 2,56–3,12 Go) — [unsloth/gemma-3n-E2B-it-GGUF](https://huggingface.co/unsloth/gemma-3n-E2B-it-GGUF), [sunil-pathak/gemma-3n-E2B-it-Q5_K_M](https://huggingface.co/sunil-pathak/gemma-3n-E2B-it-Q5_K_M)
- Un seul benchmark CPU trouvé (non standardisé, un seul run) pour la base Gemma 3n E2B quantifiée : 5,67 tokens/s en génération et 10,31 tokens/s en traitement du prompt sur un Xeon 4 vCPU @2,20GHz — [sunil-pathak/gemma-3n-E2B-it-Q5_K_M](https://huggingface.co/sunil-pathak/gemma-3n-E2B-it-Q5_K_M)
- Note importante : ce benchmark CPU concerne la base Gemma 3n E2B générique, **pas** le fine-tune MALIBA-LLM lui-même — aucune mesure de vitesse CPU spécifique à MALIBA-LLM n'a été trouvée, et comme MALIBA-LLM n'a pas de version GGUF publiée, il faudrait d'abord fusionner le LoRA puis le quantifier soi-même pour le faire tourner sur un VPS CPU-only.
- Organisation MALIBA-AI (Hugging Face) : se décrit comme un effort communautaire "open-source AI for Malian languages" ; sur son listing officiel, le modèle `maliba-llm` (5B) est listé comme seul modèle de génération de texte (mis à jour le 9 nov. 2025), les autres modèles listés étant du TTS, de l'ASR et des embeddings (pas de LLM "officiel" séparé de celui de sudoping01) — [huggingface.co/MALIBA-AI](https://huggingface.co/MALIBA-AI)
- Le site officiel de présentation de MALIBA-AI (maliba-ai-maliba-ai.static.hf.space) décrit le "Bambara LLM" uniquement comme un **objectif** ("Language Models" en cours, pas de modèle nommé livré sur cette page), sans date de fondation précise (seul "© 2023" en bas de page), et ne revendique aucune mention de "premier" sur cette page — [site MALIBA-AI](https://maliba-ai-maliba-ai.static.hf.space/index.html)
- En revanche, le CV personnel du développeur principal revendique explicitement MALIBA-LLM comme "the first open-source large language model for Bambara (Bamanankan)" — affirmation auto-rapportée, non vérifiée de façon indépendante — [résumé sudoping01](https://sudoping01.github.io/resume)
- Aucun retour d'utilisateur indépendant ni test tiers (hors l'équipe MALIBA-AI/DJELIA elle-même) n'a été trouvé évaluant la qualité réelle de MALIBA-LLM en bambara.

### Inferences
- MALIBA-LLM est un projet réel et accessible (pas un simple article de presse), mais au stade "proof of concept" / recherche exploratoire : l'absence totale de benchmark de compréhension (pas de score sur une tâche de QA, classification, NLI, etc. en bambara) rend impossible une comparaison rigoureuse avec les 42 modèles déjà testés par le projet de l'utilisateur. La seule métrique publiée (perte d'entraînement) ne dit rien sur la fiabilité en usage réel (extraction d'intention/montant).
- Vu l'absence de version GGUF prête à l'emploi et le besoin de fusionner un adaptateur LoRA avant quantification, le déploiement CPU sur un VPS modeste demanderait un travail d'ingénierie non négligeable (fusion LoRA + quantification + test), avant même de savoir si la qualité linguistique est suffisante.
- Le profil du modèle (instruction-tuned conversationnel + traduction + "connaissances sur le Mali") suggère qu'il est optimisé pour du dialogue général/traduction, pas spécifiquement pour l'extraction déterministe d'intention/montant/article à partir de phrases courtes de comptabilité — un usage qui n'est testé/démontré nulle part dans la documentation trouvée.

### Gaps
- Aucune date de première publication précise trouvée pour MALIBA-LLM lui-même (seule la citation academique associée indique "2025, juillet" ; la dernière mise à jour du dépôt Hugging Face est le 9 novembre 2025, mais on ne sait pas si c'est la date de première sortie ou une mise à jour).
- Impossible de confirmer avec certitude si `MALIBA-AI/maliba-llm` (organisation) et `sudoping01/maliba-llm` (compte personnel) sont le même modèle ou deux versions distinctes — les résultats de recherche sont contradictoires sur ce point, et une des pages consultées (MALIBA-AI/maliba-llm) n'était accessible que via un miroir tiers non officiel (shzhoutlhf.pages.dev), pas huggingface.co directement.
- Aucune information trouvée sur la taille réelle en gigaoctets du fichier de poids distribué (safetensors non quantifiés) ni sur le temps d'inférence réel pour MALIBA-LLM (seulement pour la base Gemma 3n E2B générique).

## Existe-t-il une version plus récente / mise à jour de MALIBA-LLM ?

### Takeaway
Oui : les mêmes auteurs ont annoncé une extension multimodale, "BambaraMLLM", acceptée à l'atelier AfricaNLP de l'EACL 2026, mais les détails techniques et benchmarks de cette version plus récente n'ont pas pu être vérifiés en détail dans le temps disponible.

### Cited Findings
- Le CV de Seydou Diallo indique que MALIBA-LLM "was extended into BambaraMLLM, released on Hugging Face as 'multimodal-bambara-llm'" — [résumé sudoping01](https://sudoping01.github.io/resume)
- BambaraMLLM est présenté comme accepté à l'atelier AfricaNLP de l'EACL 2026 (Seydou Diallo premier auteur), décrit comme un framework unique couvrant pour le bambara : reconnaissance vocale (ASR), traduction automatique, génération de texte, et synthèse vocale (TTS), entraîné sur plus de 2 millions d'exemples d'instructions — [résumé sudoping01](https://sudoping01.github.io/resume)
- Le dataset `MALIBA-AI/bambara-mt-dataset` (machine translation) a été mis à jour le 12 novembre 2025, soit après le modèle `maliba-llm` (9 novembre 2025), ce qui suggère un développement actif et continu de l'écosystème MALIBA-AI — [huggingface.co/MALIBA-AI](https://huggingface.co/MALIBA-AI)
- Un article académique distinct, "Where Are We At with Automatic Speech Recognition for the Bambara Language?" (Diallo et al., soumis à arXiv le 10 février 2026), montre que l'équipe MALIBA-AI/DJELIA continue des travaux actifs sur le bambara en 2026, mais porte sur l'ASR, pas sur le LLM de compréhension/texte — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)

### Inferences
- L'écosystème MALIBA-AI/DJELIA semble en évolution rapide et continue (nouveaux datasets, nouveaux papiers jusqu'en 2026), donc il est plausible qu'une version de BambaraMLLM plus mature existe ou soit en cours de publication, mais rien ne garantit qu'elle règle le problème de fiabilité pour une tâche de classification d'intention structurée — aucun chiffre de performance n'a été trouvé pour BambaraMLLM.

### Gaps
- Impossible de trouver la fiche Hugging Face exacte ou un papier/preprint complet pour "multimodal-bambara-llm" / BambaraMLLM dans le temps disponible — seule la mention dans le CV du développeur a été trouvée, pas de documentation technique primaire (taille, benchmarks, licence).
- Impossible de confirmer si BambaraMLLM est déjà publiquement téléchargeable ou seulement "accepté" pour publication à l'atelier EACL 2026 (donc potentiellement encore en préparation).

## InkubaLM (Lelapa AI) : couvre-t-il le bambara ?

### Takeaway
Non : InkubaLM ne couvre pas le bambara. Il est limité à cinq langues africaines (swahili, yoruba, haoussa, isiZulu, isiXhosa) plus l'anglais et le français, avec une taille de 0,4 milliard de paramètres — donc inutilisable directement pour ce projet, mais potentiellement intéressant comme méthode/référence d'architecture "small LM multilingue africain".

### Cited Findings
- Les langues couvertes par InkubaLM-0.4B sont le swahili, le yoruba, le haoussa, l'isiZulu et l'isiXhosa (plus anglais/français pour les données d'entraînement) ; le bambara n'y figure pas — [huggingface.co/lelapa/InkubaLM-0.4B](https://huggingface.co/lelapa/InkubaLM-0.4B), [blog Lelapa AI](https://lelapa.ai/inkubalm-a-small-language-model-for-low-resource-african-languages)
- Taille : 0,4 milliard de paramètres, entraîné sur 1,9 milliard de tokens pour ces cinq langues africaines + anglais/français — [arXiv:2408.17024](https://arxiv.org/html/2408.17024v2)
- Présenté par les auteurs comme "the first open-source small multilingual language model for African languages" — [arXiv:2408.17024](https://arxiv.org/html/2408.17024v2)

### Inferences
- Étant un modèle de 0,4B de paramètres, sa taille le rendrait très facilement exécutable sur CPU — mais cela n'a aucune pertinence directe pour le bambara puisqu'il ne le couvre pas. Il pourrait éventuellement servir de référence méthodologique (comment Lelapa AI a construit un petit modèle multilingue africain) pour un futur projet d'entraînement maison, mais ce n'est pas un modèle directement réutilisable.

### Gaps
- Aucune information trouvée sur une extension prévue ou annoncée d'InkubaLM au bambara.

## Jacaranda Health / UlizaLlama : quelle langue, le bambara est-il concerné ?

### Takeaway
UlizaLlama (et UlizaLlama3) de Jacaranda Health sont des modèles centrés exclusivement sur le swahili (plus anglais pour les données d'entraînement) ; le bambara n'est pas concerné.

### Cited Findings
- UlizaLlama : modèle de 7B de paramètres construit sur `Jacaranda/kiswallama-pretrained`, lui-même basé sur Llama 2, pour le swahili et l'anglais — [huggingface.co/Jacaranda/UlizaLlama](https://huggingface.co/Jacaranda/UlizaLlama/blob/6775e74bddd064bae0aef38f93423f52bb0fd00a/README.md?code=true)
- UlizaLlama3 : 8B de paramètres, basé sur Meta-Llama-3-8B, "specifically enhanced to excel in processing and generating text in Swahili language" ; instruction-tuning sur 66 280 paires instruction-réponse et pré-entraînement continu sur 11,3 Go de texte — [huggingface.co/Jacaranda/UlizaLlama3](https://huggingface.co/Jacaranda/UlizaLlama3)
- But du modèle : alimenter le service SMS de Jacaranda Health pour femmes enceintes swahilophones à faibles revenus — [timeslive.co.za, 18 juin 2024](https://timeslive.co.za/news/sci-tech/2024-06-18-from-swahili-to-zulu-african-techies-develop-ai-language-tools)
- Jacaranda se décrit elle-même comme ayant créé "the world's first customizable, open-source Large Language Model trained to read and respond to information in fluent Swahili" — auto-description non vérifiée indépendamment — [source citée via recherche web, page AI Jacaranda]
- Licence : CC BY-NC-SA 4.0 sur une version du dépôt, mais une révision antérieure des métadonnées indiquait MIT — incohérence possible entre versions — [huggingface.co/Jacaranda/UlizaLlama](https://huggingface.co/Jacaranda/UlizaLlama/blob/0142af4be949cfaaa1dfd5e12bb78adad5c3963e/README.md?code=true)

### Inferences
- Aucune pertinence directe pour le bambara ; UlizaLlama n'est cité que comme point de comparaison méthodologique (approche "continued pretraining Llama sur langue africaine + instruction-tuning sur corpus local" pour un cas d'usage de santé maternelle par SMS, assez proche en esprit du cas d'usage comptabilité bambara).

### Gaps
- Aucune confirmation indépendante (hors auto-description de Jacaranda) de la qualité réelle d'UlizaLlama en swahili n'a été recherchée (hors du périmètre bambara de cette tâche).

## NLLB, SERENGETI/AfroLM, Glot500 : couverture bambara et utilité potentielle

### Takeaway
NLLB-200 et AfroLM couvrent bien le bambara et ont donné lieu à des fine-tunes bambara spécifiques documentés ; la couverture de SERENGETI et Glot500 pour le bambara n'a pas pu être confirmée avec certitude. Tous ces modèles sont soit des systèmes de **traduction** (NLLB), soit des **encodeurs** (AfroLM, SERENGETI, Glot500) pour tâches de classification/similarité — aucun n'est un LLM génératif de compréhension/raisonnement en bambara, mais un encodeur pourrait servir de base à un classifieur d'intention plus robuste que des règles pures.
### Cited Findings
- NLLB-200 couvre le bambara sous le code `bam_Latn` — [Space oza75/bambara-translator](https://huggingface.co/spaces/oza75/bambara-translator/blob/main/app.py)
- Fine-tune bambara existant : `oza75/bm-nllb-1.3B`, basé sur la version distillée 1,3B de NLLB-200, entraîné sur un dataset bambara (français/anglais/bambara), accès gated — [huggingface.co/oza75/bm-nllb-1.3B](https://huggingface.co/oza75/bm-nllb-1.3B)
- "Bayelemabaga" : papier NAACL 2025 présentant un dataset bambara curé à grande échelle pour la traduction automatique, et le fine-tuning de sept modèles dont NLLB-200 sur ce dataset — "the most extensive curated multilingual dataset for machine translation in the Bambara language" — [aclanthology.org/2025.naacl-long.602](https://aclanthology.org/2025.naacl-long.602)
- BFMT 2023 (Bambara-French Machine Translation Competition) : fine-tuning à partir du modèle pré-entraîné NLLB-200 — [arXiv cité dans les résultats de recherche, 2023.loresmt-1.9]
- AfroLM (Dossou et al., 2022) couvre le bambara parmi ses 23 langues africaines (le plus grand nombre de langues africaines couvertes avant SERENGETI) — [arXiv:2212.10785](https://ar5iv.labs.arxiv.org/html/2212.10785), confirmé par le tableau comparatif dans [arXiv:2506.02280 (survey)](https://arxiv.org/html/2506.02280v3) Table 6 (AfriTeVa et AfroLM marqués "Yes" pour le bambara)
- Pour NLLB-200, le même tableau (Tables 7-8 du survey 2506.02280) liste explicitement NLLB-200 comme couvrant le bambara parmi les modèles examinés — [arXiv:2506.02280](https://arxiv.org/html/2506.02280v3)
- SERENGETI (massively multilingual, 517 langues/variétés africaines) : couverture du bambara non confirmée directement dans les sources consultées — [arXiv:2212.10785](https://ar5iv.labs.arxiv.org/html/2212.10785)
- Glot500 (511 langues) : aucune source consultée ne confirme ni n'infirme explicitement la présence du bambara — [résultats de recherche web, sans source primaire consultée en détail]

### Inferences
- Pour la tâche spécifique du projet (classification d'intention + extraction de montant/article à partir de bambara transcrit), un encodeur multilingue africain comme AfroLM ou NLLB (utilisé en encodeur, pas en générateur) pourrait servir de brique pour un classifieur supervisé (ex: embeddings + classifieur léger), ce qui est une alternative architecturale très différente d'un LLM génératif — et potentiellement plus robuste et moins coûteuse en CPU qu'un LLM génératif de plusieurs milliards de paramètres. Mais cela suppose de collecter un jeu d'entraînement supervisé en bambara pour les intentions comptables, ce qui est un travail de données, pas juste un choix de modèle.
- NLLB pourrait théoriquement servir de "pont" : traduire le bambara transcrit vers le français, puis appliquer la compréhension en français (où les LLM généralistes fonctionnent bien) — mais cela réintroduit un risque d'erreur de traduction, notamment sur du vocabulaire comptable idiomatique bambara, et le projet n'a pas encore testé cette architecture en pipeline (traduction puis compréhension) plutôt qu'en LLM bambara direct.

### Gaps
- Couverture bambara de SERENGETI et Glot500 non confirmée avec une source primaire fiable (liste exacte des langues) — à vérifier directement sur les dépôts GitHub (`UBC-NLP/serengeti`) ou l'annexe du papier Glot500, non consultés dans le temps disponible.
- Aucun chiffre de score BLEU ou de qualité de traduction NLLB bambara trouvé directement (seulement l'existence des fine-tunes et compétitions, pas leurs résultats numériques).

## Travaux académiques 2024-2026 sur le fine-tuning de petits modèles (<3B) pour langues ouest-africaines à faibles ressources (méthode)

### Takeaway
Le travail le plus pertinent et récent trouvé est "InstructLR" (AfricaNLP 2026), une méthode scalable de génération de datasets d'instructions pour langues sous-dotées (dont le bambara), avec un gain mesuré de quasi zéro à un score BLEU de 30,1 — c'est une méthode de création de données, pas un modèle livré, mais directement réutilisable comme approche pour entraîner un futur modèle bambara maison.

### Cited Findings
- Papier : Keita et al., "InstructLR: A Scalable Approach to Create Instruction Dataset for Under-Resourced Languages", 7th AfricaNLP Workshop (associé à EACL 2026, Rabat) — [arXiv:2512.02213](https://arxiv.org/html/2512.02213v2), [aclanthology.org/2026.africanlp-main.3](https://aclanthology.org/2026.africanlp-main.3)
- Le framework a produit trois benchmarks/datasets d'instructions multi-domaines : ZarmaInstruct-50k, BambaraInstruct-50k, FulfuldeInstruct-50k — [arXiv:2512.02213](https://arxiv.org/html/2512.02213v2)
- Résultat rapporté pour le bambara : score BLEU de 30,1, contre une performance de référence quasi nulle — [arXiv:2512.02213](https://arxiv.org/html/2512.02213v2)
- Méthode : prompting RAG en few-shot combiné à un filtrage automatisé, puis validation humaine ("human-in-the-loop") ; les instructions partent du français puis sont traduites vers la langue cible — [arXiv:2512.02213](https://arxiv.org/html/2512.02213v2)
- Jeu de données disponible : `27Group/InstructLR_Generate_Datasets` sur Hugging Face (accès gated), licence indiquée CC-BY-4.0 dans le README du dépôt (mais CC-BY-SA 4.0 selon le papier — incohérence non résolue) ; la version "BambaraInstruct-1k" (1000 paires, sans filtrage qualité complet) sert à tester la généralisation du framework ; l'existence d'un jeu complet "50k" téléchargeable publiquement n'a pas pu être confirmée — [huggingface.co/datasets/27Group/InstructLR_Generate_Datasets](https://huggingface.co/datasets/27Group/InstructLR_Generate_Datasets)
- Autre papier plus contextuel : "A comparison of pipelines for the translation of a low resource language based on transformers" (arXiv, 2025), qui compare des approches par transformeurs pour une langue à faibles ressources — titre trouvé mais contenu non étudié en détail (hors périmètre temps) — [arXiv:2509.12514](https://arxiv.org/html/2509.12514v1)

### Inferences
- Le score BLEU 30,1 concerne une tâche d'instruction-following/traduction, pas une tâche de classification d'intention comptable — mais la méthode (génération semi-automatique de données d'instruction bambara via RAG + validation humaine) est directement transposable pour créer un corpus d'entraînement supervisé "phrase bambara → intention/montant/article", ce qui est exactement le type de ressource manquante pour entraîner un futur modèle bambara maison adapté à ce projet.
- Le fait que cette méthode réussisse à faire décoller un score de quasi zéro à 30,1 BLEU en partant de rien suggère que le principal verrou pour le bambara n'est pas "les modèles sont intrinsèquement incapables" mais "il n'existe presque pas de données d'instruction bambara" — cohérent avec les causes identifiées dans la question suivante.

### Gaps
- Aucune information trouvée sur la taille du modèle utilisé dans les expériences InstructLR (petit modèle <3B ou plus gros) — le papier et son résumé ne précisent pas l'architecture/taille du modèle fine-tuné testé.
- Aucun chiffre de performance trouvé spécifiquement sur une tâche de classification/extraction structurée (vs traduction) pour ces petits modèles fine-tunés.

## Pourquoi les LLM généralistes échouent sur les langues à faibles ressources comme le bambara

### Takeaway
Il existe un consensus académique récent (2025-2026) assez clair : le problème principal est le manque de données d'entraînement en langue cible (pas juste la taille du modèle), amplifié par une "taxe de tokenisation" mesurable (fertility = tokens par mot) qui prédit directement la baisse de précision, et par l'absence de prise en charge de certains scripts. Un cas concret et déjà quantifié pour le bambara précisément : des modèles ASR multilingues généralistes (Whisper, Parakeet, Canary) obtiennent des taux d'erreur >100% par hallucination quand le bambara n'était pas dans leurs données d'entraînement, alors que de petits modèles bambara spécifiques (114M-600M paramètres) font bien mieux — illustrant que la taille ne compense pas l'absence de données en langue cible.

### Cited Findings
- "The Token Tax: Systematic Bias in Multilingual Tokenization" (arXiv, sept. 2025) : évaluation de 10 LLM sur AfriMMLU (16 langues africaines) ; la "fertility" (tokens par mot) prédit de façon fiable la baisse de précision, pour tous les modèles et tous les sujets testés ; écart moyen de 25 points de précision entre langues africaines et anglais — [arXiv:2509.05486](https://arxiv.org/html/2509.05486)
- Les modèles de raisonnement (DeepSeek, o1) réduisent sensiblement cet écart (de 25 points à 12-14 points sur "Global Facts" dans l'étude citée) — [arXiv:2509.05486](https://arxiv.org/html/2509.05486)
- Une version AfricaNLP 2026 du même travail "Token Tax" rapporte le même résultat sur la fertility — [aclanthology.org/2026.africanlp-main.10](https://aclanthology.org/2026.africanlp-main.10)
- "The State of Large Language Models for African Languages: Progress and Challenges" (survey, arXiv) : identifie comme causes principales — rareté des données labellisées et petits corpus numérisés, problèmes de qualité/biais des données collectées, biais de tokenisation (BPE/SentencePiece échouant sur des scripts non vus), couverture de script limitée (seuls Latin, Arabe et Ge'ez largement pris en charge, 20 scripts actifs négligés selon le résumé), coût de calcul d'entraînement jugé inabordable pour les chercheurs africains à faibles ressources, rareté et répartition inégale des benchmarks d'évaluation disponibles, et absence de documentation claire sur les langues supportées par des modèles comme GPT-4/Gemini 1.5/PaLM 2 — [arXiv:2506.02280](https://arxiv.org/html/2506.02280v3)
- Le même survey affirme : "The main reason behind the problem is a lack of quality data" en lien avec les hallucinations — [arXiv:2506.02280](https://arxiv.org/html/2506.02280v3)
- Cas concret bambara : dans le nouveau benchmark ASR bambara (Diallo et al., arXiv février 2026), tous les modèles Whisper testés (tiny à large-v3) ont un WER supérieur à 100% (106,84% à 123,18%), de même que NVIDIA Parakeet (100,06%) et Canary (111,64%), avec des cas d'hallucination produisant du texte en écriture birmane ou arabe sans rapport avec l'audio bambara ; les auteurs attribuent cela directement à l'absence de bambara dans les données d'entraînement de ces modèles généralistes. À l'inverse, Meta MMS et omniASR (qui incluaient un peu de bambara) ont fait bien mieux, et de petits modèles bambara-spécifiques (114M-600M paramètres) ont dépassé les gros modèles multilingues — [arXiv:2602.09785](https://arxiv.org/html/2602.09785v1)

### Inferences
- Cette littérature, bien que centrée sur l'ASR et sur des benchmarks de connaissances générales (AfriMMLU) plutôt que directement sur la tâche de classification d'intention comptable bambara, soutient fortement l'hypothèse que l'échec des 42 modèles généralistes déjà testés par le projet n'est pas accidentel mais structurel : sans données bambara substantielles dans leur pré-entraînement, aucun LLM généraliste — même très récent ou très gros — n'a de raison de mieux performer en bambara, sauf s'il a spécifiquement intégré des données bambara (ce qui est précisément ce que font les projets de niche comme MALIBA-LLM/DJELIA, mais à une échelle de données encore très limitée et sans validation de fiabilité pour une tâche structurée).
- Le phénomène d'hallucination par absence de données (texte en écriture birmane/arabe généré pour de l'audio bambara) est un avertissement direct : un futur modèle plus récent mais toujours "généraliste" (non spécifiquement entraîné sur du bambara) a un risque élevé de reproduire le même type d'échec déjà observé par le projet sur ses 42 modèles testés, quelle que soit sa taille ou sa date de sortie.

### Gaps
- Aucune étude trouvée mesurant spécifiquement la "fertility"/tokenisation de modèles généralistes récents (2025-2026) sur le bambara en particulier (les chiffres de "Token Tax" portent sur un ensemble de 16 langues africaines via AfriMMLU, pas nécessairement le bambara nommément listé parmi elles — non vérifié si le bambara fait partie de ces 16 langues).
- Aucune publication trouvée comparant directement task-par-task un LLM généraliste récent (type GPT-4o, Llama 3/4, Gemini récents) contre un système à règles sur une tâche d'extraction d'intention structurée en bambara — le lien entre "le LLM échoue sur des benchmarks de connaissances type AfriMMLU" et "le LLM échouerait aussi sur une tâche d'extraction d'intention/montant simple" reste une extrapolation plausible mais non directement démontrée dans les sources trouvées.
