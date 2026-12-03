import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

# sample = """#####
# #####
# #####
# #####
# #####
# """
# lines = sample.strip().split("\n")

part1 = 0
rows = [list(line) for line in lines]
pos = 0, 0
trees = {}
while True:
    #walk the field and find every tree
    x, y = pos
    if y >= len(rows):
        break
    if rows[y][x] == "#":
        trees[x, y] = True
    x += 1
    if x >= len(rows[0]):
        y += 1
        x = 0
    pos = x, y

for (x, y) in trees:
    r = rows[y]
    for i, c in enumerate(r[x+1:]):
        if c == "#":
            dist = i + 1
            tree_pos = (x + dist, y)
            # check row distance below for two more trees at same indexes as current row
            if y + dist >= len(rows):
                continue
            r2 = rows[y+dist]
            if trees.get((x + dist, y + dist)) and trees.get((x, y + dist)):
                part1 += 1

print(part1)
part2 = 0
