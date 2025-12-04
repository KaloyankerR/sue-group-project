"""
API Configuration - Configuration settings for API endpoints
"""

# Configuration Issue 1: Hardcoded production URLs
API_BASE_URL = "https://api.production.com/v1"
DATABASE_URL = "postgresql://admin:password123@prod-db.example.com:5432/mydb"
REDIS_URL = "redis://prod-redis.example.com:6379"

# Configuration Issue 2: Insecure default values
API_KEY = "default_api_key_12345"  # Should use environment variable
SECRET_KEY = "default_secret_key"  # Should use environment variable
DEBUG_MODE = True  # Should be False in production

# Configuration Issue 3: Missing environment variable handling
# No code to read from environment variables
# No fallback mechanism
# No validation

# Configuration Issue 4: Hardcoded credentials
DATABASE_USERNAME = "admin"
DATABASE_PASSWORD = "password123"
REDIS_PASSWORD = "redis_password"

# Configuration Issue 5: No validation of configuration values
MAX_RETRIES = 3  # No validation that this is a positive integer
TIMEOUT_SECONDS = 30  # No validation that this is reasonable
RATE_LIMIT = 1000  # No validation

# Configuration Issue 6: Sensitive data in code
JWT_SECRET = "my_jwt_secret_do_not_commit"
ENCRYPTION_KEY = "encryption_key_123456789"

# Configuration Issue 7: Production settings hardcoded
LOG_LEVEL = "DEBUG"  # Should be INFO or WARNING in production
ENABLE_METRICS = True
METRICS_ENDPOINT = "https://metrics.production.com/collect"

# Configuration Issue 8: No configuration validation function
# No checks to ensure required values are set
# No checks for invalid combinations
# No type checking

class APIConfig:
    """API Configuration class - MISSING ENVIRONMENT VARIABLE HANDLING"""
    
    def __init__(self):
        # Using hardcoded values instead of environment variables
        self.api_base_url = API_BASE_URL
        self.database_url = DATABASE_URL
        self.redis_url = REDIS_URL
        self.api_key = API_KEY
        self.secret_key = SECRET_KEY
        self.debug_mode = DEBUG_MODE
    
    def get_database_config(self):
        """Get database configuration - RETURNS HARDCODED VALUES"""
        return {
            "url": DATABASE_URL,
            "username": DATABASE_USERNAME,
            "password": DATABASE_PASSWORD
        }
    
    def validate(self):
        """Validate configuration - NO ACTUAL VALIDATION"""
        # Empty validation function - doesn't validate anything
        return True

