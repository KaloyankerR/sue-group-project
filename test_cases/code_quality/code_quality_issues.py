import os
import sys
import json
from typing import Any, Dict, List, Optional

def process_user_data_and_send_email_and_update_database_and_log_activity(user_id, email_content, user_data, log_level):
    if not user_id or user_id <= 0:
        print("Invalid user ID")
        return False
    
    processed_data = {}
    for key, value in user_data.items():
        if isinstance(value, str):
            processed_data[key] = value.strip().lower()
        elif isinstance(value, int):
            processed_data[key] = value * 2
        else:
            processed_data[key] = str(value)
    
    email_sent = False
    try:
        print(f"Sending email to user {user_id}: {email_content}")
        email_sent = True
    except Exception as e:
        print(f"Email failed: {e}")
    
    db_updated = False
    try:
        print(f"Updating database for user {user_id}")
        db_updated = True
    except Exception as e:
        print(f"Database update failed: {e}")
    
    if log_level == "DEBUG":
        print(f"DEBUG: User {user_id} processed successfully")
    elif log_level == "INFO":
        print(f"INFO: User {user_id} processed")
    else:
        print(f"User {user_id} processed")
    
    return email_sent and db_updated

def calculate_shipping_cost(weight, distance):
    """Contains magic numbers that should be constants"""
    if weight <= 1:  
        base_cost = 5.99
    elif weight <= 5:  
        base_cost = 12.99
    else:
        base_cost = 25.99 
    
    distance_cost = distance * 0.05
    total = base_cost + distance_cost
    
    tax_rate = 0.0875
    total_with_tax = total * (1 + tax_rate)
    
    return total_with_tax

def process_order(order_data):
    if order_data:
        if "items" in order_data:
            if order_data["items"]:
                for item in order_data["items"]:
                    if "price" in item:
                        if item["price"] > 0:
                            if "quantity" in item:
                                if item["quantity"] > 0:
                                    if "category" in item:
                                        if item["category"] == "electronics":
                                            if "warranty" in item:
                                                return process_electronics_with_warranty(item)
                                            else:
                                                return process_electronics_without_warranty(item)
                                        elif item["category"] == "clothing":
                                            return process_clothing(item)
                                        else:
                                            return process_other_item(item)
                                    else:
                                        return "Missing category"
                                else:
                                    return "Invalid quantity"
                            else:
                                return "Missing quantity"
                        else:
                            return "Invalid price"
                    else:
                        return "Missing price"
            else:
                return "Empty items"
        else:
            return "Missing items"
    else:
        return "No order data"

def validate_email_format(email):
    if "@" not in email:
        return False
    if "." not in email:
        return False
    if len(email) < 5:
        return False
    return True

def validate_phone_format(phone):
    if "-" not in phone:
        return False
    if len(phone) < 10:
        return False
    if not phone.replace("-", "").isdigit():
        return False
    return True

def validate_address_format(address):
    if " " not in address:
        return False
    if len(address) < 5:
        return False
    if not any(char.isdigit() for char in address):
        return False
    return True

def risky_file_operation(filename):
    try:
        with open(filename, 'r') as f:
            data = f.read()
        processed_data = json.loads(data)
        return processed_data
    except:
        return None 

class userManager:
    def __init__(self):
        self.UserList = []
        self.max_users = 100
    
    def addUser(self, user):
        if len(self.UserList) < self.max_users:
            self.UserList.append(user)
            return True
        return False
    
    def getUserCount(self):
        return len(self.UserList)

import datetime 
import urllib.request

def unused_variables_function():
    unused_var = "This is never used"
    another_unused = 42
    temp = "temp"
    
    used_var = "This is used"
    print(used_var)
    
    def inner_function(unused_param):
        return "Hello"

def calculate_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total

global_counter = 0
global_data = {}

def increment_counter():
    global global_counter
    global_counter += 1
    return global_counter

def modify_global_data(key, value):
    global global_data
    global_data[key] = value

def determine_user_access_level(user, resource, action):
    if user["role"] == "admin":
        if user["department"] == "IT" or user["department"] == "Security":
            if resource["type"] == "sensitive" and user["clearance_level"] >= 3:
                if action in ["read", "write", "delete"]:
                    return "full_access"
                elif action == "read":
                    return "read_only"
            elif resource["type"] == "public":
                return "full_access"
        elif user["department"] == "HR" and resource["type"] == "employee_data":
            if user["clearance_level"] >= 2:
                return "read_write"
            else:
                return "read_only"
    elif user["role"] == "user":
        if resource["owner"] == user["id"]:
            return "full_access"
        elif resource["type"] == "public":
            return "read_only"
        else:
            return "no_access"
    elif user["role"] == "guest":
        if resource["type"] == "public" and action == "read":
            return "read_only"
        else:
            return "no_access"
    else:
        return "no_access"

def process_electronics_with_warranty(item):
    return f"Processing electronics with warranty: {item['name']}"

def process_electronics_without_warranty(item):
    return f"Processing electronics without warranty: {item['name']}"

def process_clothing(item):
    return f"Processing clothing: {item['name']}"

def process_other_item(item):
    return f"Processing other item: {item['name']}"

if __name__ == "__main__":
    user_data = {"name": "John Doe", "email": "john@example.com"}
    email_content = "Welcome!"
    log_level = "INFO"
    
    result = process_user_data_and_send_email_and_update_database_and_log_activity(
        123, email_content, user_data, log_level
    )
    
    shipping_cost = calculate_shipping_cost(3.5, 100)
    print(f"Shipping cost: ${shipping_cost:.2f}")
    
    email_valid = validate_email_format("test@example.com")
    phone_valid = validate_phone_format("555-123-4567")
    
    print("Code quality test completed")
