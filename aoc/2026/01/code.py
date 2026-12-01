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

counts = {}
for line in lines:
    counts[line] = counts.get(line, 0) + 1

sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
part1 = [int(a[0]) for a in sorted_counts[0:3]]
print(part1[0]*part1[1]*part1[2])

sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=False)
part2 = [int(a[0]) for a in sorted_counts[0:3]]
print(part2[0]*part2[1]*part2[2])
