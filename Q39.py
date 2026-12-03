with open("source.txt", "r") as infile:
    content = infile.read()

with open("reversed.txt", "w") as outfile:
    outfile.write(content[::-1])

print("Reversed content written successfully.")
