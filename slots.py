
#~^slots only allows to take attributes with same name definded in slots
class Fixed:
    # __slots__ = ["id", "name"]
    __slots__ = {"int(id)", "name"}
    def __init__(self, id: int, name: str):
        self.id: int = id
        self.name = name

f = Fixed(1, "amit")
 #~^ print(vars(f)) __dict__ dunder is not there as we are using slots
# f = Fixed("2", "amit")
print(f.id)



