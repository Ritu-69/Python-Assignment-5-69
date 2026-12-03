# Creates a new file if it doesn't exist, or writes at the end
with open("sample.txt", "a") as file:
    file.write("\nAppending a new line.")
