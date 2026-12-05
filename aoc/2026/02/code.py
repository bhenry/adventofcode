import itertools
import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

# sample = """rybryb"""
# lines = sample.strip().split("\n")

part1 = 0
ahead = [s for s in "oygbvr"]
prog = lines[0]

for step in prog:
    steps = ahead.index(step) + 1
    part1 += steps
    ahead = ahead[steps:] + ahead[:steps]

print(part1)

part2 = 0
ahead = [s for s in "oygbvr"]
order = [s for s in "oygbvr"]
prog = {}
for instruction in lines[0]:
    prog[instruction] = prog.get(instruction, 0) + 1

while order:
    step = order.pop()

    if prog.get(step) is None:
        continue
    part2 += ahead.index(step) + 1
    for x in range(prog[step] - 1):
        part2 += 6
    steps = ahead.index(step) + 1
    ahead = ahead[steps:] + ahead[:steps]
print(part2)
