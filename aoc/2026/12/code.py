import os
import sys
from math import isqrt
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

rooms = raw.split("\n\n\n")

sample = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""
rooms = sample.strip().split("\n\n\n")
rs = {}
for room in rooms:
    room_id, r_mode, m_mode = room.split("\n\n")
    rs[room_id.split("\"")[1]] = (r_mode, m_mode)

start = rs["T"]
g = {}
for y, row in enumerate(start[0].split("\n")):
    for x, c in enumerate(row):
        g[(x, y)] = c

def expand(g):
    size = int(isqrt(len(g)))
    new_g = {}
    for (x, y), r in g.items():
        room = rs[r][0]
        for ny, row in enumerate(room.split("\n")):
            for nx, c in enumerate(row):
                new_g[(size*x + nx, size*y + ny)] = c
    return new_g

for i in range(8):
    print(isqrt(len(g)))
    g = expand(g)


part1 = 0
part2 = 0
