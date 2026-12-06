import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n\n")

ks = []
ls = []

def columns(g):
    return [[g[y][x] for y in range(len(g))] for x in range(len(g[0]))]

sample = """#####
.####
.####
.####
.#.#.
.#...
.....

#####
##.##
.#.##
...##
...#.
...#.
.....

.....
#....
#....
#...#
#.#.#
#.###
#####

.....
.....
#.#..
###..
###.#
###.#
#####

.....
.....
.....
#....
#.#..
#.#.#
#####
"""
# lines = sample.strip().split("\n\n")

for line in lines:
    g = [list(l) for l in line.split("\n")]
    # print(line)
    # print(g)
    # print()
    # print(columns(g))
    # print("\n".join(["".join(c) for c in columns(g)]))
    # break
    if g[0][0] == ".":
        ks.append(g)
    else:
        ls.append(g)


part1 = 0

for k in ks:
    for l in ls:
        kcs = columns(k)
        lcs = columns(l)
        for i in range(len(l[0])):
            if [p for p in zip(lcs[i], kcs[i]) if p[0] == p[1] == "#"]:
                break
        else:
            part1 += 1

print(part1)

part2 = 0
