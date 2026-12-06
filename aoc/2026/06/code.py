import os
import sys
from math import sqrt
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
# lines = sample.strip().split("\n")

lights = {}
for line in lines:
    light = line.split("-")[0]
    cxs = set(line.split("-")[1].split(","))
    if light not in lights:
        lights[light] = set()
    lights[light] = lights[light] | cxs
    for cx in cxs:
        if cx not in lights:
            lights[cx] = set()
        lights[cx] = lights[cx] | {light}

corners = [light for light, neighbors in lights.items() if len(neighbors) == 2]

corner = corners[0]
a, b = sorted(lights[corner])

coords = {
    corner: (0, 0),
    a: (1, 0),
    b: (0, 1),
}
occupied = {point: light for light, point in coords.items()}

def adjacent(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1

while len(coords) < len(lights):
    placed_any = False

    pending = sorted(
        (light for light in lights if light not in coords),
        key=lambda light: sum(n in coords for n in lights[light]),
        reverse=True,
    )

    for light in pending:
        placed_neighbors = [n for n in lights[light] if n in coords]
        if not placed_neighbors:
            continue

        possible = set()
        for neighbor in placed_neighbors:
            x, y = coords[neighbor]
            possible.update({
                (x + 1, y), (x - 1, y),
                (x, y + 1), (x, y - 1),
            })

        valid = []
        for point in possible:
            x, y = point

            if not (0 <= x < 41 and 0 <= y < 41):
                continue
            if point in occupied:
                continue

            if all(
                adjacent(point, other_point)
                == (other in lights[light])
                for other, other_point in coords.items()
            ):
                valid.append(point)

        if len(valid) == 1:
            point = valid[0]
            coords[light] = point
            occupied[point] = light
            placed_any = True
            break

"""
The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
what are the coordinates of the light with ID 2026
"""

coords = {
    "a": coords["1"],
    "b": coords["2"],
    "c": coords["3"],
    "t": coords["2026"],
}

known = {
    "a": (47, 30),
    "b": (29, 59),
    "c": (56, 35),
}

def orientations(x, y):
    return [
        (x, y), (x, -y), (-x, y), (-x, -y),
        (y, x), (y, -x), (-y, x), (-y, -x),
    ]

for i in range(8):
    def transform(point):
        return orientations(*point)[i]

    ax, ay = transform(coords["a"])
    tx = known["a"][0] - ax
    ty = known["a"][1] - ay

    if all(
        (transform(coords[name])[0] + tx,
         transform(coords[name])[1] + ty) == known[name]
        for name in ("b", "c")
    ):
        x, y = transform(coords["t"])
        part2 = (x + tx, y + ty)
        break


# print(sqrt(len(lights))) # 41x41
while len(lights) > 1:
    lightstoremove = []
    for light, cxs in lights.items():
        if len(cxs) < 4:
            lightstoremove.append(light)
    for light in lightstoremove:
        for cx in lights[light]:
            lights[cx].remove(light)
        del lights[light]

print("part1", list(lights.keys())[0])
print("part2", part2)
