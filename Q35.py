search_word = input("Enter the word to search: ")

with open("sample.txt", "r") as file:
    content = file.read().split()

if search_word in content:
    print("The word exists in the file.")
else:
    print("The word does not exist in the file.")
