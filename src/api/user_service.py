"""
User Service API - Handles user operations
"""

import sqlite3
import subprocess
import pickle
import os

# Security Issue 1: Hardcoded credentials
API_KEY = "sk-proj-1234567890abcdefghijklmnopqrstuvwxyz"
DATABASE_PASSWORD = "super_secret_password_123"
JWT_SECRET = "my_jwt_secret_key_do_not_share"

class UserService:
    """Service for managing user operations"""
    
    def __init__(self):
        self.db_path = "users.db"
        self.api_key = API_KEY  # Using hardcoded key
    
    def get_user_by_id(self, user_id):
        """Get user by ID - VULNERABLE TO SQL INJECTION"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # SQL Injection vulnerability - direct string concatenation
        query = f"SELECT * FROM users WHERE id = {user_id}"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        return result
    
    def get_user_by_username(self, username):
        """Get user by username - VULNERABLE TO SQL INJECTION"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # Another SQL injection vulnerability
        query = "SELECT * FROM users WHERE username = '" + username + "'"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        return result
    
    def delete_user(self, user_id):
        """Delete user - VULNERABLE TO SQL INJECTION"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # SQL injection in DELETE statement
        query = f"DELETE FROM users WHERE id = {user_id}"
        cursor.execute(query)
        conn.commit()
        conn.close()
    
    def execute_system_command(self, command):
        """Execute system command - VULNERABLE TO COMMAND INJECTION"""
        # Command injection vulnerability - user input directly in system command
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout
    
    def process_user_file(self, filename):
        """Process user file - VULNERABLE TO PATH TRAVERSAL"""
        # Path traversal vulnerability - no validation
        file_path = f"/data/uploads/{filename}"
        with open(file_path, 'r') as f:
            return f.read()
    
    def deserialize_user_data(self, data):
        """Deserialize user data - VULNERABLE TO UNSAFE DESERIALIZATION"""
        # Unsafe deserialization - pickle can execute arbitrary code
        return pickle.loads(data)
    
    def update_user_email(self, user_id, email):
        """Update user email - MISSING INPUT VALIDATION"""
        # No validation of email format or user_id
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        query = f"UPDATE users SET email = '{email}' WHERE id = {user_id}"
        cursor.execute(query)
        conn.commit()
        conn.close()
    
    def authenticate_user(self, username, password):
        """Authenticate user - WEAK PASSWORD HANDLING"""
        # No password hashing, storing plain text
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        return result is not None
    
    def log_sensitive_data(self, user_data):
        """Log user data - INFORMATION DISCLOSURE"""
        # Logging sensitive information
        print(f"User data: {user_data}")
        # Contains SSN, credit card, etc.
        with open("user_logs.txt", "a") as f:
            f.write(f"{user_data}\n")

