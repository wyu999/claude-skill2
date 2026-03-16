"""
FastAPI voice microservice for 虚拟伴侣平台.
Handles ASR (Speech-to-Text) and TTS (Text-to-Speech) via DashScope.
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import dashscope
import os

app = FastAPI(
    title='虚拟伴侣语音微服务',
    description='ASR + TTS via 阿里云 DashScope',
    version='1.0.0',
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['http://localhost:5173', 'http://localhost:8000'],
    allow_methods=['*'],
    allow_headers=['*'],
)

dashscope.api_key = os.getenv('DASHSCOPE_API_KEY', '')


class TTSRequest(BaseModel):
    text: str
    voice: str = 'zhiyan_emo'
    format: str = 'mp3'


@app.get('/health')
async def health():
    return {'status': 'ok', 'service': 'voice'}


@app.post('/tts')
async def text_to_speech(req: TTSRequest):
    """Convert text to speech audio."""
    if not req.text.strip():
        raise HTTPException(status_code=400, detail='Text cannot be empty')

    # DashScope TTS integration (Phase 6 implementation)
    # from dashscope.audio.tts import SpeechSynthesizer
    # response = SpeechSynthesizer.call(model='sambert-zhiyan-v1', text=req.text, ...)
    return {'message': 'TTS endpoint ready - implement in Phase 6', 'text': req.text}


@app.post('/asr')
async def speech_to_text(file: UploadFile = File(...)):
    """Convert speech audio to text."""
    # DashScope ASR integration (Phase 6 implementation)
    return {'message': 'ASR endpoint ready - implement in Phase 6', 'filename': file.filename}
