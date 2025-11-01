# collections.py
# Demonstrating Python collections: list, tuple, string, dictionary, and set

# ----- List -----
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
print("List of fruits:", fruits)
print("Second fruit:", fruits[1])

# ----- Tuple -----
coordinates = (10, 20)
print("\nTuple of coordinates:", coordinates)

# ----- String -----
message = "Hello, Python!"
print("\nString:", message)
print("First 5 characters:", message[:5])

# ----- Dictionary -----
student = {
    "name": "Nandini",
    "age": 20,
    "course": "Computer Science"
}
print("\nDictionary:", student)
print("Student name:", student["name"])

# ----- Set -----
unique_numbers = {1, 2, 2, 3, 4}
print("\nSet (unique values):", unique_numbers)
