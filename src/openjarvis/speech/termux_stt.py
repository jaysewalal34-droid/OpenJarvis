"""Android speech recognition through Termux:API."""

import shutil
import subprocess

from openjarvis.core.registry import SpeechRegistry
from openjarvis.speech._stubs import SpeechBackend, TranscriptionResult


@SpeechRegistry.register("termux")
class TermuxSpeechBackend(SpeechBackend):
    backend_id = "termux"

    def transcribe(
        self,
        audio: bytes,
        *,
        format: str = "wav",
        language: str | None = None,
        hotwords: str | None = None,
    ) -> TranscriptionResult:
        if not shutil.which("termux-speech-to-text"):
            raise RuntimeError("termux-speech-to-text is not installed")

        result = subprocess.run(
            ["termux-speech-to-text"],
            capture_output=True,
            text=True,
            timeout=60,
        )
        text = result.stdout.strip()

        if result.returncode != 0 or not text:
            raise RuntimeError("Android speech recognition returned no text")

        return TranscriptionResult(text=text, language=language)

    def health(self) -> bool:
        return shutil.which("termux-speech-to-text") is not None

    def supported_formats(self) -> list[str]:
        return ["wav"]
