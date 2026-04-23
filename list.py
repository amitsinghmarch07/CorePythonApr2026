list = [5,22,16, 17 ,18,9, 33]
print(list[0])
print("*"*20)
print(list[-1])
print("*"*20)
print(list[1:4])
print("*"*20)
print(list[2:6:2])
print("*"*20)
print(list[::2])
print("*"*20)
print(list[:])
print("*"*20)

value = [value for value in range(1, 100, 3) if value > 20]
print(value)
value = [value
          if value % 2 == 0 else 0 
          for value in range(1, 100, 3)
            if value > 20]
print(value)
