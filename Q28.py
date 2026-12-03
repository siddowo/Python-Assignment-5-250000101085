with open("sample.txt", "r") as f:
    f.seek(6)
    print("From byte/char 6:", f.read())