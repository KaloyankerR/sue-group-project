"""
Documentation issues test file for code analysis
Contains various documentation problems and missing docstrings
"""

# Documentation Issue 1: No docstrings at all
def calculate_tax(amount, rate):
    return amount * rate

class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    def get_profile(self):
        return {"name": self.name, "email": self.email}

# Documentation Issue 2: Incomplete docstrings
def process_data(data):
    """Process data"""
    # Missing: parameters, return type, exceptions, examples
    return data.upper()

def validate_email(email):
    """Validates email address"""
    # Missing: parameter description, return type, validation rules
    return "@" in email and "." in email

# Documentation Issue 3: Outdated docstrings
def get_user_age(user_id):
    """
    Gets user age from database.
    
    Args:
        user_id: The user ID to look up
        
    Returns:
        int: User's age in years
        
    Note: This function is deprecated and will be removed in v2.0
    """
    # Actually returns user's birth year, not age!
    return 1990

# Documentation Issue 4: Misleading docstrings
def safe_divide(a, b):
    """
    Safely divides two numbers.
    
    Args:
        a: First number
        b: Second number (must not be zero)
        
    Returns:
        float: The result of a / b
        
    Raises:
        ValueError: If b is zero
    """
    # Actually doesn't raise ValueError, returns 0 instead!
    if b == 0:
        return 0
    return a / b

# Documentation Issue 5: Missing type hints with docstrings
def complex_calculation(x, y, z):
    """
    Performs a complex mathematical calculation.
    
    Args:
        x: First parameter (should be positive)
        y: Second parameter (should be between 0 and 1)
        z: Third parameter (should be an integer)
        
    Returns:
        The result of the calculation
        
    Raises:
        ValueError: If parameters are invalid
    """
    # Missing type hints: (float, float, int) -> float
    if x <= 0:
        raise ValueError("x must be positive")
    if not (0 < y < 1):
        raise ValueError("y must be between 0 and 1")
    if not isinstance(z, int):
        raise ValueError("z must be an integer")
    
    return (x ** y) * z

# Documentation Issue 6: Inconsistent documentation style
class DataProcessor:
    """Data processor class"""
    
    def __init__(self, config):
        """
        Initialize the data processor.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
    
    def process(self, data):
        """Process data"""
        # Inconsistent style - no Args, Returns, etc.
        return self._transform(data)
    
    def _transform(self, data):
        """Transforms the input data.
        
        Parameters:
            data: The data to transform
            
        Returns:
            Transformed data
        """
        # Different style - uses "Parameters" instead of "Args"
        return data.upper()

# Documentation Issue 7: Missing examples in docstrings
def fibonacci(n):
    """
    Calculate the nth Fibonacci number.
    
    Args:
        n: The position in the Fibonacci sequence
        
    Returns:
        The nth Fibonacci number
    """
    # Missing examples that would help users understand usage
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Documentation Issue 8: No documentation for complex algorithms
def quicksort(arr):
    # No docstring at all for a complex algorithm
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)

# Documentation Issue 9: Missing documentation for edge cases
def find_maximum(numbers):
    """
    Find the maximum value in a list of numbers.
    
    Args:
        numbers: List of numbers
        
    Returns:
        The maximum number in the list
    """
    # Missing documentation for edge cases:
    # - Empty list
    # - List with one element
    # - List with all negative numbers
    # - List with duplicates
    return max(numbers)

# Documentation Issue 10: No module-level documentation
# This module has no docstring explaining its purpose
# No explanation of what the module contains
# No usage examples
# No information about dependencies

# Documentation Issue 11: Missing documentation for configuration
class Config:
    """Configuration class with no documentation"""
    
    def __init__(self):
        # No documentation for what these values mean
        self.MAX_RETRIES = 3
        self.TIMEOUT = 30
        self.BASE_URL = "https://api.example.com"
        self.API_KEY = None  # No documentation about where to get this

# Documentation Issue 12: Missing documentation for error handling
def risky_operation(data):
    """
    Performs a risky operation on data.
    
    Args:
        data: The data to process
        
    Returns:
        Processed data
    """
    # Missing documentation about:
    # - What exceptions might be raised
    # - How to handle errors
    # - What to do if the operation fails
    try:
        # Some risky operation
        result = data / 0
        return result
    except ZeroDivisionError:
        return None

# Documentation Issue 13: No documentation for performance characteristics
def inefficient_search(items, target):
    """
    Search for target in items.
    
    Args:
        items: List of items to search
        target: Item to find
        
    Returns:
        Index of target if found, -1 otherwise
    """
    # Missing documentation about:
    # - Time complexity (O(n))
    # - Space complexity (O(1))
    # - When to use this vs other search methods
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1

# Documentation Issue 14: Missing documentation for side effects
def process_file(filename):
    """
    Process a file.
    
    Args:
        filename: Name of the file to process
        
    Returns:
        Processing result
    """
    # Missing documentation about side effects:
    # - Creates backup files
    # - Modifies the original file
    # - Logs to external systems
    # - Sends notifications
    
    # Create backup
    backup_name = f"{filename}.backup"
    with open(filename, 'r') as original, open(backup_name, 'w') as backup:
        backup.write(original.read())
    
    # Process file (modifies original)
    with open(filename, 'a') as f:
        f.write("\n# Processed")
    
    # Log to external system
    print(f"Processed file: {filename}")
    
    return "success"

# Documentation Issue 15: No documentation for thread safety
class SharedCounter:
    """Counter that might be used in multi-threaded environment"""
    
    def __init__(self):
        self.count = 0
    
    def increment(self):
        """Increment the counter"""
        # Missing documentation about:
        # - Thread safety (not thread-safe)
        # - Concurrent access behavior
        # - Whether synchronization is needed
        self.count += 1
    
    def get_count(self):
        """Get current count"""
        return self.count

# Documentation Issue 16: Missing documentation for data formats
def parse_user_data(data):
    """
    Parse user data.
    
    Args:
        data: User data
        
    Returns:
        Parsed user data
    """
    # Missing documentation about:
    # - Expected data format (JSON, XML, CSV?)
    # - Required fields
    # - Optional fields
    # - Data validation rules
    # - Example input format
    
    if isinstance(data, str):
        import json
        return json.loads(data)
    return data

# Documentation Issue 17: No documentation for environment requirements
def connect_to_database():
    """
    Connect to the database.
    
    Returns:
        Database connection
    """
    # Missing documentation about:
    # - Required environment variables
    # - Database server requirements
    # - Network requirements
    # - Authentication requirements
    
    host = os.environ.get('DB_HOST', 'localhost')
    port = os.environ.get('DB_PORT', '5432')
    # ... connection logic

# Documentation Issue 18: Missing documentation for version compatibility
def new_api_feature():
    """
    New API feature.
    
    Returns:
        Feature result
    """
    # Missing documentation about:
    # - Minimum version required
    # - Compatibility with older versions
    # - Migration notes
    # - Deprecation timeline
    
    return "new feature result"

if __name__ == "__main__":
    # Demonstrate some functions
    print("Testing documentation issues...")
    
    # Test functions with documentation issues
    tax = calculate_tax(100, 0.1)
    print(f"Tax: {tax}")
    
    user = User("John", "john@example.com")
    profile = user.get_profile()
    print(f"Profile: {profile}")
    
    # This might not work as expected due to misleading docs
    result = safe_divide(10, 0)
    print(f"Safe divide result: {result}")
    
    print("Documentation issues demonstration completed")
