target = "python"
with open("sample.txt", "r") as f:
    words = f.read().lower().split()

print("Occurrences:", words.count(target.lower()))