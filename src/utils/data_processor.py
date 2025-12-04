"""
Data Processor - Handles data processing operations
"""

import time
import sqlite3
import threading

class DataProcessor:
    """Processes data with various performance issues"""
    
    def __init__(self):
        self.db_conn = sqlite3.connect("data.db")
        self.cache = {}
    
    def process_users_with_n_plus_one(self, user_ids):
        """Performance Issue: N+1 Query Problem"""
        results = []
        # N+1 query problem - querying database in loop
        for user_id in user_ids:
            cursor = self.db_conn.cursor()
            query = f"SELECT * FROM users WHERE id = {user_id}"
            cursor.execute(query)
            user = cursor.fetchone()
            
            # Another query for each user's profile
            profile_query = f"SELECT * FROM profiles WHERE user_id = {user_id}"
            cursor.execute(profile_query)
            profile = cursor.fetchone()
            
            # And another for orders
            orders_query = f"SELECT * FROM orders WHERE user_id = {user_id}"
            cursor.execute(orders_query)
            orders = cursor.fetchall()
            
            results.append({
                "user": user,
                "profile": profile,
                "orders": orders
            })
        return results
    
    def find_duplicates_inefficient(self, data_list):
        """Performance Issue: O(n²) complexity"""
        duplicates = []
        # Inefficient nested loop - O(n²) complexity
        for i in range(len(data_list)):
            for j in range(i + 1, len(data_list)):
                if data_list[i] == data_list[j]:
                    duplicates.append(data_list[i])
        return duplicates
    
    def process_large_dataset(self, dataset):
        """Performance Issue: Loading entire dataset into memory"""
        # Loading everything into memory at once
        processed = []
        for item in dataset:
            # Creating new list for each item - memory inefficient
            temp_list = []
            for i in range(1000):
                temp_list.append(item * i)
            processed.append(temp_list)
        return processed
    
    def synchronous_blocking_operation(self, urls):
        """Performance Issue: Synchronous blocking operations"""
        results = []
        # Blocking synchronous operations instead of async
        for url in urls:
            # Simulating blocking network call
            time.sleep(0.5)  # Blocking sleep
            results.append(f"Processed {url}")
        return results
    
    def unclosed_resources(self, filenames):
        """Performance Issue: Resource leaks - unclosed files"""
        results = []
        for filename in filenames:
            # File not properly closed - resource leak
            f = open(filename, 'r')
            data = f.read()
            results.append(data)
            # Missing f.close() - resource leak
        return results
    
    def inefficient_string_concatenation(self, items):
        """Performance Issue: String concatenation in loop"""
        result = ""
        # Inefficient string concatenation - creates new string each time
        for item in items:
            result += str(item) + ", "
        return result
    
    def redundant_computations(self, numbers):
        """Performance Issue: Redundant computations"""
        results = []
        for num in numbers:
            # Computing same thing multiple times
            expensive_result_1 = sum(range(num)) * 2
            expensive_result_2 = sum(range(num)) * 2  # Redundant!
            expensive_result_3 = sum(range(num)) * 2  # Redundant!
            results.append(expensive_result_1 + expensive_result_2 + expensive_result_3)
        return results
    
    def process_with_thread_lock(self, data):
        """Performance Issue: Unnecessary thread locking"""
        lock = threading.Lock()
        results = []
        # Locking entire operation unnecessarily
        with lock:
            for item in data:
                # Processing that doesn't need locking
                results.append(item * 2)
        return results

