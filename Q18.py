name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
marks = input("Enter marks: ")

with open("students.txt", "a") as file:
    file.write(f"Name: {name}, Roll No: {roll_no}, Marks: {marks}\n")
print("Student details saved.")
