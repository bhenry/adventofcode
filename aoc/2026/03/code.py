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

rows = [list(line) for line in lines]
trees = {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "#"}

part1 = 0
part2 = 0
for (px, py) in trees:
    for (qx, qy) in trees:
        dx, dy = qx - px, qy - py
        if dx <= 0 or dy < 0:
            continue
        r = (px - dy, py + dx)
        s = (qx - dy, qy + dx)
        if r in trees and s in trees:
            part2 += 1
            if dy == 0:
                part1 += 1

print("part1:", part1)
print("part2:", part2)
