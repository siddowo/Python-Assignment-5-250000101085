word = input("Enter word to search: ")
with open("sample.txt", "r") as f:
    content = f.read()

if word in content:
    print(f"'{word}' exists in the file.")
else:
    print(f"'{word}' does not exist in the file.")