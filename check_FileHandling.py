with open("Sample.txt" , "r") as f:
    data = f.read()
    print(data)

with open("Sample.txt" , "w") as f:
    data = f.write(" lets do it now")
    print(data)