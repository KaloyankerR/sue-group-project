"""
Testing issues test file for code analysis
Contains various testing anti-patterns and problems
"""

import unittest
from unittest.mock import Mock, patch
import os
import sys

# Testing Problem 1: No tests at all
class Calculator:
    """Class with no tests - this is a testing issue"""
    
    def add(self, a, b):
        return a + b
    
    def divide(self, a, b):
        return a / b  # No error handling
    
    def complex_calculation(self, x, y, z):
        """Complex method that should be thoroughly tested"""
        if x < 0:
            return None
        result = (x * y) + (y * z) - (x * z)
        return result ** 0.5

# Testing Problem 2: Brittle tests
class BrittleTestExample(unittest.TestCase):
    """Examples of brittle tests that are hard to maintain"""
    
    def test_user_creation_brittle(self):
        """Brittle test - depends on external state"""
        # This test is brittle because it depends on:
        # 1. Database state
        # 2. File system state  
        # 3. Network connectivity
        # 4. Specific timing
        
        # Hard-coded values make test brittle
        user_data = {
            "id": 12345,  # Brittle - what if this ID already exists?
            "name": "Test User",
            "email": "test@example.com"
        }
        
        # Test depends on external file
        with open("config.json", "r") as f:
            config = f.read()
        
        # Test depends on specific database state
        result = self.create_user_in_database(user_data)
        self.assertEqual(result["id"], 12345)  # Brittle assertion
    
    def create_user_in_database(self, user_data):
        """Mock database operation"""
        return user_data

# Testing Problem 3: Test without assertions
class NoAssertionTest(unittest.TestCase):
    """Tests that don't actually verify anything"""
    
    def test_method_called_without_assertion(self):
        """Test that calls method but doesn't verify result"""
        calculator = Calculator()
        result = calculator.add(2, 3)
        # No assertion! Test passes regardless of result
        print(f"Result: {result}")  # Just prints - doesn't verify
    
    def test_exception_handling_without_assertion(self):
        """Test that doesn't verify exception behavior"""
        calculator = Calculator()
        try:
            calculator.divide(10, 0)
        except ZeroDivisionError:
            pass  # Catches exception but doesn't verify it was raised correctly

# Testing Problem 4: Testing implementation details
class ImplementationDetailTest(unittest.TestCase):
    """Tests that verify implementation details instead of behavior"""
    
    def test_internal_structure(self):
        """Bad - testing internal structure"""
        user = User("John", "john@example.com")
        
        # Testing implementation details instead of behavior
        self.assertEqual(len(user._internal_cache), 0)  # Bad - testing private attribute
        self.assertIsInstance(user._database_connection, Mock)  # Bad - testing internal state
    
    def test_method_call_order(self):
        """Bad - testing method call order"""
        mock_service = Mock()
        processor = DataProcessor(mock_service)
        
        processor.process_data([1, 2, 3])
        
        # Testing implementation details - call order
        mock_service.validate.assert_called_before(mock_service.process)  # Brittle

class User:
    """Sample class for testing"""
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self._internal_cache = {}
        self._database_connection = Mock()

class DataProcessor:
    """Sample class for testing"""
    def __init__(self, service):
        self.service = service
    
    def process_data(self, data):
        self.service.validate(data)
        self.service.process(data)

# Testing Problem 5: Over-mocking
class OverMockedTest(unittest.TestCase):
    """Tests that mock too much, reducing test value"""
    
    @patch('os.path.exists')
    @patch('os.makedirs')
    @patch('builtins.open')
    @patch('json.load')
    @patch('json.dump')
    def test_file_processing_over_mocked(self, mock_dump, mock_load, mock_open, 
                                       mock_makedirs, mock_exists):
        """Over-mocked test - mocks everything"""
        # Mocking everything makes test less valuable
        mock_exists.return_value = False
        mock_makedirs.return_value = True
        mock_open.return_value = Mock()
        mock_load.return_value = {"key": "value"}
        
        processor = FileProcessor()
        result = processor.process_file("test.json")
        
        # Test doesn't verify actual file processing logic
        mock_load.assert_called_once()

class FileProcessor:
    """Sample file processor"""
    def process_file(self, filename):
        with open(filename, 'r') as f:
            import json
            data = json.load(f)
        return data

# Testing Problem 6: Test data pollution
class TestDataPollution(unittest.TestCase):
    """Tests that pollute shared test data"""
    
    def setUp(self):
        """Setup that creates shared state"""
        self.shared_data = {"users": [], "orders": []}  # Shared mutable state
    
    def test_add_user_pollutes_data(self):
        """Test that modifies shared data"""
        self.shared_data["users"].append({"id": 1, "name": "User 1"})
        self.assertEqual(len(self.shared_data["users"]), 1)
    
    def test_add_order_pollutes_data(self):
        """Test that sees pollution from previous test"""
        # This test might fail if run after the previous one
        # because shared_data is polluted
        self.shared_data["orders"].append({"id": 1, "total": 100})
        self.assertEqual(len(self.shared_data["orders"]), 1)
        # But users list might not be empty due to pollution

# Testing Problem 7: Flaky tests
class FlakyTest(unittest.TestCase):
    """Tests that are flaky - sometimes pass, sometimes fail"""
    
    def test_timing_dependent(self):
        """Flaky test - depends on timing"""
        import time
        start_time = time.time()
        
        # Some operation that takes variable time
        time.sleep(0.1)  # Simulate work
        
        elapsed = time.time() - start_time
        # This assertion might fail on slow machines
        self.assertLess(elapsed, 0.05)  # Flaky - timing dependent
    
    def test_random_dependent(self):
        """Flaky test - depends on random values"""
        import random
        random.seed()  # No fixed seed
        
        # Test that depends on random values
        random_value = random.randint(1, 100)
        self.assertGreater(random_value, 50)  # Flaky - might fail randomly

# Testing Problem 8: Test that doesn't test edge cases
class MissingEdgeCaseTest(unittest.TestCase):
    """Tests that miss important edge cases"""
    
    def test_divide_normal_case_only(self):
        """Only tests normal case, misses edge cases"""
        calculator = Calculator()
        
        # Only tests normal case
        result = calculator.divide(10, 2)
        self.assertEqual(result, 5)
        
        # Missing edge cases:
        # - Division by zero
        # - Negative numbers
        # - Very large numbers
        # - Decimal inputs
        # - Zero dividend

# Testing Problem 9: Tests with unclear names
class UnclearTestNames(unittest.TestCase):
    """Tests with unclear or misleading names"""
    
    def test_1(self):
        """Unclear test name"""
        pass
    
    def test_stuff(self):
        """Vague test name"""
        pass
    
    def test_works(self):
        """Unclear what 'works' means"""
        pass
    
    def test_user(self):
        """Unclear what aspect of user is being tested"""
        pass

# Testing Problem 10: Integration tests masquerading as unit tests
class IntegrationTestAsUnitTest(unittest.TestCase):
    """Tests that are actually integration tests but called unit tests"""
    
    def test_user_registration_integration(self):
        """This is an integration test, not a unit test"""
        # This test touches:
        # - Database
        # - File system
        # - Email service
        # - External API
        
        user_service = UserService()
        email_service = EmailService()
        database = Database()
        
        # Real integration test
        user = user_service.register_user("John", "john@example.com")
        database.save_user(user)
        email_service.send_welcome_email(user.email)
        
        # Verifies integration between multiple systems
        saved_user = database.get_user(user.id)
        self.assertEqual(saved_user.name, "John")

class UserService:
    def register_user(self, name, email):
        return {"id": 1, "name": name, "email": email}

class EmailService:
    def send_welcome_email(self, email):
        return True

class Database:
    def save_user(self, user):
        return True
    
    def get_user(self, user_id):
        return {"id": user_id, "name": "John", "email": "john@example.com"}

# Testing Problem 11: Tests that don't clean up
class NoCleanupTest(unittest.TestCase):
    """Tests that don't clean up resources"""
    
    def test_creates_temp_files(self):
        """Test that creates files but doesn't clean up"""
        # Creates temporary files
        with open("temp_test_file.txt", "w") as f:
            f.write("test data")
        
        # Test logic here
        self.assertTrue(os.path.exists("temp_test_file.txt"))
        
        # Forgot to clean up - file remains after test
        # os.remove("temp_test_file.txt")  # Missing cleanup

if __name__ == "__main__":
    # Run some of the problematic tests to demonstrate issues
    unittest.main(verbosity=2)
