from itertools import count
filename = "languages.txt"
# with open(filename, "wt") as write_file:
#     while True:
#         line = input("> ")
#         if line.strip() == "":
#             break
#         write_file.write(line+"\n")

def aggeregate(amounts):
    sum = 0
    print("aggeregate started")
    index = count(0)
    for amt in amounts:
        print(f"aggeregate index for_started: - {next(index)}")
        sum += float(amt)
        print(f"aggeregate index for_started: - {index}")
    return sum


def filter_cr(cols):
    print("filter_cr started")
    index = count(0)
    for col in cols:
        print(f"filter_cr index for_started: - {index}")
        *rest, amount, cr_dr = col
        if cr_dr == "cr":
            yield amount
        print(f"filter_cr index for_started: - {index} {amount} {cr_dr}")


def read_csv(filename):
    with open(filename) as file:
        print("read_csv started")
        header = next(file)
        index = count(0)
        for line in file:
            print(f"read_csv index for_started: - {index}")
            yield tuple(line.strip().split(","))
            print(f"read_csv index for_ended: - {index}")


print(aggeregate(filter_cr(read_csv(filename))))
