"""Telugu Speech-to-Text (Whisper) and Text-to-Speech (gTTS / Coqui TTS) service."""

import base64
import io
import os
import tempfile
from typing import Optional, Tuple

from backend.config import WHISPER_MODEL_SIZE


class VoiceService:
    """Handles Telugu audio transcription and voice synthesis with graceful fallbacks."""

    def __init__(self):
        self._whisper_model = None
        self.stt_backend = self._detect_stt_backend()
        self.tts_backend = self._detect_tts_backend()

    def _detect_stt_backend(self) -> str:
        try:
            import whisper  # noqa: F401
            return f"openai-whisper-{WHISPER_MODEL_SIZE}"
        except ImportError:
            return "browser-web-speech-api"

    def _detect_tts_backend(self) -> str:
        try:
            import TTS  # noqa: F401
            return "coqui-tts"
        except ImportError:
            pass
        try:
            import gtts  # noqa: F401
            return "gtts-telugu"
        except ImportError:
            return "browser-speech-synthesis"

    def transcribe_audio(self, audio_bytes: bytes, suffix: str = ".webm", language: str = "te") -> dict:
        """Transcribe uploaded farmer voice audio using Whisper if installed."""
        try:
            import whisper

            if self._whisper_model is None:
                self._whisper_model = whisper.load_model(WHISPER_MODEL_SIZE)

            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(audio_bytes)
                tmp_path = tmp.name

            try:
                result = self._whisper_model.transcribe(tmp_path, language=language)
                text = (result.get("text") or "").strip()
                return {
                    "transcript": text,
                    "language": result.get("language", language),
                    "backend": self.stt_backend,
                }
            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
        except ImportError:
            return {
                "transcript": "",
                "language": language,
                "backend": "browser-web-speech-api",
                "note": "Server-side Whisper is optional; use browser mic (Web Speech API te-IN) or install requirements-ml.txt for offline Whisper.",
            }
        except Exception as exc:
            return {
                "transcript": "",
                "language": language,
                "backend": "error",
                "note": str(exc),
            }

    def synthesize_speech(self, text: str, language: str = "te") -> Tuple[Optional[str], Optional[str], str]:
        """Generate MP3/WAV audio base64 for Telugu or English advisory text."""
        clean_text = text.replace("**", "").replace("🌾", "").replace("💊", "").replace("🌿", "").replace("🛡️", "").strip()
        if not clean_text:
            return None, None, "none"

        # Try gTTS (supports Telugu 'te' natively and cleanly)
        try:
            from gtts import gTTS

            tts = gTTS(text=clean_text[:1200], lang="te" if language.startswith("te") else "en", slow=False)
            buf = io.BytesIO()
            tts.write_to_fp(buf)
            audio_b64 = base64.b64encode(buf.getvalue()).decode("ascii")
            return audio_b64, "audio/mpeg", "gtts-telugu"
        except Exception:
            # Offline / no-internet fallback: frontend automatically uses Web Speech Synthesis (te-IN)
            return None, None, "browser-speech-synthesis"
