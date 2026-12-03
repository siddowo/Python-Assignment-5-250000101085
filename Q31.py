vowels = "aeiouAEIOU"
count = 0

with open("sample.txt", "r") as f:
    text = f.read()
    for ch in text:
        if ch in vowels:
            count += 1

print("Vowels in file:", count)