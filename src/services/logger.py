"""Logger service for the application."""


class Logger:
    """Simple logging class for application events."""

    def __init__(self, name: str):
        """Initialize logger with a name."""
        self.name = name

    def log(self, message: str) -> None:
        """Log a message with the logger name prefix."""
        print(f"[{self.name}] {message}")

    def error(self, message: str) -> None:
        """Log an error message."""
        print(f"[{self.name}] ERROR: {message}")
