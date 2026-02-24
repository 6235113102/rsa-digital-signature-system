import os
from colorama import Fore, Style, init

# Initialize colorama for cross-platform colored output
init(autoreset=True)

class Utils:
    @staticmethod
    def print_header(text):
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}{text.center(60)}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")

    @staticmethod
    def print_success(text):
        print(f"{Fore.GREEN}[SUCCESS] {text}{Style.RESET_ALL}")

    @staticmethod
    def print_error(text):
        print(f"{Fore.RED}[ERROR] {text}{Style.RESET_ALL}")

    @staticmethod
    def print_info(text):
        print(f"{Fore.YELLOW}[INFO] {text}{Style.RESET_ALL}")

    @staticmethod
    def ensure_dir(directory):
        if not os.path.exists(directory):
            os.makedirs(directory)