user_text = input("Enter text to store in the file: ")
with open("user_input.txt", "w") as file:
    file.write(user_text)
