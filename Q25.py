# Truncates existing file, writes new data, then resets pointer to read
with open("sample.txt", "w+") as file:
    file.write("Written in w+ mode.")
    file.seek(0)  # Move pointer back to the start to read
    print(file.read())
