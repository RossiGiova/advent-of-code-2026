def find_instruction(line):
    best = 0
    for i in range(1, len(line)):
        if line.count(line[0:i]) > best:
            best = i
    return best

def segment_instuction(line):
    for i in range(1, len(line) + 1):
        segmentCodes = [line[j:j+i] for j in range(0, len(line), i)]
        unknownCode = ["?"] * i
        invalidCode = False
        for segmentCode in segmentCodes:
            for k in range(len(segmentCode)):
                if unknownCode[k] == "?" and segmentCode[k] != "?":
                    unknownCode[k] = segmentCode[k]
                elif unknownCode[k] != segmentCode[k] and segmentCode[k] != "?": 
                    invalidCode = True
                    break
            if invalidCode:
                break
        if not invalidCode:
            return i
        
with open("day04/test.txt") as f:
    data = f.read().split()

result = 0
for line in data:
    missingValue = line.count("?")
    if missingValue >= len(line) - 1:
        result += 1
    else:
        result += segment_instuction(line)

print(result)