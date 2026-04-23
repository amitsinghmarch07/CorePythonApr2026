import dis
l = [5,7,1]
print(dis.dis(l))
def add(a, b):
    c = a+b
    return c

def main():
    x = 3
    y = 4
    z = add(x,y)
    print(z)

class Person:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def print(self):
        print(f"Name is {self.id} name is {self.name}")


main()

p = Person(1, "amit")
p.print()