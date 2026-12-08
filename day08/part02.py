with open("day08/test.txt") as file:
    data = [info.split()[-1] for info in file.readlines()]

seed = data[0]
start = int(data[1]) + 100000000000000
length = int(data[2])


def total_length(n):
    return len(seed) + n * (n + 1) // 2


def step_of(p):
    high = 1
    while total_length(high) < p:
        high *= 2
    low = 1
    while low < high:
        mid = (low + high) // 2
        if total_length(mid) >= p:
            high = mid
        else:
            low = mid + 1
    return low


def letter_at(p):
    while p > len(seed):
        n = step_of(p)
        j = p - total_length(n - 1)
        p = 2 * n - j
    return seed[p - 1]


password = ""
for p in range(start, start + length):
    password += letter_at(p)

print(password)