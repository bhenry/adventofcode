import os
import sys
from fractions import Fraction
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

def parse(lines):
    names = set()
    equations = [[], []]

    for line in lines:
        name, instruction = line.split(" is ", 1)
        names.add(name)
        if instruction.startswith("at "):
            x, y = map(int, instruction.split("at ")[1].split(","))
            equations[0].append(({name: 1}, x))
            equations[1].append(({name: 1}, y))
        elif " from " in instruction:
            offset, reference = instruction.split(" from ")
            dx, dy = map(int, offset.split(","))
            names.add(reference)
            equations[0].append(({name: 1, reference: -1}, dx))
            equations[1].append(({name: 1, reference: -1}, dy))
        elif instruction.startswith("between "):
            first, second = instruction.split("between ")[1].split(" and ")
            names.update((first, second))
            coefficients = {name: 2, first: -1, second: -1}
            equations[0].append((coefficients, 0))
            equations[1].append((coefficients, 0))
    return sorted(names), equations

def solve(names, equations):
    mapping = []
    count = len(names)
    index = {name: i for i, name in enumerate(names)}
    for coefficients, constant in equations:
        row = [Fraction(0) for _ in range(count + 1)]
        for name, value in coefficients.items():
            row[index[name]] += value
        row[-1] = Fraction(constant)
        mapping.append(row)

    pivots = []
    row_index = 0

    for col in range(count):
        pivot = next(
            (r for r in range(row_index, len(mapping)) if mapping[r][col]),
            None,
        )
        if pivot is None:
            continue
        mapping[row_index], mapping[pivot] = mapping[pivot], mapping[row_index]
        row = mapping[row_index]
        divisor = row[col]
        mapping[row_index] = [v / divisor for v in row]
        for r, other in enumerate(mapping):
            if r != row_index and other[col]:
                factor = other[col]
                mapping[r] = [a - factor * b for a, b in zip(other, mapping[row_index])]
        pivots.append(col)
        row_index += 1
    free_cols = set(range(count)) - set(pivots)
    values = {}
    for r, col in enumerate(pivots):
        if not any(mapping[r][free] for free in free_cols):
            values[names[col]] = mapping[r][-1]
    return values

names, (x_equations, y_equations) = parse(raw.splitlines())
xs = solve(names, x_equations)
ys = solve(names, y_equations)

locations = {
    name: (xs[name], ys[name])
    for name in names
    if name in xs and name in ys
}

print("SHOVEL:", tuple(map(int, locations["SHOVEL"])))
print("X:", tuple(map(int, locations["X"])))
