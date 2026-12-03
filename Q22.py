with open("demo_w.txt", "w") as f:
    print("Opened in 'w' mode:", f.mode)
    f.write("Written using write mode.")