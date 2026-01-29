"""Authentication service for user validation."""

from .logger import Logger

logger = Logger("auth")


def validate_token(token: str) -> bool:
    """Validate an authentication token."""
    logger.log(f"Validating token: {token[:8]}...")
    return token.startswith("valid_")


def authenticate(username: str, password: str) -> str | None:
    """Authenticate a user and return a token if successful."""
    logger.log(f"Authenticating user: {username}")
    
    # Simple mock authentication
    if username and password:
        token = f"valid_{username}_token"
        if validate_token(token):
            return token
    
    logger.error(f"Authentication failed for user: {username}")
    return None
