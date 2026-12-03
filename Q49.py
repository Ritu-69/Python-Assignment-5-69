import os

old_name = "old_file.txt"
new_name = "new_file.txt"

# Create the initial file for demonstration
with open(old_name, "w") as f:
    f.write("This text was inside the renamed file.")

# Rename the file
if os.path.exists(old_name):
    os.rename(old_name, new_name)
    print(f"Renamed '{old_name}' to '{new_name}'.\n")

    # Read and display its contents
    with open(new_name, "r") as f:
        print("File Contents:")
        print(f.read())
else:
    print(f"'{old_name}' not found.")
