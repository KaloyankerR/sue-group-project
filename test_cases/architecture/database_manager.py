"""
Database Manager
===============
Database management system for user authentication with various code quality issues.
Connected to user_auth_system.py
"""

import sqlite3
import json
import os
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass
from datetime import datetime

@dataclass
class UserModel:
    """User data model"""
    username: str
    email: str
    password_hash: str
    role: str
    created_at: str
    is_active: bool
    id: Optional[int] = None
    last_login: Optional[str] = None
    profile_data: Optional[str] = None

@dataclass 
class SessionModel:
    """Session data model"""
    user_id: int
    session_token: str
    created_at: str
    expires_at: str
    user_agent: str
    is_active: bool
    id: Optional[int] = None
    ip_address: Optional[str] = None

class DatabaseManager:
    """Manages database operations for user authentication system"""
    
    def __init__(self, db_path: str = "users.db"):
        self.db_path = db_path
        self.connection = None
        # Hardcoded database credentials - SECURITY ISSUE
        self.db_user = "admin"
        self.db_password = "password123"
        self.encryption_key = "hardcoded_key_456"  # Another security issue
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection with error handling"""
        try:
            if self.connection is None:
                self.connection = sqlite3.connect(self.db_path)
                self.connection.row_factory = sqlite3.Row
            return self.connection
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            raise
    
    def initialize_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT DEFAULT 'user',
                created_at TEXT NOT NULL,
                last_login TEXT,
                is_active BOOLEAN DEFAULT 1,
                profile_data TEXT
            )
        """)
        
        # Create sessions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                session_token TEXT UNIQUE NOT NULL,
                created_at TEXT NOT NULL,
                expires_at TEXT NOT NULL,
                user_agent TEXT,
                ip_address TEXT,
                is_active BOOLEAN DEFAULT 1,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)
        
        # Create audit log table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                action TEXT NOT NULL,
                details TEXT,
                timestamp TEXT NOT NULL,
                ip_address TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)
        
        conn.commit()
    
    def create_user(self, user: UserModel) -> int:
        """Create new user in database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Vulnerable SQL construction - potential injection
            query = f"""
                INSERT INTO users (username, email, password_hash, role, created_at, is_active, profile_data)
                VALUES ('{user.username}', '{user.email}', '{user.password_hash}', 
                        '{user.role}', '{user.created_at}', {1 if user.is_active else 0}, 
                        '{user.profile_data or ""}')
            """
            
            # This is vulnerable to SQL injection - SECURITY ISSUE
            cursor.execute(query)
            user_id = cursor.lastrowid
            conn.commit()
            
            # Log user creation
            self._log_audit_event(user_id, "USER_CREATED", f"User {user.username} created")
            
            return user_id
            
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Error creating user: {e}")
            raise
    
    def get_user_by_username(self, username: str) -> Optional[UserModel]:
        """Get user by username - vulnerable to SQL injection"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Vulnerable query construction - SECURITY ISSUE
        query = f"SELECT * FROM users WHERE username = '{username}' AND is_active = 1"
        
        try:
            cursor.execute(query)
            row = cursor.fetchone()
            
            if row:
                return UserModel(
                    id=row['id'],
                    username=row['username'],
                    email=row['email'],
                    password_hash=row['password_hash'],
                    role=row['role'],
                    created_at=row['created_at'],
                    last_login=row['last_login'],
                    is_active=bool(row['is_active']),
                    profile_data=row['profile_data']
                )
            return None
            
        except sqlite3.Error as e:
            print(f"Error fetching user: {e}")
            return None
    
    def get_user_by_email(self, email: str) -> Optional[UserModel]:
        """Get user by email with similar vulnerability"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Another vulnerable query - SECURITY ISSUE
        query = f"SELECT * FROM users WHERE email = '{email}' AND is_active = 1"
        
        try:
            cursor.execute(query)
            row = cursor.fetchone()
            
            if row:
                return UserModel(
                    id=row['id'],
                    username=row['username'],
                    email=row['email'],
                    password_hash=row['password_hash'],
                    role=row['role'],
                    created_at=row['created_at'],
                    last_login=row['last_login'],
                    is_active=bool(row['is_active']),
                    profile_data=row['profile_data']
                )
            return None
            
        except sqlite3.Error as e:
            print(f"Error fetching user by email: {e}")
            return None
    
    def update_user_login_time(self, user_id: int):
        """Update user's last login time"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        current_time = datetime.now().isoformat()
        
        try:
            cursor.execute(
                "UPDATE users SET last_login = ? WHERE id = ?",
                (current_time, user_id)
            )
            conn.commit()
            
            self._log_audit_event(user_id, "LOGIN", "User logged in")
            
        except sqlite3.Error as e:
            print(f"Error updating login time: {e}")
    
    def create_session(self, session: SessionModel) -> int:
        """Create new session"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO sessions (user_id, session_token, created_at, expires_at, 
                                    user_agent, ip_address, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                session.user_id, session.session_token, session.created_at,
                session.expires_at, session.user_agent, session.ip_address,
                1 if session.is_active else 0
            ))
            
            session_id = cursor.lastrowid
            conn.commit()
            
            self._log_audit_event(session.user_id, "SESSION_CREATED", "New session created")
            
            return session_id
            
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Error creating session: {e}")
            raise
    
    def get_session_by_token(self, session_token: str) -> Optional[SessionModel]:
        """Get session by token - potential vulnerability"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Vulnerable to injection if token is not properly validated
        query = f"SELECT * FROM sessions WHERE session_token = '{session_token}'"
        
        try:
            cursor.execute(query)
            row = cursor.fetchone()
            
            if row:
                return SessionModel(
                    id=row['id'],
                    user_id=row['user_id'],
                    session_token=row['session_token'],
                    created_at=row['created_at'],
                    expires_at=row['expires_at'],
                    user_agent=row['user_agent'],
                    ip_address=row['ip_address'],
                    is_active=bool(row['is_active'])
                )
            return None
            
        except sqlite3.Error as e:
            print(f"Error fetching session: {e}")
            return None
    
    def deactivate_session(self, session_token: str):
        """Deactivate session"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Get session info first for logging
            session = self.get_session_by_token(session_token)
            
            cursor.execute(
                "UPDATE sessions SET is_active = 0 WHERE session_token = ?",
                (session_token,)
            )
            conn.commit()
            
            if session:
                self._log_audit_event(session.user_id, "SESSION_DEACTIVATED", "Session ended")
            
        except sqlite3.Error as e:
            print(f"Error deactivating session: {e}")
    
    def get_all_users(self) -> List[UserModel]:
        """Get all users - potentially expensive operation"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        users = []
        
        try:
            cursor.execute("SELECT * FROM users ORDER BY created_at DESC")
            rows = cursor.fetchall()
            
            for row in rows:
                users.append(UserModel(
                    id=row['id'],
                    username=row['username'],
                    email=row['email'],
                    password_hash=row['password_hash'],
                    role=row['role'],
                    created_at=row['created_at'],
                    last_login=row['last_login'],
                    is_active=bool(row['is_active']),
                    profile_data=row['profile_data']
                ))
            
            return users
            
        except sqlite3.Error as e:
            print(f"Error fetching all users: {e}")
            return []
    
    def get_all_sessions(self) -> List[SessionModel]:
        """Get all sessions - another expensive operation"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        sessions = []
        
        try:
            cursor.execute("SELECT * FROM sessions ORDER BY created_at DESC")
            rows = cursor.fetchall()
            
            for row in rows:
                sessions.append(SessionModel(
                    id=row['id'],
                    user_id=row['user_id'],
                    session_token=row['session_token'],
                    created_at=row['created_at'],
                    expires_at=row['expires_at'],
                    user_agent=row['user_agent'],
                    ip_address=row['ip_address'],
                    is_active=bool(row['is_active'])
                ))
            
            return sessions
            
        except sqlite3.Error as e:
            print(f"Error fetching all sessions: {e}")
            return []
    
    def _log_audit_event(self, user_id: Optional[int], action: str, details: str, ip_address: str = None):
        """Log audit events - vulnerable to injection"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        timestamp = datetime.now().isoformat()
        
        try:
            # Vulnerable query construction - SECURITY ISSUE
            query = f"""
                INSERT INTO audit_log (user_id, action, details, timestamp, ip_address)
                VALUES ({user_id or 'NULL'}, '{action}', '{details}', '{timestamp}', '{ip_address or ''}')
            """
            
            cursor.execute(query)
            conn.commit()
            
        except sqlite3.Error as e:
            print(f"Error logging audit event: {e}")
    
    def cleanup_expired_sessions(self):
        """Clean up expired sessions - complex cleanup logic"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        current_time = datetime.now()
        
        try:
            # Get expired sessions first
            cursor.execute("SELECT * FROM sessions WHERE is_active = 1")
            sessions = cursor.fetchall()
            
            expired_count = 0
            
            # Complex nested logic for cleanup - HIGH COMPLEXITY
            for session in sessions:
                expires_at = datetime.fromisoformat(session['expires_at'])
                if current_time > expires_at:
                    # Deactivate expired session
                    cursor.execute(
                        "UPDATE sessions SET is_active = 0 WHERE id = ?",
                        (session['id'],)
                    )
                    expired_count += 1
                    
                    # Log cleanup
                    self._log_audit_event(
                        session['user_id'], 
                        "SESSION_EXPIRED", 
                        f"Session {session['session_token']} expired and cleaned up"
                    )
            
            # Also clean up old audit logs (keep only last 10000 entries)
            cursor.execute("SELECT COUNT(*) FROM audit_log")
            count = cursor.fetchone()[0]
            
            if count > 10000:
                # Delete oldest entries
                cursor.execute("""
                    DELETE FROM audit_log 
                    WHERE id NOT IN (
                        SELECT id FROM audit_log 
                        ORDER BY timestamp DESC 
                        LIMIT 10000
                    )
                """)
            
            conn.commit()
            print(f"Cleaned up {expired_count} expired sessions")
            
        except sqlite3.Error as e:
            conn.rollback()
            print(f"Error during cleanup: {e}")
    
    def backup_database(self, backup_path: str):
        """Backup database - potential security issues"""
        try:
            # Simple file copy - not secure for sensitive data
            import shutil
            shutil.copy2(self.db_path, backup_path)
            
            # Log backup
            self._log_audit_event(None, "DATABASE_BACKUP", f"Database backed up to {backup_path}")
            
            print(f"Database backed up to {backup_path}")
            
        except Exception as e:
            print(f"Backup failed: {e}")
    
    def get_user_activity_report(self, user_id: int) -> Dict[str, Any]:
        """Generate user activity report - complex reporting logic"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Get user info
            cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
            user_row = cursor.fetchone()
            
            if not user_row:
                return {"error": "User not found"}
            
            # Get session statistics
            cursor.execute("""
                SELECT COUNT(*) as total_sessions,
                       COUNT(CASE WHEN is_active = 1 THEN 1 END) as active_sessions
                FROM sessions WHERE user_id = ?
            """, (user_id,))
            session_stats = cursor.fetchone()
            
            # Get audit log entries
            cursor.execute("""
                SELECT action, COUNT(*) as count
                FROM audit_log 
                WHERE user_id = ? 
                GROUP BY action
                ORDER BY count DESC
            """, (user_id,))
            audit_stats = cursor.fetchall()
            
            # Get recent activity
            cursor.execute("""
                SELECT action, details, timestamp
                FROM audit_log
                WHERE user_id = ?
                ORDER BY timestamp DESC
                LIMIT 10
            """, (user_id,))
            recent_activity = cursor.fetchall()
            
            return {
                "user": {
                    "id": user_row['id'],
                    "username": user_row['username'],
                    "email": user_row['email'],
                    "role": user_row['role'],
                    "created_at": user_row['created_at'],
                    "last_login": user_row['last_login'],
                    "is_active": bool(user_row['is_active'])
                },
                "session_stats": {
                    "total_sessions": session_stats['total_sessions'],
                    "active_sessions": session_stats['active_sessions']
                },
                "audit_stats": [
                    {"action": row['action'], "count": row['count']} 
                    for row in audit_stats
                ],
                "recent_activity": [
                    {
                        "action": row['action'],
                        "details": row['details'],
                        "timestamp": row['timestamp']
                    }
                    for row in recent_activity
                ]
            }
            
        except sqlite3.Error as e:
            print(f"Error generating activity report: {e}")
            return {"error": str(e)}
    
    def close_connection(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None
    
    def __del__(self):
        """Cleanup on destruction"""
        self.close_connection()

# TODO: Implement proper SQL injection prevention
# TODO: Add database connection pooling
# TODO: Implement proper backup encryption
# FIXME: Remove hardcoded credentials
# FIXME: Fix SQL injection vulnerabilities

