"""
Sample code to test the analyzer
"""

def divide_numbers(a, b):
    # This has a bug - no check for division by zero
    return a / b

def greet_user():
    name = input("What's your name? ")
    print("Hello " + name)

class Calculator:
    def __init__(self):
        self.result = 0
    
    def add(self, x, y):
        self.result = x + y
        return self.result
    
    def get_result(self):
        return self.result

# Main code
if __name__ == "__main__":
    calc = Calculator()
    result = calc.add(5, 3)
    print(f"5 + 3 = {result}")
    
    # This will crash if user enters 0
    division_result = divide_numbers(10, 0)
    print(f"Division result: {division_result}")