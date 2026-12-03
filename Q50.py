import os

filename = "temp_data.txt"

# 1. Create and write data into the file
file = open(filename, "w")
file.write("Line 1: Learning Python file handling.\n")
file.write("Line 2: This file will be deleted soon.")
file.close()
print("1. File created, written, and closed.")

# 2. Open, read contents, and close the file
file = open(filename, "r")
content = file.read()
print("\n2. File Contents:\n" + content)
file.close()
print("\n3. File closed after reading.")

# 3. Delete the file
if os.path.exists(filename):
    os.remove(filename)
    print(f"4. '{filename}' has been deleted.")
