with open("sample.txt", "r") as file:
    print("Initial position:", file.tell())
    file.read(5)
    print("Position after reading 5 characters:", file.tell())
