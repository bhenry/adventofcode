import os
import sys
from collections import deque
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

grids = raw.split("\n\n")

sample = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""
grids = sample.strip().split("\n\n")

def t2g(grid):
    g = {"bots": [], "shelters": []}
    for y, row in enumerate(grid.split("\n")):
        for x, c in enumerate(row):
            g[(x, y)] = c
            if c == "@":
                g["bots"].append((x, y))
            if c == "S":
                g["shelters"].append((x, y))
    return g

def neighbors(pos):
    x, y = pos
    return [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

def calc(grid):
    g = t2g(grid)
    count = 0
    for bot, shelter in zip(g["bots"], g["shelters"]):
        queue = deque([(bot, 0)])
        visited = set()
        while queue:
            pos, dist = queue.popleft()
            if pos == shelter:
                count += dist
                break
            if pos in visited:
                continue
            visited.add(pos)
            for n in neighbors(pos):
                if g.get(n) != "#" and n not in visited:
                    queue.append((n, dist + 1))
    return count

part1 = 1
for grid in grids:
    part1 *= calc(grid)
print(part1)

def calc2(grid):
    g = t2g(grid)

    width = len(grid.splitlines()[0])
    height = len(grid.splitlines())

    bots = tuple(sorted(g["bots"]))
    goal = tuple(sorted(g["shelters"]))

    moves = (
        (0, 1),
        (0, -1),
        (-1, 0),
        (1, 0),
    )
    transitions = {}
    for y in range(1,height-1):
        for x in range(1, width-1):
            pos = (x, y)
            if g.get(pos) == "#":
                continue

            next_positions = []
            for dx, dy in moves:
                nxt = (x + dx, y + dy)
                if g.get(nxt) == "#":
                    nxt = pos
                next_positions.append(nxt)

            transitions[pos] = tuple(next_positions)

    queue = deque([(bots, 0)])
    seen = {bots}

    while queue:
        positions, dist = queue.popleft()

        for direction in range(4):
            new_positions = tuple(sorted(
                transitions[pos][direction] for pos in positions
            ))

            if new_positions == goal:
                return dist + 1

            if new_positions not in seen:
                seen.add(new_positions)
                queue.append((new_positions, dist + 1))

part2 = 1
for grid in grids:
    part2 *= calc2(grid)
print(part2)
