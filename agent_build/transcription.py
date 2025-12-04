import whisper

class Transcription:
    def __init__(self):
        self.model = whisper.load_model("base")

    def transcribe_audio(self, audio_file):
        output = self.model.transcribe(audio_file, fp16=False)
        return output["text"]