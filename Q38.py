with open("sample.txt", "r") as src:
    upper_text = src.read().upper()

with open("upper_output.txt", "w") as dst:
    dst.write(upper_text)