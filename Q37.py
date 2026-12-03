start_char = "P"
with open("sample.txt", "r") as f:
    for line in f:
        if line.startswith(start_char):
            print(line, end="")