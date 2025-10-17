"""
Architecture problems test file for code analysis
Contains various architectural anti-patterns and design issues
"""

import os
import sys
import json
import requests
import sqlite3
import smtplib
from email.mime.text import MIMEText

# Architecture Problem 1: God Class - doing too much
class UserManager:
    """This class has too many responsibilities"""
    
    def __init__(self):
        self.users = []
        self.db_connection = None
        self.email_server = None
        self.logger = None
        self.cache = {}
        self.config = {}
    
    def create_user(self, user_data):
        """Creates a user"""
        # Database operations
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", 
                      (user_data['name'], user_data['email']))
        conn.commit()
        conn.close()
        
        # Email operations
        self.send_welcome_email(user_data['email'])
        
        # Logging operations
        self.log_user_creation(user_data)
        
        # Cache operations
        self.cache[user_data['email']] = user_data
        
        # File system operations
        self.create_user_directory(user_data['email'])
        
        return True
    
    def send_welcome_email(self, email):
        """Email functionality mixed with user management"""
        msg = MIMEText("Welcome!")
        msg['Subject'] = "Welcome to our service"
        msg['From'] = "noreply@company.com"
        msg['To'] = email
        
        # This should be in a separate EmailService class
        server = smtplib.SMTP('smtp.company.com', 587)
        server.starttls()
        server.login("noreply@company.com", "password")
        server.send_message(msg)
        server.quit()
    
    def log_user_creation(self, user_data):
        """Logging functionality mixed with user management"""
        with open('user_creation.log', 'a') as f:
            f.write(f"User created: {user_data['name']}\n")
    
    def create_user_directory(self, email):
        """File system operations mixed with user management"""
        user_dir = f"users/{email.replace('@', '_')}"
        os.makedirs(user_dir, exist_ok=True)

# Architecture Problem 2: Tight Coupling
class OrderProcessor:
    """Tightly coupled to specific implementations"""
    
    def __init__(self):
        # Direct instantiation creates tight coupling
        self.payment_processor = PayPalProcessor()  # Tight coupling
        self.inventory_service = MySQLInventoryService()  # Tight coupling
        self.email_service = GmailEmailService()  # Tight coupling
    
    def process_order(self, order):
        """Processes an order with tight coupling"""
        # Can't easily swap out payment processors
        payment_result = self.payment_processor.charge(order.total)
        
        # Can't easily swap out inventory services
        inventory_result = self.inventory_service.reserve_items(order.items)
        
        # Can't easily swap out email services
        email_result = self.email_service.send_confirmation(order.customer_email)
        
        return payment_result and inventory_result and email_result

class PayPalProcessor:
    def charge(self, amount):
        return True

class MySQLInventoryService:
    def reserve_items(self, items):
        return True

class GmailEmailService:
    def send_confirmation(self, email):
        return True

# Architecture Problem 3: Circular Dependencies
class UserService:
    """Circular dependency with OrderService"""
    
    def __init__(self):
        self.order_service = None  # Will be set later
    
    def set_order_service(self, order_service):
        self.order_service = order_service
    
    def get_user_orders(self, user_id):
        return self.order_service.get_orders_by_user(user_id)

class OrderService:
    """Circular dependency with UserService"""
    
    def __init__(self):
        self.user_service = None  # Will be set later
    
    def set_user_service(self, user_service):
        self.user_service = user_service
    
    def get_orders_by_user(self, user_id):
        user = self.user_service.get_user(user_id)
        return []

# Architecture Problem 4: Violation of Single Responsibility Principle
class FileProcessor:
    """Does file processing, validation, encryption, and logging"""
    
    def process_file(self, filename):
        """Multiple responsibilities in one method"""
        # Responsibility 1: File I/O
        with open(filename, 'r') as f:
            content = f.read()
        
        # Responsibility 2: Data validation
        if not self.validate_content(content):
            raise ValueError("Invalid content")
        
        # Responsibility 3: Data processing
        processed_content = self.transform_content(content)
        
        # Responsibility 4: Encryption
        encrypted_content = self.encrypt_content(processed_content)
        
        # Responsibility 5: Logging
        self.log_processing(filename, len(encrypted_content))
        
        # Responsibility 6: Database operations
        self.save_to_database(filename, encrypted_content)
        
        return encrypted_content
    
    def validate_content(self, content):
        return len(content) > 0
    
    def transform_content(self, content):
        return content.upper()
    
    def encrypt_content(self, content):
        # Simple encryption simulation
        return content.encode('base64')
    
    def log_processing(self, filename, size):
        with open('processing.log', 'a') as f:
            f.write(f"Processed {filename}, size: {size}\n")
    
    def save_to_database(self, filename, content):
        conn = sqlite3.connect('files.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO processed_files (filename, content) VALUES (?, ?)",
                      (filename, content))
        conn.commit()
        conn.close()

# Architecture Problem 5: Anemic Domain Model
class User:
    """Anemic domain model - just data, no behavior"""
    
    def __init__(self, user_id, name, email, age):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.age = age

class UserDataAccess:
    """Business logic separated from domain model"""
    
    def __init__(self):
        self.users = []
    
    def create_user(self, user_id, name, email, age):
        # Business logic in data access layer
        if age < 18:
            raise ValueError("User must be 18 or older")
        if "@" not in email:
            raise ValueError("Invalid email format")
        
        user = User(user_id, name, email, age)
        self.users.append(user)
        return user
    
    def update_user_email(self, user_id, new_email):
        # Business logic in data access layer
        if "@" not in new_email:
            raise ValueError("Invalid email format")
        
        for user in self.users:
            if user.user_id == user_id:
                user.email = new_email
                return user
        return None

# Architecture Problem 6: Service Locator Anti-pattern
class ServiceLocator:
    """Service locator anti-pattern"""
    
    _services = {}
    
    @classmethod
    def register(cls, service_name, service_instance):
        cls._services[service_name] = service_instance
    
    @classmethod
    def get(cls, service_name):
        return cls._services.get(service_name)

class OrderServiceWithLocator:
    """Uses service locator anti-pattern"""
    
    def process_order(self, order):
        # Hidden dependencies through service locator
        payment_service = ServiceLocator.get('payment')
        inventory_service = ServiceLocator.get('inventory')
        email_service = ServiceLocator.get('email')
        
        payment_result = payment_service.charge(order.total)
        inventory_result = inventory_service.reserve_items(order.items)
        email_result = email_service.send_confirmation(order.customer_email)
        
        return payment_result and inventory_result and email_result

# Architecture Problem 7: Fat Interface
class UserRepository:
    """Fat interface with too many methods"""
    
    def create_user(self, user_data):
        pass
    
    def get_user_by_id(self, user_id):
        pass
    
    def get_user_by_email(self, email):
        pass
    
    def get_user_by_name(self, name):
        pass
    
    def get_user_by_age(self, age):
        pass
    
    def get_user_by_department(self, department):
        pass
    
    def get_user_by_role(self, role):
        pass
    
    def get_user_by_status(self, status):
        pass
    
    def update_user(self, user_id, user_data):
        pass
    
    def update_user_email(self, user_id, email):
        pass
    
    def update_user_name(self, user_id, name):
        pass
    
    def update_user_age(self, user_id, age):
        pass
    
    def update_user_department(self, user_id, department):
        pass
    
    def update_user_role(self, user_id, role):
        pass
    
    def update_user_status(self, user_id, status):
        pass
    
    def delete_user(self, user_id):
        pass
    
    def get_all_users(self):
        pass
    
    def get_users_count(self):
        pass
    
    def search_users(self, query):
        pass
    
    def export_users(self, format):
        pass
    
    def import_users(self, data):
        pass

# Architecture Problem 8: Feature Envy
class Customer:
    """Customer class that envies Order's methods"""
    
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email
    
    def get_total_spent(self, orders):
        """Feature envy - should be in Order class"""
        total = 0
        for order in orders:
            if order.customer_id == self.customer_id:
                total += order.calculate_total()  # Envying Order's method
        return total
    
    def get_order_count(self, orders):
        """Feature envy - should be in Order class"""
        count = 0
        for order in orders:
            if order.customer_id == self.customer_id:
                count += 1
        return count

class Order:
    """Order class that other classes envy"""
    
    def __init__(self, order_id, customer_id, items):
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
    
    def calculate_total(self):
        """Method that other classes want to use"""
        return sum(item['price'] * item['quantity'] for item in self.items)

if __name__ == "__main__":
    # Demonstrate architecture problems
    
    # God Class
    user_manager = UserManager()
    
    # Tight Coupling
    order_processor = OrderProcessor()
    
    # Circular Dependencies
    user_service = UserService()
    order_service = OrderService()
    user_service.set_order_service(order_service)
    order_service.set_user_service(user_service)
    
    # Multiple Responsibilities
    file_processor = FileProcessor()
    
    # Anemic Domain Model
    user_dao = UserDataAccess()
    
    print("Architecture problems demonstration completed")
