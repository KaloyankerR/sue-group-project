"""
Color utilities for CLI output
"""

# Color support for both enhanced and basic CLI
try:
    from colorama import init, Fore, Style as ColoramaStyle
    init(autoreset=True)
    HAS_COLORAMA = True
except ImportError:
    HAS_COLORAMA = False


class Colors:
    """Color constants for CLI output"""
    if HAS_COLORAMA:
        HEADER = Fore.CYAN + ColoramaStyle.BRIGHT
        SUCCESS = Fore.GREEN + ColoramaStyle.BRIGHT
        WARNING = Fore.YELLOW + ColoramaStyle.BRIGHT
        ERROR = Fore.RED + ColoramaStyle.BRIGHT
        INFO = Fore.BLUE + ColoramaStyle.BRIGHT
        HIGHLIGHT = Fore.MAGENTA + ColoramaStyle.BRIGHT
        MUTED = Fore.WHITE + ColoramaStyle.DIM
        RESET = ColoramaStyle.RESET_ALL
    else:
        HEADER = SUCCESS = WARNING = ERROR = INFO = HIGHLIGHT = MUTED = RESET = ""


def colored_print(text: str, color: str = Colors.INFO, end: str = "\n"):
    """Print colored text"""
    # Use Colorama for basic CLI (Rich console will be handled in the CLI class)
    print(f"{color}{text}{Colors.RESET}", end=end)


def print_header(text: str):
    """Print a colored header"""
    colored_print(f"\n{text}", Colors.HEADER)
    colored_print("=" * len(text), Colors.HEADER)


def print_success(text: str):
    """Print success message"""
    colored_print(f"✓ {text}", Colors.SUCCESS)


def print_warning(text: str):
    """Print warning message"""
    colored_print(f"⚠️  {text}", Colors.WARNING)


def print_error(text: str):
    """Print error message"""
    colored_print(f"❌ {text}", Colors.ERROR)


def print_info(text: str):
    """Print info message"""
    colored_print(f"ℹ️  {text}", Colors.INFO)


def print_highlight(text: str):
    """Print highlighted text"""
    colored_print(f"🔍 {text}", Colors.HIGHLIGHT)


def print_separator():
    """Print a visual separator"""
    print("─" * 60)
