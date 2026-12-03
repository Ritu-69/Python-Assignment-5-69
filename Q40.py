with open("file1.txt", "r") as f1, open("file2.txt", "r") as f2:
    data1 = f1.read()
    data2 = f2.read()

with open("merged.txt", "w") as out:
    out.write(data1 + "\n" + data2)

print("Files merged successfully.")
