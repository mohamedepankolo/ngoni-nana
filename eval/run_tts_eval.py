"""Lance la suite `tts` (ai-sandbox-evals) en local sur le dataset
eval/tts_bambara.csv, comparant notre TTS de production (MALIBA-AI/MalianTTS,
via eval/synthesizer_maliba.py) a un baseline Hugging Face (facebook/mms-tts-bam).

Usage : python eval/run_tts_eval.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv

load_dotenv()

import sandbox_eval

from synthesizer_maliba import maliba_malian_tts

SUITE = "tts"
DATASET = "eval/tts_bambara.csv"
MODELS = ["facebook/mms-tts-bam", "maliba-malian-tts"]
SYNTHESIZERS = {"maliba-malian-tts": maliba_malian_tts}
EXPERIMENT = "bm-tts"

if __name__ == "__main__":
    print(sandbox_eval.estimate(SUITE, DATASET, MODELS).summary())
    run_dir = sandbox_eval.run(
        SUITE, DATASET, MODELS, experiment=EXPERIMENT,
        synthesizers=SYNTHESIZERS, confirm=True,
    )
    print("run_dir:", run_dir)
