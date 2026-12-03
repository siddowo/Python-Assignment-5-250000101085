students = ["Aarav", "Meera", "Rohan", "Ananya", "Karan"]
with open("students.txt", "w") as f:
    for name in students:
        f.write(name + "\n")