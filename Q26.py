# Appends to the end, then resets pointer to read the entire file
with open("sample.txt", "a+") as file:
    file.write("\nAdded in a+ mode.")
    file.seek(0)  # Move pointer back to the start to read
    print(file.read())
