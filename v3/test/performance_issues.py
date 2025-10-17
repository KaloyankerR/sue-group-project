"""
Performance issues test file for code analysis
Contains various performance anti-patterns and bottlenecks
"""

import time
import requests
from typing import List, Dict

# Performance Issue 1: N+1 Query Problem
class UserService:
    def __init__(self):
        self.users = [
            {"id": 1, "name": "Alice", "posts": [{"id": 1, "title": "Post 1"}, {"id": 2, "title": "Post 2"}]},
            {"id": 2, "name": "Bob", "posts": [{"id": 3, "title": "Post 3"}]},
            {"id": 3, "name": "Charlie", "posts": [{"id": 4, "title": "Post 4"}, {"id": 5, "title": "Post 5"}]}
        ]
    
    def get_users_with_posts(self):
        """N+1 query problem - inefficient"""
        result = []
        for user in self.users:  # First query
            user_data = {"id": user["id"], "name": user["name"], "posts": []}
            for post in user["posts"]:  # N additional queries
                user_data["posts"].append(post)
            result.append(user_data)
        return result

# Performance Issue 2: Inefficient string concatenation
def build_large_string(items):
    """Inefficient string building"""
    result = ""
    for item in items:
        result += str(item) + "\n"  # Creates new string each time
    return result

# Performance Issue 3: Unnecessary nested loops
def find_duplicates(list1, list2):
    """O(n²) complexity when O(n) is possible"""
    duplicates = []
    for item1 in list1:  # O(n)
        for item2 in list2:  # O(n) - total O(n²)
            if item1 == item2:
                duplicates.append(item1)
    return duplicates

# Performance Issue 4: Blocking I/O in loop
def fetch_multiple_urls(urls):
    """Blocking I/O operations"""
    results = []
    for url in urls:
        response = requests.get(url)  # Blocking I/O
        results.append(response.text)
    return results

# Performance Issue 5: Memory inefficient data structures
def process_large_dataset():
    """Memory inefficient processing"""
    # Loading entire dataset into memory
    large_list = list(range(1000000))  # 1M items in memory
    
    # Creating multiple copies
    doubled = [x * 2 for x in large_list]
    squared = [x ** 2 for x in large_list]
    
    return doubled, squared

# Performance Issue 6: Redundant computations
def calculate_fibonacci(n):
    """Inefficient recursive fibonacci"""
    if n <= 1:
        return n
    return calculate_fibonacci(n-1) + calculate_fibonacci(n-2)  # Redundant calculations

# Performance Issue 7: Inefficient list operations
def remove_duplicates_inefficient(items):
    """Inefficient deduplication"""
    result = []
    for item in items:
        if item not in result:  # O(n) search for each item
            result.append(item)
    return result

# Performance Issue 8: Unnecessary object creation
class DataProcessor:
    def __init__(self):
        self.cache = {}
    
    def process_data(self, data_list):
        """Creating unnecessary objects"""
        processed = []
        for data in data_list:
            # Creating new dict for each item instead of reusing
            result = {
                "original": data,
                "processed": self.expensive_operation(data),
                "timestamp": time.time(),
                "id": id(data)  # New object creation
            }
            processed.append(result)
        return processed
    
    def expensive_operation(self, data):
        """Simulate expensive operation"""
        time.sleep(0.001)  # Simulate processing time
        return data * 2

# Performance Issue 9: Inefficient database queries
def get_user_statistics():
    """Multiple separate queries instead of joins"""
    users = get_all_users()  # Query 1
    stats = []
    
    for user in users:
        posts = get_user_posts(user["id"])  # Query N
        comments = get_user_comments(user["id"])  # Query N
        likes = get_user_likes(user["id"])  # Query N
        
        stats.append({
            "user_id": user["id"],
            "post_count": len(posts),
            "comment_count": len(comments),
            "like_count": len(likes)
        })
    
    return stats

# Mock database functions
def get_all_users():
    return [{"id": i, "name": f"User {i}"} for i in range(100)]

def get_user_posts(user_id):
    return [{"id": i, "user_id": user_id} for i in range(5)]

def get_user_comments(user_id):
    return [{"id": i, "user_id": user_id} for i in range(3)]

def get_user_likes(user_id):
    return [{"id": i, "user_id": user_id} for i in range(10)]

if __name__ == "__main__":
    # Demonstrate performance issues
    service = UserService()
    users = service.get_users_with_posts()
    
    # Inefficient operations
    large_string = build_large_string(range(1000))
    duplicates = find_duplicates([1, 2, 3], [2, 3, 4])
    
    # This would be very slow for large n
    # fib_result = calculate_fibonacci(35)
    
    processor = DataProcessor()
    processed_data = processor.process_data(range(100))
    
    print("Performance test completed")
