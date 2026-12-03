import os

file_path = "sample.txt"

# Create a dummy file first so the demonstration runs smoothly
with open(file_path, "w") as f:
    f.write("Hello, Python!")

# Demonstrate os.path.exists() and os.path.getsize()
if os.path.exists(file_path):
    size = os.path.getsize(file_path)
    print(f"The file '{file_path}' exists.")
    print(f"File size: {size} bytes")
else:
    print(f"The file '{file_path}' does not exist.")
