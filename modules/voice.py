import io
import os
import tempfile
import subprocess
from elevenlabs.client import ElevenLabs
from elevenlabs import VoiceSettings
from colorama import Fore, Style
import config


class Voice:
    def __init__(self):
        self.client = ElevenLabs(api_key=os.getenv("ELEVENLABS_API_KEY"))
        self.voice_id = os.getenv("ELEVENLABS_VOICE_ID", "EXAVITQu4vr4xnSDxMaL")

    def speak(self, text: str):
        """Genera l'audio con ElevenLabs e lo riproduce."""
        try:
            audio_generator = self.client.text_to_speech.convert(
                voice_id=self.voice_id,
                text=text,
                model_id=config.ELEVENLABS_MODEL,
                voice_settings=VoiceSettings(
                    stability=0.50,
                    similarity_boost=0.75,
                    style=0.10,
                    use_speaker_boost=True,
                ),
                output_format="mp3_44100_128",
            )

            audio_bytes = b"".join(audio_generator)
            self._play_mp3(audio_bytes)

        except Exception as e:
            print(f"{Fore.RED}Errore ElevenLabs: {e}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}[JARVIS]: {text}{Style.RESET_ALL}")

    def _play_mp3(self, audio_bytes: bytes):
        """Riproduce un MP3 dai byte usando mpg123, ffplay o fallback pydub."""
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            f.write(audio_bytes)
            tmp_path = f.name

        try:
            for player in [["mpg123", "-q"], ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet"], ["mpv", "--no-video", "--really-quiet"]]:
                result = subprocess.run(player + [tmp_path], capture_output=True)
                if result.returncode == 0:
                    return

            # Fallback pydub
            from pydub import AudioSegment
            from pydub.playback import play
            audio = AudioSegment.from_mp3(tmp_path)
            play(audio)

        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
