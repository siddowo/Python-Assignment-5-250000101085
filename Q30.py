f = open("sample.txt", "r")
print("Is closed before close()?:", f.closed)
f.close()
print("Is closed after close()?:", f.closed)