with open("sample.txt", "r") as file:
    file.seek(10)  # Moves the pointer to the 10th byte
    print("Current position:", file.tell())
    print("Remaining content:", file.read())
