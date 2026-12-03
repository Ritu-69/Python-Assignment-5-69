with open("sample.txt", "r") as file:
    text = file.read()

digits = 0
special_chars = 0

for ch in text:
    if ch.isdigit():
        digits += 1
    elif not ch.isalpha() and not ch.isspace():
        special_chars += 1

print("Digits:", digits)
print("Special characters:", special_chars)
