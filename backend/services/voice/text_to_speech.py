from gtts import gTTS
from pathlib import Path

class TextToSpeech:
    def __init__(self):
        self.output_dir = Path("../data/tts")

    async def synthesize(self, text: str, voice: str = None) -> str:
        tts = gTTS(text=text, lang="en")
        output_path = self.output_dir / "output.mp3"
        tts.save(str(output_path))
        return str(output_path)