import os

filename = "sample.txt"
print("File name:", filename)
print("Absolute path:", os.path.abspath(filename))
print("Size (bytes):", os.path.getsize(filename))
print("Last modified timestamp:", os.path.getmtime(filename))