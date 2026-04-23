print([v for v in range(0,10) if v % 2 == 0]) #~^ list comprehension it print all value in one go
print("*"*80)
value = (v for v in range(0,10) if v % 2 == 0) #~% it gives generator expression and memory usage is low
for v in value:
    print(v) #~^ it prints whole values by calling itretor
print("*"*80)

for v in value:
    print(v) #~! but when i try to print again it will not print anything as iterator on the last point
