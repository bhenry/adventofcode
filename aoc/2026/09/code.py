import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

# lines = sample.strip().split("\n")

shapes = {
    "|": {"up", "down"},
    "-": {"left", "right"},
    "F": {"down", "right"},
    "7": {"down", "left"},
    "L": {"up", "right"},
    "J": {"up", "left"},
}

opposite = {
    "up": "down",
    "down": "up",
    "left": "right",
    "right": "left",
}

steps = {
    "up": (0, -1),
    "down": (0, 1),
    "left": (-1, 0),
    "right": (1, 0),
}

base_time = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

height = len(lines)
width = len(lines[0])

w = {}
for y, line in enumerate(lines):
    for x, c in enumerate(line):
        w[(x, y)] = {"c": c}

possible = {}
for pos, cell in w.items():
    if cell["c"] == ".":
        possible[pos] = set(shapes)
    elif cell["c"] in shapes:
        possible[pos] = {cell["c"]}

def neighbor(pos, direction):
    x, y = pos
    dx, dy = steps[direction]
    other = (x + dx, y + dy)

    if other not in w:
        return None
    if w[other]["c"] == "#":
        return None

    return other

def agree(shape, direction, other_shape):
    connects_here = direction in shapes[shape]
    connects_there = opposite[direction] in shapes[other_shape]
    return connects_here == connects_there

changed = True
while changed:
    changed = False
    updated = {}

    for pos, candidates in possible.items():
        keep = set()

        for shape in candidates:
            works = True

            for direction in steps:
                other = neighbor(pos, direction)

                if other is None:
                    if direction in shapes[shape]:
                        works = False
                        break
                    continue

                other_candidates = possible[other]

                if not any(
                    agree(shape, direction, other_shape)
                    for other_shape in other_candidates
                ):
                    works = False
                    break

            if works:
                keep.add(shape)

        updated[pos] = keep
        if keep != candidates:
            changed = True

    possible = updated

for pos, candidates in possible.items():
    if len(candidates) == 1:
        w[pos]["c"] = next(iter(candidates))

part1 = 0

for y in range(height):
    row = ""

    for x in range(width):
        c = w[(x, y)]["c"]
        row += c

        if c in base_time:
            position_factor = 1 + y + 1000 * x
            part1 += base_time[c] * position_factor

    print(row)

print("Print time:", part1, "microseconds")

unknown = sum(
    1 for cell in w.values()
    if cell["c"] == "."
)
print("Undeduced damaged traces:", unknown)
