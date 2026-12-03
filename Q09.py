target = "Python"
with open("sample.txt", "r") as f:
    for line in f:
        if target in line:
            print(line, end="")