students = ["Aarav", "Diya", "Kabir", "Meera", "Rohan"]
with open("students.txt", "w") as file:
    for name in students:
        file.write(name + "\n")
