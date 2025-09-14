with open ("file.txt", "w") as file:
    content = file.write("Hello, World!")
    print(content)


with open("file.txt", "r") as file:
    content = file.read()
    print(content)
