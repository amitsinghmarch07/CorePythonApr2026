def is_prime(num):
    if num < 2: return False

    for divisor in range(2,num//2+1):
        if num % divisor == 0: return False

    return True

def print_prime():
    current = 2
    while True:
        while not is_prime(current):
            current += 1
        yield current
        current += 1

iterator = iter(print_prime())
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))


