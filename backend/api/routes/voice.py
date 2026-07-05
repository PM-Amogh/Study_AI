from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from services.voice.speech_to_text import SpeechToText
from services.voice.text_to_speech import TextToSpeech
from config.settings import settings

router = APIRouter()
stt = SpeechToText()
tts = TextToSpeech()

class TranscriptRequest(BaseModel):
    audio_data: str

class TTSRequest(BaseModel):
    text: str
    voice: Optional[str] = None

@router.post("/transcribe")
async def transcribe_audio(request: TranscriptRequest):
    if not settings.ENABLE_VOICE:
        raise HTTPException(status_code=501, detail="Voice disabled")
    try:
        text = await stt.transcribe(request.audio_data)
        return {"text": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/synthesize")
async def synthesize_speech(request: TTSRequest):
    if not settings.ENABLE_TTS:
        raise HTTPException(status_code=501, detail="TTS disabled")
    try:
        audio_path = await tts.synthesize(request.text, request.voice)
        return {"audio_path": audio_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def voice_status():
    return {
        "stt_enabled": settings.ENABLE_VOICE,
        "tts_enabled": settings.ENABLE_TTS
    }