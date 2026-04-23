class Temperature:
    scale = "C"
    def __init__(self, value):
        self.value = value

    def print(self):
        print(f"{self.value} °{self.scale}")

    @classmethod #~ alternate construter
    def from_f(cls, f_value):
        return cls((f_value-32)*5/9)

    @staticmethod
    def c_to_f(c_value):
        return (c_value*9/5)+32

delhi = Temperature(32)
delhi.print()
temperature = delhi.from_f(70)
print(temperature) #~ new object will be created
print(temperature.c_to_f(12)) #~ utility function
