import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""
lines = sample.strip().split("\n")

def calc(lines, s):
    acc = s
    for line in lines:
        code = line.split("=", 1)[1]
        if "if" in code: code = code + " else acc"
        acc = eval(code)
    return acc

print(calc(lines, 2026))

part2 = 0
id = calc(lines, part2)
last_offby = abs(id - 2026)
offbyincreased = 0
idis2026 = {part2} if id == 2026 else set()
while offbyincreased < 10:
    part2 += 1
    id = calc(lines, part2)
    if id == 2026: idis2026.add(part2)
    offby = abs(id - 2026)
    id2 = calc(lines, -part2)
    if id2 == 2026: idis2026.add(-part2)
    offby2 = abs(id2 - 2026)
    if offby > last_offby and offby2 > last_offby:
        offbyincreased += 1
    else:
        offbyincreased = 0
    last_offby = max(offby, offby2)
    print(len(idis2026), offby, offby2, part2)
