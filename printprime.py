def is_prime(num):
    for div in range(2,num//2+1):
        if num % div == 0:
            return False
    
    return True

sum = 0
num = 2
max = 10

while num < max:
    if not is_prime(num):
        num += 1
        continue

    sum += num
    num += 1

print(sum)
