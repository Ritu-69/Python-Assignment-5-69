# Write mode ('w') overwrites existing content
with open("demo.txt", "w") as f:
    f.write("First line written in 'w' mode.\n")

# Append mode ('a') adds content to the end without deleting existing text
with open("demo.txt", "a") as f:
    f.write("Second line added in 'a' mode.\n")

with open("demo.txt", "r") as f:
    print(f.read())
