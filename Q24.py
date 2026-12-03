# Requires the file to already exist
with open("sample.txt", "r+") as f:
    print("Opened in 'r+' mode:", f.mode)
    print(f.read())
    f.write("\nAdded in r+ mode.")