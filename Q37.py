char = input("Enter the starting character: ")

with open("sample.txt", "r") as file:
    for line in file:
        if line.startswith(char):
            print(line.strip())
