import os

os.rename("temp_file.txt", "renamed_file.txt")
with open("renamed_file.txt", "r") as f:
    print(f.read())