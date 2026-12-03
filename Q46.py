import os

# Specify the directory path ('.' represents the current directory)
directory_path = "."

print(f"Files in '{directory_path}':")
for item in os.listdir(directory_path):
    full_path = os.path.join(directory_path, item)
    if os.path.isfile(full_path):
        print(item)
