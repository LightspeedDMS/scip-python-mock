"""User service for managing user operations."""

from .logger import Logger
from .auth_service import authenticate, validate_token

logger = Logger("user")


class UserService:
    """Service class for user management operations."""

    def __init__(self):
        """Initialize the user service."""
        self.users: dict[str, dict] = {}
        logger.log("UserService initialized")

    def create_user(self, username: str, password: str) -> bool:
        """Create a new user account."""
        if username in self.users:
            logger.error(f"User already exists: {username}")
            return False
        
        self.users[username] = {"password": password}
        logger.log(f"Created user: {username}")
        return True

    def login(self, username: str, password: str) -> str | None:
        """Log in a user and return an auth token."""
        if username not in self.users:
            logger.error(f"User not found: {username}")
            return None
        
        if self.users[username]["password"] != password:
            logger.error(f"Invalid password for user: {username}")
            return None
        
        token = authenticate(username, password)
        if token and validate_token(token):
            logger.log(f"User logged in: {username}")
            return token
        
        return None

    def get_user(self, username: str) -> dict | None:
        """Get user information by username."""
        return self.users.get(username)
