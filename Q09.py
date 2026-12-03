search_word = input("Enter the word to search: ")
with open("sample.txt", "r") as file:
    for line in file:
        if search_word in line:
            print(line, end="")
