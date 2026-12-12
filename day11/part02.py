import re

PATTERN = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?")


def parse(line):
    add, sub, op, limit = PATTERN.fullmatch(line).groups()
    if add is not None:
        kind, value = "+", int(add)
    else:
        kind, value = "-", int(sub)
    return kind, value, op, int(limit) if limit else None


def clip(interval, op, limit, keep_true):
    lo, hi = interval
    if op == "<":
        lo, hi = (lo, min(hi, limit - 1)) if keep_true else (max(lo, limit), hi)
    elif op == ">":
        lo, hi = (max(lo, limit + 1), hi) if keep_true else (lo, min(hi, limit))
    return (lo, hi) if lo <= hi else None


def merge(intervals):
    intervals.sort()
    merged = []
    for lo, hi in intervals:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def preimage(instruction, intervals):
    kind, value, op, limit = instruction
    result = []
    for lo, hi in intervals:
        before = (lo - value, hi - value) if kind == "+" else (value - hi, value - lo)
        part = clip(before, op, limit, keep_true=True) if op else before
        if part:
            result.append(part)
        if op:
            part = clip((lo, hi), op, limit, keep_true=False)
            if part:
                result.append(part)
    return merge(result)


with open("day11/test.txt") as file:
    program = [parse(line) for line in file.read().splitlines() if line]

intervals = [(2026, 2026)]
for instruction in reversed(program):
    intervals = preimage(instruction, intervals)

print(len(intervals), "intervalli")
print(sum(hi - lo + 1 for lo, hi in intervals))