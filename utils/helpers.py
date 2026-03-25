"""
Utility helpers for the Virtual Doctor CLI.
"""
import os
import sys


# ANSI Color codes
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_BLUE = "\033[44m"


def colorize(text: str, color: str) -> str:
    """Apply color to text."""
    return f"{color}{text}{Colors.RESET}"


def print_header(text: str):
    """Print a styled header."""
    width = 65
    print()
    print(colorize("=" * width, Colors.CYAN))
    padding = (width - len(text)) // 2
    print(colorize(" " * padding + text, Colors.BOLD + Colors.CYAN))
    print(colorize("=" * width, Colors.CYAN))
    print()


def print_subheader(text: str):
    """Print a styled subheader."""
    print(colorize(f"\n--- {text} ---", Colors.YELLOW))


def print_success(text: str):
    """Print success message."""
    print(colorize(f"  [OK] {text}", Colors.GREEN))


def print_warning(text: str):
    """Print warning message."""
    print(colorize(f"  [!] {text}", Colors.YELLOW))


def print_error(text: str):
    """Print error message."""
    print(colorize(f"  [ERROR] {text}", Colors.RED))


def print_info(text: str):
    """Print info message."""
    print(colorize(f"  [i] {text}", Colors.BLUE))


def print_doctor_response(text: str):
    """Print the AI doctor's response with styling."""
    print()
    print(colorize("  Dr. VirtualDoc:", Colors.BOLD + Colors.GREEN))
    # Wrap text at ~70 chars for readability
    for line in text.split("\n"):
        if line.strip():
            print(colorize(f"  {line}", Colors.WHITE))
        else:
            print()
    print()


def print_menu(options: list, title: str = ""):
    """Print a numbered menu."""
    if title:
        print_subheader(title)
    print()
    for i, option in enumerate(options, 1):
        print(colorize(f"  [{i}] ", Colors.CYAN) + option)
    print()


def get_input(prompt: str, default: str = "") -> str:
    """Get user input with optional default."""
    if default:
        display = f"  {prompt} [{default}]: "
    else:
        display = f"  {prompt}: "
    try:
        value = input(colorize(display, Colors.MAGENTA)).strip()
        return value if value else default
    except (KeyboardInterrupt, EOFError):
        print("\n")
        return default


def get_choice(prompt: str, max_val: int) -> int:
    """Get a numeric choice from user."""
    while True:
        try:
            choice = input(colorize(f"  {prompt} (1-{max_val}): ", Colors.MAGENTA)).strip()
            num = int(choice)
            if 1 <= num <= max_val:
                return num
            print_warning(f"Please enter a number between 1 and {max_val}.")
        except ValueError:
            print_warning("Please enter a valid number.")
        except (KeyboardInterrupt, EOFError):
            return 0


def get_yes_no(prompt: str, default: bool = True) -> bool:
    """Get a yes/no response."""
    default_str = "Y/n" if default else "y/N"
    try:
        response = input(
            colorize(f"  {prompt} [{default_str}]: ", Colors.MAGENTA)
        ).strip().lower()
        if not response:
            return default
        return response in ("y", "yes")
    except (KeyboardInterrupt, EOFError):
        return default


def clear_screen():
    """Clear terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


def print_loading(message: str = "Processing"):
    """Print a simple loading indicator."""
    print(colorize(f"\n  {message}...", Colors.DIM))
