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

    # print(row)

print("part1: ", part1, "microseconds")

unknown = sum(
    1 for cell in w.values()
    if cell["c"] == "."
)
print("Undeduced damaged traces:", unknown)


from collections import deque

shape_names = ["|", "-", "F", "7", "L", "J"]

positions = [pos for pos in w if w[pos]["c"] != "#"]
index = {pos: i for i, pos in enumerate(positions)}
neighbors = [[] for _ in positions]

for i, (x, y) in enumerate(positions):
    for direction, (dx, dy) in steps.items():
        other = (x + dx, y + dy)
        if other in index:
            neighbors[i].append((direction, index[other]))

def connects(shape, direction):
    return direction in shapes[shape]

def allowed_at_edge(shape, pos):
    """A pipe cannot connect off the board or into an obstruction."""
    x, y = pos

    for direction, (dx, dy) in steps.items():
        other = (x + dx, y + dy)

        if other not in w or w[other]["c"] == "#":
            if connects(shape, direction):
                return False

    return True

domains = []

for pos in positions:
    c = w[pos]["c"]

    if c == ".":
        options = shape_names
    elif c in shapes:
        options = [c]
    else:
        options = []

    domain = {
        shape for shape in options
        if allowed_at_edge(shape, pos)
    }
    domains.append(domain)

def candidates(domain):
    return domain

def pair_matches(shape, direction, other_shape):
    return connects(shape, direction) == connects(other_shape, opposite[direction])

def propagate(domains, queue=None):
    if queue is None:
        queue = deque(
            (i, direction, j)
            for i, adjacent in enumerate(neighbors)
            for direction, j in adjacent
        )

    while queue:
        i, direction, j = queue.popleft()
        old_domain = domains[i]

        new_domain = {
            shape for shape in old_domain
            if any(
                pair_matches(shape, direction, other_shape)
                for other_shape in domains[j]
            )
        }

        if not new_domain:
            return False

        if new_domain != old_domain:
            domains[i] = new_domain

            for other_direction, k in neighbors[i]:
                queue.append((k, opposite[other_direction], i))

    return True

def could_still_be_connected(domains):
    start = next(
        (i for i, domain in enumerate(domains) if domain),
        None
    )

    if start is None:
        return False

    seen = {start}
    stack = [start]

    while stack:
        i = stack.pop()

        for direction, j in neighbors[i]:
            if j in seen:
                continue

            possible_connection = any(
                connects(shape, direction)
                and any(
                    connects(other_shape, opposite[direction])
                    for other_shape in domains[j]
                )
                for shape in domains[i]
            )

            if possible_connection:
                seen.add(j)
                stack.append(j)

    return len(seen) == len(domains)

def is_one_circuit(domains):
    start = 0
    seen = {start}
    stack = [start]

    while stack:
        i = stack.pop()
        shape = next(iter(domains[i]))

        for direction in shapes[shape]:
            neighbor_index = None

            for neighbor_direction, j in neighbors[i]:
                if neighbor_direction == direction:
                    neighbor_index = j
                    break

            if neighbor_index is None:
                return False

            other_shape = next(iter(domains[neighbor_index]))

            if opposite[direction] not in shapes[other_shape]:
                return False

            if neighbor_index not in seen:
                seen.add(neighbor_index)
                stack.append(neighbor_index)

    return len(seen) == len(domains)

def solve(domains):
    if not propagate(domains):
        return None

    if not could_still_be_connected(domains):
        return None

    unresolved = [
        i for i, domain in enumerate(domains)
        if len(domain) > 1
    ]

    if not unresolved:
        return domains if is_one_circuit(domains) else None

    i = min(unresolved, key=lambda cell: len(domains[cell]))

    for shape in domains[i]:
        trial = [domain.copy() for domain in domains]
        trial[i] = {shape}
        result = solve(trial)

        if result is not None:
            return result

    return None

solution = solve(domains)

for i, pos in enumerate(positions):
    w[pos]["c"] = next(iter(solution[i]))

part2 = 0

for y in range(height):
    row = ""

    for x in range(width):
        c = w[(x, y)]["c"]
        row += c

        if c in base_time:
            part2 += base_time[c] * (1 + y + 1000 * x)

    # print(row)

print("part2: ", part2, "microseconds")
