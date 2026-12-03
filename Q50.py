import os

filename = "lifecycle.txt"

# Create and write
f = open(filename, "w")
f.write("Temporary data for file lifecycle demo.")
f.close()

# Read and close
f = open(filename, "r")
print("Content:", f.read())
f.close()

# Delete
os.remove(filename)
print("File deleted.")