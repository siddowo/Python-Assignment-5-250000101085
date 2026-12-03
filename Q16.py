# 'w' overwrites existing content
with open("mode_demo.txt", "w") as f:
    f.write("Initial text\n")

with open("mode_demo.txt", "w") as f:
    f.write("Overwritten text\n")

# 'a' adds to the end without deleting old content
with open("mode_demo.txt", "a") as f:
    f.write("Appended text\n")

with open("mode_demo.txt", "r") as f:
    print(f.read())