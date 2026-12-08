def get_between(line: str):
    data = line.split(" ")
    return data[3], data[5]

def get_at(line: str):
    data = line.split(" ")
    return data[0], int(data[-1].split(",")[0]), int(data[-1].split(",")[1])

def get_from(line: str):
    data = line.split(" ")
    return data[-1], int(data[2].split(",")[0]), int(data[2].split(",")[1])

def get_pos(line: str):
    name = line.split(" ")[0]
    if " is at " in line:
        _, x, y = get_at(line)
        locationPos[name] = (x, y)
    elif " from " in line:
        from_loc, dx, dy = get_from(line)
        fx, fy = find_location(from_loc)
        locationPos[name] = (fx + dx, fy + dy)
    elif " between " in line:
        loc1, loc2 = get_between(line)
        x1, y1 = find_location(loc1)
        x2, y2 = find_location(loc2)
        locationPos[name] = ((x1 + x2) // 2, (y1 + y2) // 2)

def find_location(name: str):
    if name in locationPos:
        return locationPos[name]
    for line in locations:
        if line.startswith(name + " is "):
            get_pos(line)
            return locationPos[name]
    raise ValueError(f"Luogo non trovato: {name}")

locationPos = {}

with open("day07/test.txt") as file:
    locations = file.read().splitlines()

x, y = find_location("X")
print(f"{x},{y}")