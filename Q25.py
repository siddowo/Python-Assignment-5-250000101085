with open("demo_wplus.txt", "w+") as f:
    print("Opened in 'w+' mode:", f.mode)
    f.write("Hello w+ mode!")
    f.seek(0)
    print("Read back:", f.read())