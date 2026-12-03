lines = ["Line 1: Hello\n", "Line 2: Learning Python\n", "Line 3: File handling\n"]
with open("multiline.txt", "w") as file:
    file.writelines(lines)
