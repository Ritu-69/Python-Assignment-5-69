with open("sample.txt", "r") as file:
    text = file.read()

upper_count = sum(1 for ch in text if ch.isupper())
lower_count = sum(1 for ch in text if ch.islower())

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)
