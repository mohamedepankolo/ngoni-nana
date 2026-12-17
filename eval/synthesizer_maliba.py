"""Fonction `synthesizers` pour la suite `tts` (ai-sandbox-evals) qui branche
notre vraie TTS de production (MALIBA-AI/MalianTTS, Space Gradio - voir
moteur/tts_maliba.py) : ce modele n'est pas chargeable par `transformers`
(ce n'est pas un modele HF local mais un Space distant), donc il doit passer
par le mecanisme `synthesizers={}` de evaluate-tts.ipynb plutot que par un ID
HF direct dans MODELS.

A coller dans la cellule "4b. (Optional) A model the pipeline can't load" du
notebook evaluate-tts.ipynb (Colab), avec HF_TOKEN deja disponible dans
l'environnement (meme secret Colab que pour le reste du projet).
"""
import wave

import numpy as np

_syntheser = None


def maliba_malian_tts(texte: str):
    """Signature attendue par sandbox_eval : (texte) -> (echantillons, taux_echantillonnage)."""
    global _syntheser
    if _syntheser is None:
        from moteur.tts_maliba import obtenir_synthetiseur
        _syntheser = obtenir_synthetiseur()
    chemin_audio = _syntheser(texte)
    with wave.open(chemin_audio, "rb") as f:
        parametres = f.getparams()
        trame = f.readframes(f.getnframes())
    echantillons = np.frombuffer(trame, dtype=np.int16)
    return echantillons, parametres.framerate


# Dans le notebook :
# SYNTHESIZERS = {"maliba-malian-tts": maliba_malian_tts}
# MODELS = ["facebook/mms-tts-bam", "maliba-malian-tts"]
