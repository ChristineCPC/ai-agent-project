from agent_build.transcription import Transcription
from agent_build.analyzer import Speech_Analysis
from agent_build.feedback import Feedback

class SpeechCoachAgent:
    def __init__(self):
        self.transcription = Transcription()
        self.analyzer = Speech_Analysis()
        self.feedback = Feedback()
    
    def run_agent(self, audio_file):
        transcript = self.transcription.transcribe_audio(audio_file)
        metrics = self.analyzer.pronunciation_score(audio_file, transcript)
        feedback = self.feedback.generate_feedback(transcript, metrics)

        return {
            "transcript": transcript,
            "metrics": metrics,
            "feedback": feedback
        }