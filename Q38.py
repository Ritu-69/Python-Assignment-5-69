with open("source.txt", "r") as infile:
    content = infile.read()

with open("destination.txt", "w") as outfile:
    outfile.write(content.upper())

print("File converted to uppercase successfully.")
