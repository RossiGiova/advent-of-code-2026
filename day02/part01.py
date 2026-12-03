from collections import defaultdict

path = ["r", "o", "y", "g", "b", "v"]

def find_steps(start: int, stop: int) -> int:
    steps = (stop - start) % len(path)
    if steps == 0:
        return len(path)
    return steps
    
startToStop = defaultdict(int)

with open("day02/test.txt") as f:
    data = f.read()

startLetter = "r"
result = 0
for stopLetter in data:
    if startToStop[startLetter + stopLetter] == 0:
        startToStop[startLetter + stopLetter] = find_steps(path.index(startLetter), path.index(stopLetter))
    result += startToStop[startLetter + stopLetter]
    startLetter = stopLetter
print(result)