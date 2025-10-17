"""
Security vulnerabilities test file for code analysis
Contains various security issues for testing
"""

import os
import subprocess
import pickle
import sqlite3

# Security Issue 1: SQL Injection vulnerability
def get_user_by_id(user_id):
    """Vulnerable to SQL injection"""
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # This is vulnerable to SQL injection!
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchall()

# Security Issue 2: Command injection
def run_system_command(user_input):
    """Vulnerable to command injection"""
    # Dangerous - user input directly in system command
    os.system(f"ls {user_input}")

# Security Issue 3: Hardcoded credentials
API_KEY = "sk-1234567890abcdef"
DATABASE_PASSWORD = "admin123"
SECRET_TOKEN = "super_secret_token_here"

# Security Issue 4: Unsafe deserialization
def load_user_data(data):
    """Vulnerable to pickle deserialization attacks"""
    return pickle.loads(data)

# Security Issue 5: Path traversal
def read_file(filename):
    """Vulnerable to path traversal attacks"""
    with open(filename, 'r') as f:
        return f.read()

# Security Issue 6: Weak encryption
def encrypt_password(password):
    """Using weak encryption"""
    # This is just base64, not real encryption!
    import base64
    return base64.b64encode(password.encode()).decode()

# Security Issue 7: Missing input validation
def process_payment(amount, card_number):
    """Missing input validation"""
    # No validation of amount or card_number
    print(f"Processing payment of ${amount} with card {card_number}")

# Security Issue 8: Information disclosure
def get_user_profile(user_id):
    """May leak sensitive information"""
    user_data = {
        "id": user_id,
        "email": "user@example.com",
        "ssn": "123-45-6789",  # SSN should not be in logs
        "credit_score": 750,
        "salary": 75000
    }
    print(f"User profile: {user_data}")  # Logging sensitive data
    return user_data

if __name__ == "__main__":
    # Demonstrating vulnerabilities
    get_user_by_id("1 OR 1=1")  # SQL injection
    run_system_command("; rm -rf /")  # Command injection
    process_payment(-100, "1234567890123456")  # Invalid inputs
