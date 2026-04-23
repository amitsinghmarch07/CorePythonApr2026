import sys
lonngg = 124126134613631698363498167318673967316031673106031631067301673109670396306703967309630296703963096739636073067390
print(sys.getsizeof(lonngg*lonngg*lonngg*lonngg*lonngg))

list = ["alan kay","brendon eich","dennis rechie"]
print(list[0])

greats = {"amit","amit1","amit2"} 
print(greats)

newguy = ("ram","ramo","rama")
print(newguy[0])

dict = {"alan kay":"great", "eich":"greater"}
print(dict)

a = 1000242105123501250125125012501510
b = 1000242105123501250125125012501510
print(a, type(a), sys.getsizeof(a), id(a))
print(b, type(b), sys.getsizeof(b), id(b))
