from itertools import islice
def fib():
    value, next = 0,1
    while True:
        yield value
        value, next = next, value + next

for value in islice(fib(), 0, 10 , 2):
    print(f"isclice vlaues : - {value}")