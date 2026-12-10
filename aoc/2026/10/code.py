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
part2 = 0
