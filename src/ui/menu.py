"""Menu interaction flow."""

from typing import Optional

from src.ui.colors import BLUE, CYAN, RESET, colored, error, success


class Menu:
    """Handles menu display and user input."""

    @staticmethod
    def display() -> None:
        """Display the main menu."""
        from src.ui.display import render_menu

        print(render_menu())

    @staticmethod
    def prompt(prompt_text: str) -> str:
        """Prompt user for input.

        Args:
            prompt_text: Text to display before input

        Returns:
            User input stripped of whitespace
        """
        return input(colored(prompt_text, CYAN)).strip()

    @staticmethod
    def prompt_optional(default: str = "") -> str:
        """Prompt with optional input (Enter to keep default).

        Args:
            default: Default value if user enters nothing

        Returns:
            User input or default
        """
        user_input = input().strip()
        return user_input if user_input else default

    @staticmethod
    def show_success(message: str) -> None:
        """Display success message.

        Args:
            message: Success text
        """
        print(success(message))

    @staticmethod
    def show_error(message: str) -> None:
        """Display error message.

        Args:
            message: Error text
        """
        print(error(message))

    @staticmethod
    def confirm_exit() -> None:
        """Display exit message."""
        print(colored("Goodbye!", BLUE))

    @staticmethod
    def get_choice() -> Optional[int]:
        """Get and validate menu choice.

        Returns:
            Integer 1-6 or None if invalid
        """
        try:
            choice = int(Menu.prompt("Enter option (1-6): "))
            if 1 <= choice <= 6:
                return choice
            return None
        except ValueError:
            return None

    @staticmethod
    def show_invalid_choice() -> None:
        """Display invalid choice message."""
        Menu.show_error("Invalid option. Please enter a number 1-6.")
