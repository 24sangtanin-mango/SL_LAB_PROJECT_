# functions.py
# Demonstrating system-defined and user-defined functions

# ----- System-defined (built-in) functions -----
numbers = [5, 10, 15, 20]
print("Sum of numbers (built-in function):", sum(numbers))
print("Maximum number:", max(numbers))
print("Length of list:", len(numbers))

# ----- User-defined functions -----
def greet(name):
    """Function to greet a person"""
    return f"Hello, {name}! Welcome to Python programming."

def square(num):
    """Function to return the square of a number"""
    return num ** 2

# ----- Calling functions -----
print("\nUser-defined function outputs:")
print(greet("Nandini"))
print("Square of 6 is:", square(6))
