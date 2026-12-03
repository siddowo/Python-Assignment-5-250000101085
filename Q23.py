with open("demo_a.txt", "a") as f:
    print("Opened in 'a' mode:", f.mode)
    f.write("Appended using append mode.\n")