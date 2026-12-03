with open("sample.txt", "r") as src:
    reversed_text = src.read()[::-1]

with open("reversed_chars.txt", "w") as dst:
    dst.write(reversed_text)