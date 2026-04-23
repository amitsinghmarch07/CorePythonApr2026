dict = {
    "c" : "Dennis rechie",
    "c++":"Bjarne Strosup"
}

dict["python"] = "Guido"
dict["c"] = None
print(dict)
print(dict.keys())
print(dict.items())
print(dict.values())
del dict["c++"]
print(dict)
print(dict.get("c++"))