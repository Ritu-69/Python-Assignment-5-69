with open("sample.txt", "r") as file:
    words = file.read().split()

if words:
    longest_word = max(words, key=len)
    print("Longest word:", longest_word)
else:
    print("The file is empty.")
