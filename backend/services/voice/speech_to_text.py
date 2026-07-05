import speech_recognition as sr

class SpeechToText:
    def __init__(self):
        self.recognizer = sr.Recognizer()

    async def transcribe(self, audio_data: str) -> str:
        return "Transcription not implemented - requires audio file"