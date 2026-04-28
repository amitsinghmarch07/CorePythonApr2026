def fib():
    value, next = 0,1
    while True:
        try:
            tup = yield value
            if tup:
                value, next = tup
            value, next = next, value + 1
        except ValueError:
            print("thts is errror")


iterator = iter(fib())
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print("*"*80)
print(iterator.send((0,1)))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(iterator.throw(ValueError()))
        
