"""ANSI color codes for terminal-safe output."""

from typing import Final

# ANSI Color Codes
GREEN: Final[str] = "\033[92m"
DIM: Final[str] = "\033[2m"
RED: Final[str] = "\033[91m"
YELLOW: Final[str] = "\033[93m"
BLUE: Final[str] = "\033[94m"
CYAN: Final[str] = "\033[96m"
RESET: Final[str] = "\033[0m"
BOLD: Final[str] = "\033[1m"
DIM: Final[str] = "\033[2m"

# Compound colors
GREEN_BOLD: str = BOLD + GREEN
RED_BOLD: str = BOLD + RED
YELLOW_BOLD: str = BOLD + YELLOW
BLUE_BOLD: str = BOLD + BLUE
CYAN_BOLD: str = BOLD + CYAN


def colored(text: str, color: str) -> str:
    """Apply color to text.

    Args:
        text: Text to color
        color: ANSI color code

    Returns:
        Colored text with reset code
    """
    return f"{color}{text}{RESET}"


def success(text: str) -> str:
    """Format success message."""
    return colored(f"[OK] {text}", GREEN)


def error(text: str) -> str:
    """Format error message."""
    return colored(f"[ERROR] {text}", RED)


def info(text: str) -> str:
    """Format info message."""
    return colored(text, BLUE)
