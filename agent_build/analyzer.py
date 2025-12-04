import speechbrain as sb
from speechbrain.inference import EncoderDecoderASR

class Speech_Analysis:
    def __init__(self):
        self.model = EncoderDecoderASR.from_hparams(
            source="speechbrain/asr-crdnn-rnnlm-librispeech",
            savedir="asr_model",
            run_opts={"local_strategy": "copy", "force_download": True}
        )

    def pronunciation_score(self, audio_file, transcription):
        predicted_text = self.model.transcribe_file(audio_file)

        expected_words = set(transcription.lower().split())
        predicted_words = set(predicted_text.lower().split())

        matched = expected_words.intersection(predicted_words)
        total = len(expected_words)
        confidence = len(matched) / total if total > 0 else 0.0

        return {
            "confidence": confidence,
            "scoring": {
                "expected_text": transcription,
                "predicted_text": predicted_text,
                "matched_words": list(matched),
                "total_expected_words": total
            }
        }
