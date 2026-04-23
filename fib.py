def fib(num):
    first = 0
    second = 1
    i = 0
    while i < num:
        print(first)
        first, second = second, first+second
        i+=1

fib(10)