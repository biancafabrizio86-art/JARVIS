import os
import anthropic
from colorama import Fore, Style
import config


class Brain:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.history: list[dict] = []

    def think(self, user_input: str) -> str:
        """Invia il messaggio a Claude e restituisce la risposta di JARVIS."""
        self.history.append({"role": "user", "content": user_input})

        messages = self.history[-(config.MAX_HISTORY_TURNS * 2):]

        try:
            response = self.client.messages.create(
                model=config.CLAUDE_MODEL,
                max_tokens=600,
                system=config.SYSTEM_PROMPT,
                messages=messages,
            )

            reply = response.content[0].text
            self.history.append({"role": "assistant", "content": reply})
            return reply

        except anthropic.APIError as e:
            print(f"{Fore.RED}Errore Claude API: {e}{Style.RESET_ALL}")
            return "Mi dispiace, ho riscontrato un problema. Puoi ripetere?"
        except Exception as e:
            print(f"{Fore.RED}Errore imprevisto brain: {e}{Style.RESET_ALL}")
            return "Si è verificato un errore imprevisto, Signore."

    def clear_memory(self):
        self.history.clear()
        print(f"{Fore.CYAN}Memoria conversazione azzerata.{Style.RESET_ALL}")
