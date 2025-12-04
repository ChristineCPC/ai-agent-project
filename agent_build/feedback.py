from google import genai
from google.genai import types, Client
import os
import dotenv


class Feedback:
    def __init__(self):
        dotenv.load_dotenv()
        self.client = Client(api_key=os.getenv("GEMINI_API_KEY"))

    def generate_feedback(self, transcription,metrics):
        prompt = f"""Analyze the following transcript and metrics: Transcript:{transcription} Metrics:{metrics} Provide detailed feedback for the user to improve their pronounciation, fluency, and clarity. Provide the user with suggestions/tips on how they can improve their speech."""
        response = self.client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text