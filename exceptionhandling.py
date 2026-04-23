def divide(a,b):
    c = a/b
    return c

def input_values():
    x = input("First \n")
    y = input("Second \n")
    z = divide(x,y)


def main():
    try:
        input_values()
    except:
        print("calm down")
    finally:
        print("Done")

main()