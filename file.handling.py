# file_handling.py
# Demonstrating file handling in Python

# ----- Writing to a file -----
with open("sample.txt", "w") as f:
    f.write("This is a sample text file created using Python.\n")
    f.write("File handling is easy in Python!\n")

print("File 'sample.txt' created and written successfully.")

# ----- Reading the file -----
with open("sample.txt", "r") as f:
    content = f.read()
    print("\nReading file content:")
    print(content)

# ----- Appending to a file -----
with open("sample.txt", "a") as f:
    f.write("Appending a new line to the file.\n")

print("New line appended successfully.")
