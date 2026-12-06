from itertools import product
import re

with open("day05/test.txt") as file:
    data = file.read().split()

reached = set()
for i in range(1,4):
    for presses in product(data, repeat=i):
        value = 0
        for press in presses:
            if m := re.fullmatch(r"\[(\d+)\]", press):
                value = int(str(value) + m.group(1))
            elif m := re.fullmatch(r"\[\*(\d+)\]", press):
                value *= int(m.group(1))
            elif m := re.fullmatch(r"\[/(\d+)\]", press):
                value //= int(m.group(1))
            elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", press):
                value = int(str(value).replace(*m.groups()))
            elif press == "[oct]":
                value = int(oct(value)[2:])
            elif press == "[bksp]":
                value //= 10
        reached.add(value)

print(sum(reached))