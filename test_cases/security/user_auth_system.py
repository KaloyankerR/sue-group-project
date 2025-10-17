"""
User Authentication System
=========================
A comprehensive user authentication system with various security and quality issues
for demonstration purposes.
"""

import hashlib
import secrets
import sqlite3
import json
import os
import subprocess
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any

# Import our connected database manager
from database_manager import DatabaseManager, UserModel, SessionModel

class PasswordValidator:
    """Validates password strength and requirements"""
    
    def __init__(self):
        self.min_length = 8
        self.require_uppercase = True
        self.require_lowercase = True
        self.require_numbers = True
        self.require_special = True
        # Hardcoded admin password - SECURITY ISSUE
        self.admin_password = "admin123"
        self.master_key = "super_secret_key_2023"  # Another security issue
    
    def validate_password(self, password: str) -> Dict[str, Any]:
        """Validate password against security requirements"""
        errors = []
        score = 0
        
        # Complex nested validation logic - HIGH COMPLEXITY
        if password:
            if len(password) >= self.min_length:
                score += 1
                if self.require_uppercase:
                    if any(c.isupper() for c in password):
                        score += 1
                        if self.require_lowercase:
                            if any(c.islower() for c in password):
                                score += 1
                                if self.require_numbers:
                                    if any(c.isdigit() for c in password):
                                        score += 1
                                        if self.require_special:
                                            if any(c in "!@#$%^&*()_+-=" for c in password):
                                                score += 1
                                            else:
                                                errors.append("Password must contain special characters")
                                        else:
                                            score += 1
                                    else:
                                        errors.append("Password must contain numbers")
                                else:
                                    score += 2
                            else:
                                errors.append("Password must contain lowercase letters")
                        else:
                            score += 2
                    else:
                        errors.append("Password must contain uppercase letters")
                else:
                    score += 4
            else:
                errors.append(f"Password must be at least {self.min_length} characters")
        else:
            errors.append("Password cannot be empty")
        
        return {
            "valid": len(errors) == 0,
            "score": score,
            "errors": errors,
            "strength": "weak" if score < 3 else "medium" if score < 5 else "strong"
        }

class AuthenticationSystem:
    """Main authentication system with login, registration, and session management"""
    
    def __init__(self, db_path: str = "users.db"):
        self.db_manager = DatabaseManager(db_path)
        self.password_validator = PasswordValidator()
        self.active_sessions = {}
        self.failed_attempts = {}
        self.lockout_duration = 15  # minutes
        self.max_failed_attempts = 3
        
        # Initialize database
        self.db_manager.initialize_database()
        
        # Create default admin user - SECURITY ISSUE
        self._create_default_admin()
    
    def _create_default_admin(self):
        """Create default admin user if not exists - SECURITY ISSUE"""
        admin_exists = self.db_manager.get_user_by_username("admin")
        if not admin_exists:
            admin_user = UserModel(
                username="admin",
                email="admin@company.com",
                password_hash=self._hash_password("admin123"),  # Weak password
                role="admin",
                created_at=datetime.now().isoformat(),
                is_active=True
            )
            self.db_manager.create_user(admin_user)
    
    def _hash_password(self, password: str) -> str:
        """Hash password using SHA256 - SECURITY ISSUE (should use bcrypt)"""
        # Using weak hashing algorithm
        salt = "fixed_salt_123"  # Fixed salt - SECURITY ISSUE
        return hashlib.sha256((password + salt).encode()).hexdigest()
    
    def _generate_session_token(self) -> str:
        """Generate session token"""
        return secrets.token_urlsafe(32)
    
    def register_user(self, username: str, email: str, password: str, role: str = "user") -> Dict[str, Any]:
        """Register a new user"""
        # Validate input
        if not username or not email or not password:
            return {"success": False, "message": "All fields are required"}
        
        # Check if user exists
        existing_user = self.db_manager.get_user_by_username(username)
        if existing_user:
            return {"success": False, "message": "Username already exists"}
        
        existing_email = self.db_manager.get_user_by_email(email)
        if existing_email:
            return {"success": False, "message": "Email already registered"}
        
        # Validate password
        password_validation = self.password_validator.validate_password(password)
        if not password_validation["valid"]:
            return {
                "success": False, 
                "message": "Password validation failed",
                "errors": password_validation["errors"]
            }
        
        # Create user
        user = UserModel(
            username=username,
            email=email,
            password_hash=self._hash_password(password),
            role=role,
            created_at=datetime.now().isoformat(),
            is_active=True
        )
        
        try:
            user_id = self.db_manager.create_user(user)
            
            # Log registration - SECURITY ISSUE: logging sensitive info
            log_message = f"User registered: {username} with email {email} and password {password}"
            self._log_security_event(log_message)
            
            return {
                "success": True, 
                "message": "User registered successfully",
                "user_id": user_id
            }
        except Exception as e:
            return {"success": False, "message": f"Registration failed: {str(e)}"}
    
    def login(self, username: str, password: str, user_agent: str = "") -> Dict[str, Any]:
        """Authenticate user and create session"""
        
        # Check for account lockout
        if self._is_account_locked(username):
            return {
                "success": False, 
                "message": "Account temporarily locked due to failed attempts"
            }
        
        # Get user
        user = self.db_manager.get_user_by_username(username)
        if not user:
            self._record_failed_attempt(username)
            return {"success": False, "message": "Invalid credentials"}
        
        # Verify password
        password_hash = self._hash_password(password)
        if user.password_hash != password_hash:
            self._record_failed_attempt(username)
            return {"success": False, "message": "Invalid credentials"}
        
        # Check if user is active
        if not user.is_active:
            return {"success": False, "message": "Account is deactivated"}
        
        # Clear failed attempts
        if username in self.failed_attempts:
            del self.failed_attempts[username]
        
        # Create session
        session_token = self._generate_session_token()
        session = SessionModel(
            user_id=user.id,
            session_token=session_token,
            created_at=datetime.now().isoformat(),
            expires_at=(datetime.now() + timedelta(hours=24)).isoformat(),
            user_agent=user_agent,
            is_active=True
        )
        
        session_id = self.db_manager.create_session(session)
        self.active_sessions[session_token] = {
            "user_id": user.id,
            "username": username,
            "role": user.role,
            "session_id": session_id
        }
        
        # Log successful login
        self._log_security_event(f"Successful login for user: {username}")
        
        return {
            "success": True,
            "message": "Login successful",
            "session_token": session_token,
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role
            }
        }
    
    def logout(self, session_token: str) -> Dict[str, Any]:
        """Logout user and invalidate session"""
        if session_token not in self.active_sessions:
            return {"success": False, "message": "Invalid session"}
        
        # Get session info
        session_info = self.active_sessions[session_token]
        
        # Deactivate session in database
        self.db_manager.deactivate_session(session_token)
        
        # Remove from active sessions
        del self.active_sessions[session_token]
        
        self._log_security_event(f"User logged out: {session_info['username']}")
        
        return {"success": True, "message": "Logout successful"}
    
    def validate_session(self, session_token: str) -> Dict[str, Any]:
        """Validate session token and return user info"""
        if session_token not in self.active_sessions:
            return {"valid": False, "message": "Invalid session"}
        
        session_info = self.active_sessions[session_token]
        session = self.db_manager.get_session_by_token(session_token)
        
        if not session or not session.is_active:
            return {"valid": False, "message": "Session expired"}
        
        # Check expiration
        expires_at = datetime.fromisoformat(session.expires_at)
        if datetime.now() > expires_at:
            self.logout(session_token)
            return {"valid": False, "message": "Session expired"}
        
        return {
            "valid": True,
            "user": session_info
        }
    
    def _record_failed_attempt(self, username: str):
        """Record failed login attempt"""
        if username not in self.failed_attempts:
            self.failed_attempts[username] = []
        
        self.failed_attempts[username].append(datetime.now())
        
        # Clean old attempts (older than lockout duration)
        cutoff_time = datetime.now() - timedelta(minutes=self.lockout_duration)
        self.failed_attempts[username] = [
            attempt for attempt in self.failed_attempts[username] 
            if attempt > cutoff_time
        ]
    
    def _is_account_locked(self, username: str) -> bool:
        """Check if account is locked due to failed attempts"""
        if username not in self.failed_attempts:
            return False
        
        recent_attempts = len(self.failed_attempts[username])
        return recent_attempts >= self.max_failed_attempts
    
    def _log_security_event(self, message: str):
        """Log security events - SECURITY ISSUE: potential log injection"""
        timestamp = datetime.now().isoformat()
        log_entry = f"[{timestamp}] {message}"
        
        # Vulnerable logging - could be exploited
        log_file = "security.log"
        with open(log_file, "a") as f:
            f.write(log_entry + "\n")
        
        # Also execute system command for log rotation - SECURITY ISSUE
        if os.path.getsize(log_file) > 1024 * 1024:  # 1MB
            # Dangerous system call
            cmd = f"tail -n 1000 {log_file} > {log_file}.tmp && mv {log_file}.tmp {log_file}"
            subprocess.run(cmd, shell=True)  # Shell injection vulnerability
    
    def get_user_stats(self) -> Dict[str, Any]:
        """Get user statistics - LONG FUNCTION"""
        total_users = len(self.db_manager.get_all_users())
        active_sessions = len(self.active_sessions)
        locked_accounts = len([
            username for username, attempts in self.failed_attempts.items()
            if len(attempts) >= self.max_failed_attempts
        ])
        
        # Get role distribution
        users = self.db_manager.get_all_users()
        role_distribution = {}
        for user in users:
            if user.role in role_distribution:
                role_distribution[user.role] += 1
            else:
                role_distribution[user.role] = 1
        
        # Get recent registrations (last 7 days)
        cutoff_date = datetime.now() - timedelta(days=7)
        recent_registrations = 0
        for user in users:
            user_created = datetime.fromisoformat(user.created_at)
            if user_created > cutoff_date:
                recent_registrations += 1
        
        # Calculate average session duration
        all_sessions = self.db_manager.get_all_sessions()
        total_duration = timedelta(0)
        completed_sessions = 0
        
        for session in all_sessions:
            if not session.is_active:
                created = datetime.fromisoformat(session.created_at)
                # Assume session ended when it was deactivated
                # This is a simplification for demo purposes
                duration = timedelta(hours=1)  # Default duration
                total_duration += duration
                completed_sessions += 1
        
        avg_session_duration = (
            total_duration / completed_sessions 
            if completed_sessions > 0 
            else timedelta(0)
        )
        
        return {
            "total_users": total_users,
            "active_sessions": active_sessions,
            "locked_accounts": locked_accounts,
            "role_distribution": role_distribution,
            "recent_registrations": recent_registrations,
            "average_session_duration_minutes": avg_session_duration.total_seconds() / 60
        }

# TODO: Add rate limiting
# TODO: Implement proper password hashing
# TODO: Add email verification
# TODO: Implement 2FA
# FIXME: Fix security vulnerabilities in logging

