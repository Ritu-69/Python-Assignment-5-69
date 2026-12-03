with open("natural_numbers.txt", "w") as file:
    for i in range(1, 101):
        file.write(f"{i}\n")
print("First 100 natural numbers saved.")
