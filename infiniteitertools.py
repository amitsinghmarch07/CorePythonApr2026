from datetime import datetime
from itertools import accumulate, count, cycle, repeat
l = range(0,10)
print("*"*80)
#~%accumulate

for value in accumulate(range(1,11)):
    print(value)

print("*"*80)
#~*zip with count
for value, index in zip(
    [value for value in range(0,50) if value %2 ==0],
      count(1)):
    print(f"index:-{index} has value :- {value}")

print("*"*80)

#~#zip, cycle , repeat

r = range(1,11)
paddle = cycle(["cr","dr"])
time = repeat(datetime.now())


for value, transaction_type, time in zip(r, paddle,  time):
    print(value, transaction_type, time)