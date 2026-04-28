from itertools import islice
def read_file(filename, lines):
    with open(filename) as file:
        for value in islice(file, 1, lines):
            print(value)

read_file("languages.txt",10)