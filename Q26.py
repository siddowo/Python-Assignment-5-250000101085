with open("demo_aplus.txt", "a+") as f:
    print("Opened in 'a+' mode:", f.mode)
    f.write("New entry\n")
    f.seek(0)
    print("File content:\n" + f.read())