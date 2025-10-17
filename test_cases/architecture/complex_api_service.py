"""
Complex API Service with Multiple Quality Issues
This file intentionally contains various code quality problems for testing SUE
"""

import requests
import json
import os
from typing import Dict, Any
import hashlib
import time

# Hardcoded API key (security issue)
API_KEY = "sk-1234567890abcdef"
BASE_URL = "https://api.example.com"

class APIService:
    def __init__(self):
        self.session = requests.Session()
        self.cache = {}
        self.retry_count = 0
        
    def authenticate(self, username, password):
        # SQL injection vulnerability
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        
        # Hardcoded credentials
        if username == "admin" and password == "password123":
            return True
        return False
    
    def make_request(self, endpoint, method="GET", data=None, headers=None, timeout=30, retries=3, cache_enabled=True, validate_ssl=True, follow_redirects=True):
        """
        Function with too many parameters (violates policy)
        """
        url = BASE_URL + endpoint
        
        # Redundant API calls
        self.session.get(url + "/health")  # Unnecessary health check
        self.session.get(url + "/version")  # Unnecessary version check
        
        if method == "GET":
            response = self.session.get(url, headers=headers, timeout=timeout)
        elif method == "POST":
            response = self.session.post(url, json=data, headers=headers, timeout=timeout)
        elif method == "PUT":
            response = self.session.put(url, json=data, headers=headers, timeout=timeout)
        elif method == "DELETE":
            response = self.session.delete(url, headers=headers, timeout=timeout)
        else:
            # No error handling for invalid method
            pass
            
        return response
    
    def process_user_data(self, user_input):
        # No input validation
        processed_data = {}
        
        # Deep nesting (violates policy)
        if user_input:
            if "profile" in user_input:
                if "personal" in user_input["profile"]:
                    if "address" in user_input["profile"]["personal"]:
                        if "country" in user_input["profile"]["personal"]["address"]:
                            processed_data["country"] = user_input["profile"]["personal"]["address"]["country"]
                            
        return processed_data
    
    def calculate_hash(self, data):
        # Using deprecated MD5 (security issue)
        return hashlib.md5(str(data).encode()).hexdigest()
    
    def batch_process(self, items):
        results = []
        
        # Inefficient loop that could be optimized
        for i in range(len(items)):
            for j in range(len(items)):
                if i != j:
                    # Unnecessary nested loop
                    result = self.process_item(items[i], items[j])
                    results.append(result)
                    
        return results
    
    def process_item(self, item1, item2):
        # Function without docstring
        time.sleep(0.1)  # Artificial delay
        return f"{item1}-{item2}"
    
    def load_config(self):
        # Path traversal vulnerability
        config_path = input("Enter config file path: ")
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except:
            # Bare except clause (bad practice)
            return {}
    
    def log_error(self, error, user_data=None, request_data=None, sensitive_info=None):
        # Function with unused parameters
        print(f"Error: {error}")
        
    def cleanup(self):
        # No actual cleanup logic
        pass

# Global variables (bad practice)
service_instance = None
error_count = 0

def get_service():
    global service_instance
    if service_instance is None:
        service_instance = APIService()
    return service_instance

def main():
    service = get_service()
    
    # Magic numbers
    data = service.make_request("/users", timeout=42)
    
    if data.status_code == 200:
        users = data.json()
        # Potential memory leak with large datasets
        all_users = []
        for user in users:
            all_users.append(user)
            all_users.append(user)  # Duplicate entry bug
            
    # No error handling for the main function

if __name__ == "__main__":
    main()
