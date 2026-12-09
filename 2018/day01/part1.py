with open("./input.txt", "r") as file:
    Data = [int(line.strip()) for line in file]


def part1(Data):

    print(sum(Data))


part1(Data)


def part2(Data):
    seen = {0}
    freq = 0
    while True:
        for change in Data:
            freq += change
            if freq in seen:
                return freq
            seen.add(freq)


print(part2(Data))
