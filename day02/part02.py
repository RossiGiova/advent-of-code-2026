from collections import defaultdict

path = ["r", "o", "y", "g", "b", "v"]

numberLetters = defaultdict(int)

with open("day02/test.txt") as f:
    data = f.read().strip()

for letter in data:
    numberLetters[letter] += 1

result = 0
last = 6
for i in range(6, 0, -1):
    letter = path[i % 6]
    if numberLetters[letter] == 0:
        continue
    result += (numberLetters[letter] * 6) - (last - i)
    last = i

print(result)