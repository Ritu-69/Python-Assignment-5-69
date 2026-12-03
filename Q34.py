target_word = input("Enter the word to count: ").lower()

with open("sample.txt", "r") as file:
    words = file.read().lower().split()

count = words.count(target_word)
print(f"'{target_word}' appears {count} times.")
