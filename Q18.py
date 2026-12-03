name = "Siddhi"
roll = 24
marks = 91

with open("student_details.txt", "w") as f:
    f.write(f"Name: {name}\nRoll No: {roll}\nMarks: {marks}\n")