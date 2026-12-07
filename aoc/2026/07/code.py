import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """
"""
# lines = sample.strip().split("\n")

part1 = 0

mapping = {}
for line in lines:
    name, instructions = line.split(" is ")
    mapping[name] = instructions

known = {}
def calc(name):
    if name in known:
        return known[name]
    instructions = mapping[name]
    if instructions.startswith("at"):
        # SKDCM is at 9973,14234
        known[name] = tuple(map(int, instructions.split("at ")[1].split(",")))
        return known[name]
    if " from " in instructions:
        # DTFP is +1,+5 from RDRV
        offset, cx = instructions.split(" from ")
        x, y = map(int, offset.split(","))
        cxloc = calc(cx)
        known[name] = (cxloc[0] + x, cxloc[1] + y)
        return known[name]
    if instructions.startswith("between"):
        # PMHCGQ is between CQKWR and SCGDC
        _, rest = instructions.split("between ")
        first, second = rest.split(" and ")
        first_loc = calc(first)
        second_loc = calc(second)
        known[name] = ((first_loc[0] + second_loc[0]) // 2, (first_loc[1] + second_loc[1]) // 2)
        return known[name]

print(calc("SHOVEL"))


part2 = 0
