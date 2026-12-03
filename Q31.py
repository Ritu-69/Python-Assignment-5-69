vowels = "aeiouAEIOU"
count = 0

with open("sample.txt", "r") as file:
    text = file.read()
    for char in text:
        if char in vowels:
            count += 1

print("Total number of vowels:", count)
