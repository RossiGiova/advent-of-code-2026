import re

with open("day05/test.txt") as file:
    data = file.read().split()

visited = set()
newer = [0]
for new in newer:
    for presses in data:
        value = new
        if m := re.fullmatch(r"\[(\d+)\]", presses):
            value = int(str(value) + m.group(1))
        elif m := re.fullmatch(r"\[\*(\d+)\]", presses):
            value *= int(m.group(1))
        elif m := re.fullmatch(r"\[/(\d+)\]", presses):
            value //= int(m.group(1))
        elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", presses):
            value = int(str(value).replace(*m.groups()))
        elif presses == "[oct]":
            value = int(oct(value)[2:])
        elif presses == "[bksp]":
            value //= 10
        if value > 9999:
            value = 9999
        if  value not in visited:
            newer.append(value)
            visited.add(value)

print(sum(visited))