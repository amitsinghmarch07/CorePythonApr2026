filename = "languages.txt"
with open(filename, "wt") as write_file:
    while True:
        line = input("> ")
        if line.strip() == "":
            break
        write_file.write(line+"\n")

with open(filename, "rt") as read_file:
    for line in read_file:
        print(line,end="")
        