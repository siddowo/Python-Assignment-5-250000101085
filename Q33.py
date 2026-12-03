digits = 0
special = 0

with open("sample.txt", "r") as f:
    for ch in f.read():
        if ch.isdigit():
            digits += 1
        elif not ch.isalnum() and not ch.isspace():
            special += 1

print("Digits:", digits, "Special characters:", special)