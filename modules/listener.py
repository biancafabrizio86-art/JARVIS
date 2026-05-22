import speech_recognition as sr
from colorama import Fore, Style
import config


class Listener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.dynamic_energy_threshold = True
        self.mic = sr.Microphone()
        self._calibrate()

    def _calibrate(self):
        print(f"{Fore.CYAN}Calibrando microfono per il rumore ambientale...{Style.RESET_ALL}", end=" ", flush=True)
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=config.CALIBRATION_DURATION)
        print(f"{Fore.GREEN}OK{Style.RESET_ALL}")

    def wait_for_wake_word(self) -> bool:
        """Ascolta in loop finché non rileva la wake word. Restituisce True quando attivato."""
        while True:
            try:
                with self.mic as source:
                    audio = self.recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=config.WAKE_PHRASE_LIMIT,
                    )

                text = self.recognizer.recognize_google(audio, language="it-IT").lower()

                if any(word in text for word in config.WAKE_WORDS):
                    return True

            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except sr.RequestError as e:
                print(f"{Fore.RED}Errore STT wake word: {e}{Style.RESET_ALL}")
                continue
            except Exception as e:
                print(f"{Fore.RED}Errore imprevisto listener: {e}{Style.RESET_ALL}")
                continue

    def listen_for_command(self) -> sr.AudioData | None:
        """Cattura l'audio del comando dopo la wake word."""
        try:
            with self.mic as source:
                audio = self.recognizer.listen(
                    source,
                    timeout=config.LISTEN_TIMEOUT,
                    phrase_time_limit=config.LISTEN_PHRASE_LIMIT,
                )
            return audio
        except sr.WaitTimeoutError:
            print(f"{Fore.YELLOW}Nessun comando rilevato (timeout).{Style.RESET_ALL}")
            return None
        except Exception as e:
            print(f"{Fore.RED}Errore durante l'ascolto del comando: {e}{Style.RESET_ALL}")
            return None
