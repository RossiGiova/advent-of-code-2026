with open("day08/test.txt") as file:
    data = [info.split()[-1] for info in file.readlines()]

seed = data[0]
startLetter = int(data[1])
lenght = int(data[2])

i = 1
while len(seed) <= startLetter + lenght-1:
    sub_seed = seed[i-1:i+i-1]
    seed += sub_seed[::-1]
    i += 1

print(seed[startLetter-1:startLetter+lenght-1])