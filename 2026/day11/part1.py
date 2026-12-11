import re

with open("input.txt", "r") as f:
    data = f.read().splitlines()

instruction = re.compile(
    r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?"
)


def part1():
    acc = 2026
    for i in enumerate(data, start=1):
        matching = instruction.fullmatch(i[1])
        addition, minuend, comparison, threshold = matching.groups()
        if comparison is not None:
            if comparison == "<" and acc > int(threshold):
                continue
            if comparison == ">" and acc < int(threshold):
                continue

        if addition is not None:
            acc += int(addition)
        else:
            acc = int(minuend) - acc


def part2():
    acc = 2026
