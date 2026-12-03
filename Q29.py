pos = int(input("Enter the starting position: "))

with open("sample.txt", "r") as file:
    file.seek(pos)
    print(file.read())
