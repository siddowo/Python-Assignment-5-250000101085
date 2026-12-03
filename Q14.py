user_text = input("Enter text to save: ")
with open("user_note.txt", "w") as f:
    f.write(user_text + "\n")