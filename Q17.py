with open("sample.txt", "r") as src:
    data = src.read()

with open("copy_sample.txt", "w") as dst:
    dst.write(data)