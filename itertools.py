class NewMath:
    def __init__(self, a, b) -> None:
        self.a = a
        self.b = b

    def op(self, operation):
        return operation(self.a, self.b)
    
math = NewMath(5, 7)
print(f"multiply  {math.op(lambda x, y: x* y)}")
print(f"sum {math.op(lambda x,y: x+y)}")

#~^Map

print(list(map(lambda x: x*x, [12,14,15])))

#filter
print(list(filter(lambda x: x%2==0, [12,13,15,23,12,35,76,4])))

