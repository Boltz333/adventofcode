from fractions import Fraction as Q

coords, rules = {}, []

for line in open("input.txt"):
    name, instruction = line.strip().split(" is ", 1)
    if instruction.startswith("at "):
        coords[name] = tuple(map(Q, instruction[3:].split(",")))
    elif " from " in instruction:
        delta, ref = instruction.split(" from ")
        rules.append((name, "offset", ref, *map(int, delta.split(","))))
    else:
        rules.append(
            (name, "between", *instruction.removeprefix("between ").split(" and "))
        )

while rules:
    old, rules = rules, []
    for name, kind, a, *tail in old:
        if kind == "offset":
            dx, dy = tail
            if a not in coords:
                rules.append((name, kind, a, dx, dy))
                continue
            point = tuple(map(sum, zip(coords[a], (dx, dy))))
        else:
            (b,) = tail
            if a not in coords or b not in coords:
                rules.append((name, kind, a, b))
                continue
            point = tuple(map(lambda pair: sum(pair) / 2, zip(coords[a], coords[b])))

        if coords.setdefault(name, point) != point:
            raise ValueError(f"fuck error: {name}")

    if len(old) == len(rules):
        break

x, y = coords["SHOVEL"]
if (x.denominator, y.denominator) != (1, 1):
    raise ValueError(f"Fuck: {x},{y}")
print(f"{x.numerator},{y.numerator}")
