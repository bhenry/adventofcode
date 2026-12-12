import os
import sys
from math import isqrt
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """Seed: abcde
Password start: 60
Password length: 8
"""
# lines = sample.strip().split("\n")

seed = lines.pop(0).split(": ")[1].strip()
start = int(lines.pop(0).split(": ")[1].strip())
size = int(lines.pop(0).split(": ")[1].strip())

c = 0
i = 0
t = 1
h = seed
while c < size + start:
    addon = "".join(reversed(h[i:t+i]))
    h += addon
    c += len(addon)
    i += 1
    t += 1

pw = h[start-1:start-1+size]
print("part1: ", pw)

startplus = 100000000000000
start += startplus

def first_version_containing(index):
    x = index - len(seed)
    if x < 0: return 0
    n = (isqrt(1 + 8 * x) - 1) // 2 + 1
    while len(seed) + n * (n + 1) // 2 <= index:
        n += 1
    while n > 0 and len(seed) + (n - 1) * n // 2 > index:
        n -= 1
    return n

def char_at(index):
    n = first_version_containing(index)
    while n > 0:
        i = n - 1
        previous_length = len(seed) + i * (i + 1) // 2
        index = 2 * i - (index - previous_length)
        n = first_version_containing(index)
    return seed[index]

password = "".join(
    char_at(index)
    for index in range(start - 1, start - 1 + size)
)

print("part2: ", password)
