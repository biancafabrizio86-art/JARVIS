#!/usr/bin/env python3
import sys
import os
from dotenv import load_dotenv
from colorama import Fore, Style, init as colorama_init

load_dotenv()
colorama_init()

BANNER = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════╗
║   {Fore.WHITE}J.A.R.V.I.S {Fore.CYAN}— Just A Rather Very Intelligent System  ║
╚══════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""

EXIT_COMMANDS = {"esci", "exit", "quit", "spegniti", "chiudi", "arrivederci", "goodbye"}
CLEAR_COMMANDS = {"dimentica tutto", "azzera memoria", "nuova conversazione", "reset"}


def check_env():
    missing = []
    for key in ["ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ELEVENLABS_API_KEY"]:
        if not os.getenv(key):
            missing.append(key)
    if missing:
        print(f"{Fore.RED}Variabili d'ambiente mancanti: {', '.join(missing)}")
        print(f"Copia .env.example in .env e inserisci le tue API key.{Style.RESET_ALL}")
        sys.exit(1)


def main():
    print(BANNER)
    check_env()

    from modules.listener import Listener
    from modules.transcriber import Transcriber
    from modules.brain import Brain
    from modules.voice import Voice

    listener = Listener()
    transcriber = Transcriber()
    brain = Brain()
    voice = Voice()

    print(f"\n{Fore.GREEN}JARVIS online.{Style.RESET_ALL} Di' {Fore.CYAN}\"JARVIS\"{Style.RESET_ALL} per attivare.\n")

    try:
        while True:
            print(f"{Fore.BLUE}[in ascolto wake word...]{Style.RESET_ALL}", end="\r")
            listener.wait_for_wake_word()

            print(f"\n{Fore.GREEN}● Attivato!{Style.RESET_ALL} Parla ora...")

            command_audio = listener.listen_for_command()
            if command_audio is None:
                print(f"{Fore.BLUE}[in ascolto wake word...]{Style.RESET_ALL}")
                continue

            print(f"{Fore.CYAN}Trascrizione...{Style.RESET_ALL}", end="\r")
            text = transcriber.transcribe(command_audio)

            if not text:
                print(f"{Fore.YELLOW}Non ho capito. Riprova.{Style.RESET_ALL}")
                continue

            print(f"\n{Fore.WHITE}Tu:{Style.RESET_ALL} {text}")

            text_lower = text.lower().strip()

            if any(cmd in text_lower for cmd in EXIT_COMMANDS):
                voice.speak("Arrivederci. Sono sempre a sua disposizione.")
                print(f"\n{Fore.CYAN}JARVIS offline.{Style.RESET_ALL}\n")
                break

            if any(cmd in text_lower for cmd in CLEAR_COMMANDS):
                brain.clear_memory()
                voice.speak("Memoria azzerata. Possiamo ripartire da zero.")
                continue

            response = brain.think(text)
            print(f"{Fore.CYAN}JARVIS:{Style.RESET_ALL} {response}\n")
            voice.speak(response)

    except KeyboardInterrupt:
        print(f"\n\n{Fore.CYAN}JARVIS offline. A presto.{Style.RESET_ALL}\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
