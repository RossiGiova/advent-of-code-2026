from collections import defaultdict

ids = []
count = defaultdict(int)
with open("day01/test.txt") as f:
    ids = f.read().split()

for x in ids:
    count[x] += 1

count = defaultdict(int, sorted(count.items(), key=lambda item: item[1], reverse=True))
key = list(count.keys())[0:3]
result = int(key[0]) * int(key[1]) * int(key[2])

print(result)