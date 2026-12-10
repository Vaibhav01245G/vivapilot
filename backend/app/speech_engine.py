import os
import tempfile
import edge_tts
from faster_whisper import WhisperModel
from .config import settings

_whisper = None

def get_whisper():
    global _whisper
    if _whisper is None:
        _whisper = WhisperModel(settings.whisper_model, device="cpu", compute_type="int8")
    return _whisper

async def transcribe(audio_bytes: bytes) -> str:
    model = get_whisper()
    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as f:
        f.write(audio_bytes)
        path = f.name
    try:
        segments, _ = model.transcribe(path, language="en", vad_filter=True)
        return " ".join(seg.text.strip() for seg in segments).strip()
    finally:
        if os.path.exists(path):
            os.unlink(path)

async def synthesize(text: str) -> bytes:
    communicate = edge_tts.Communicate(text, "en-US-AriaNeural")
    
    # Use mkstemp to safely generate a file without locking issues
    fd, path = tempfile.mkstemp(suffix=".mp3")
    os.close(fd) # Close the file descriptor immediately
    
    try:
        await communicate.save(path)
        with open(path, "rb") as f:
            data = f.read()
        return data
    finally:
        if os.path.exists(path):
            os.unlink(path)