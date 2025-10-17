"""
Clean code example test file for code analysis
This file demonstrates good coding practices and should pass quality checks
"""

from typing import List, Dict, Optional, Tuple
import logging
from dataclasses import dataclass
from enum import Enum


class UserRole(Enum):
    """User roles enumeration."""
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


@dataclass
class User:
    """
    User data class with proper type hints and validation.
    
    Attributes:
        user_id: Unique identifier for the user
        name: User's full name
        email: User's email address
        role: User's role in the system
        is_active: Whether the user account is active
    """
    user_id: int
    name: str
    email: str
    role: UserRole
    is_active: bool = True
    
    def __post_init__(self):
        """Validate user data after initialization."""
        if not self.email or "@" not in self.email:
            raise ValueError("Invalid email address")
        if not self.name or len(self.name.strip()) == 0:
            raise ValueError("Name cannot be empty")


class UserService:
    """
    Service class for user management operations.
    
    This class follows the Single Responsibility Principle by focusing
    only on user-related operations.
    """
    
    def __init__(self, repository: 'UserRepository'):
        """
        Initialize the user service.
        
        Args:
            repository: User repository for data access
        """
        self.repository = repository
        self.logger = logging.getLogger(__name__)
    
    def create_user(self, name: str, email: str, role: UserRole = UserRole.USER) -> User:
        """
        Create a new user.
        
        Args:
            name: User's full name
            email: User's email address
            role: User's role (defaults to USER)
            
        Returns:
            User: The created user object
            
        Raises:
            ValueError: If user data is invalid
            UserAlreadyExistsError: If user with email already exists
        """
        self.logger.info(f"Creating user with email: {email}")
        
        # Validate input
        if not self._is_valid_email(email):
            raise ValueError("Invalid email format")
        
        if not self._is_valid_name(name):
            raise ValueError("Invalid name")
        
        # Check if user already exists
        if self.repository.user_exists(email):
            raise UserAlreadyExistsError(f"User with email {email} already exists")
        
        # Create user
        user_id = self.repository.get_next_user_id()
        user = User(
            user_id=user_id,
            name=name.strip(),
            email=email.lower(),
            role=role
        )
        
        # Save to repository
        self.repository.save_user(user)
        self.logger.info(f"User created successfully with ID: {user_id}")
        
        return user
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """
        Retrieve a user by their ID.
        
        Args:
            user_id: The user's unique identifier
            
        Returns:
            Optional[User]: The user if found, None otherwise
        """
        self.logger.debug(f"Retrieving user with ID: {user_id}")
        return self.repository.find_user_by_id(user_id)
    
    def update_user_email(self, user_id: int, new_email: str) -> User:
        """
        Update a user's email address.
        
        Args:
            user_id: The user's unique identifier
            new_email: The new email address
            
        Returns:
            User: The updated user object
            
        Raises:
            ValueError: If email format is invalid
            UserNotFoundError: If user doesn't exist
        """
        if not self._is_valid_email(new_email):
            raise ValueError("Invalid email format")
        
        user = self.get_user_by_id(user_id)
        if not user:
            raise UserNotFoundError(f"User with ID {user_id} not found")
        
        # Check if new email is already taken
        if self.repository.user_exists(new_email) and new_email != user.email:
            raise ValueError(f"Email {new_email} is already taken")
        
        user.email = new_email.lower()
        self.repository.save_user(user)
        self.logger.info(f"Updated email for user {user_id} to {new_email}")
        
        return user
    
    def _is_valid_email(self, email: str) -> bool:
        """
        Validate email format.
        
        Args:
            email: Email address to validate
            
        Returns:
            bool: True if email format is valid
        """
        if not email or not isinstance(email, str):
            return False
        
        email = email.strip()
        return (
            "@" in email and
            "." in email.split("@")[-1] and
            len(email) >= 5 and
            len(email) <= 254
        )
    
    def _is_valid_name(self, name: str) -> bool:
        """
        Validate name format.
        
        Args:
            name: Name to validate
            
        Returns:
            bool: True if name is valid
        """
        if not name or not isinstance(name, str):
            return False
        
        name = name.strip()
        return len(name) >= 2 and len(name) <= 100


class UserRepository:
    """
    Repository class for user data access.
    
    This class handles all database operations for users.
    """
    
    def __init__(self):
        """Initialize the user repository."""
        self.users: Dict[int, User] = {}
        self.email_to_id: Dict[str, int] = {}
        self._next_id = 1
        self.logger = logging.getLogger(__name__)
    
    def save_user(self, user: User) -> None:
        """
        Save a user to the repository.
        
        Args:
            user: User object to save
        """
        self.users[user.user_id] = user
        self.email_to_id[user.email] = user.user_id
        self.logger.debug(f"Saved user {user.user_id}")
    
    def find_user_by_id(self, user_id: int) -> Optional[User]:
        """
        Find a user by ID.
        
        Args:
            user_id: User ID to search for
            
        Returns:
            Optional[User]: User if found, None otherwise
        """
        return self.users.get(user_id)
    
    def find_user_by_email(self, email: str) -> Optional[User]:
        """
        Find a user by email.
        
        Args:
            email: Email address to search for
            
        Returns:
            Optional[User]: User if found, None otherwise
        """
        user_id = self.email_to_id.get(email.lower())
        if user_id:
            return self.users.get(user_id)
        return None
    
    def user_exists(self, email: str) -> bool:
        """
        Check if a user with the given email exists.
        
        Args:
            email: Email address to check
            
        Returns:
            bool: True if user exists
        """
        return email.lower() in self.email_to_id
    
    def get_next_user_id(self) -> int:
        """
        Get the next available user ID.
        
        Returns:
            int: Next user ID
        """
        user_id = self._next_id
        self._next_id += 1
        return user_id
    
    def get_all_users(self) -> List[User]:
        """
        Get all users.
        
        Returns:
            List[User]: List of all users
        """
        return list(self.users.values())
    
    def get_users_by_role(self, role: UserRole) -> List[User]:
        """
        Get users by role.
        
        Args:
            role: Role to filter by
            
        Returns:
            List[User]: List of users with the specified role
        """
        return [user for user in self.users.values() if user.role == role]


class UserAlreadyExistsError(Exception):
    """Exception raised when trying to create a user that already exists."""
    pass


class UserNotFoundError(Exception):
    """Exception raised when a user is not found."""
    pass


def calculate_user_statistics(users: List[User]) -> Dict[str, int]:
    """
    Calculate statistics for a list of users.
    
    Args:
        users: List of user objects
        
    Returns:
        Dict[str, int]: Dictionary containing user statistics
    """
    if not users:
        return {
            "total_users": 0,
            "active_users": 0,
            "admin_users": 0,
            "user_users": 0,
            "guest_users": 0
        }
    
    stats = {
        "total_users": len(users),
        "active_users": sum(1 for user in users if user.is_active),
        "admin_users": sum(1 for user in users if user.role == UserRole.ADMIN),
        "user_users": sum(1 for user in users if user.role == UserRole.USER),
        "guest_users": sum(1 for user in users if user.role == UserRole.GUEST)
    }
    
    return stats


def main():
    """Main function demonstrating clean code usage."""
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Initialize services
    repository = UserRepository()
    user_service = UserService(repository)
    
    try:
        # Create some users
        admin_user = user_service.create_user(
            name="Alice Admin",
            email="alice@example.com",
            role=UserRole.ADMIN
        )
        
        regular_user = user_service.create_user(
            name="Bob User",
            email="bob@example.com",
            role=UserRole.USER
        )
        
        # Get user by ID
        retrieved_user = user_service.get_user_by_id(admin_user.user_id)
        print(f"Retrieved user: {retrieved_user.name}")
        
        # Update user email
        updated_user = user_service.update_user_email(
            regular_user.user_id,
            "bob.updated@example.com"
        )
        print(f"Updated user email: {updated_user.email}")
        
        # Calculate statistics
        all_users = repository.get_all_users()
        stats = calculate_user_statistics(all_users)
        print(f"User statistics: {stats}")
        
    except (ValueError, UserAlreadyExistsError, UserNotFoundError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
