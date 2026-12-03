import os

path = "sample.txt"
if os.path.exists(path):
    print("Exists: True")
    print("Size in bytes:", os.path.getsize(path))
else:
    print("Exists: False")