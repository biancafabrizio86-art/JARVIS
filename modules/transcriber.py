import io
import os
import openai
import speech_recognition as sr
from colorama import Fore, Style
import config


class Transcriber:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def transcribe(self, audio: sr.AudioData) -> str | None:
        """Trascrive l'audio usando OpenAI Whisper."""
        try:
            audio_bytes = io.BytesIO(audio.get_wav_data())
            audio_bytes.name = "audio.wav"

            transcript = self.client.audio.transcriptions.create(
                model=config.WHISPER_MODEL,
                file=audio_bytes,
            )
            return transcript.text.strip()

        except openai.APIError as e:
            print(f"{Fore.RED}Errore Whisper API: {e}{Style.RESET_ALL}")
            return None
        except Exception as e:
            print(f"{Fore.RED}Errore trascrizione: {e}{Style.RESET_ALL}")
            return None
