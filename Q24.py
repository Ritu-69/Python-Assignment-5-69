# Opens existing file for both reading and writing without truncating
with open("sample.txt", "r+") as file:
    print("Before:", file.read())
    file.write("\nAdded using r+ mode.")
