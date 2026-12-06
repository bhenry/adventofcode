import os
import sys
from math import sqrt
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

sample = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
# lines = sample.strip().split("\n")

part1 = 0
lights = {}
for line in lines:
    light = line.split("-")[0]
    cxs = set(line.split("-")[1].split(","))
    if light not in lights:
        lights[light] = set()
    lights[light] = lights[light] | cxs
    for cx in cxs:
        if cx not in lights:
            lights[cx] = set()
        lights[cx] = lights[cx] | {light}

# # print(sqrt(len(lights))) 41x41
# while len(lights) > 1:
#     lightstoremove = []
#     for light, cxs in lights.items():
#         if len(cxs) < 4:
#             lightstoremove.append(light)
#     for light in lightstoremove:
#         for cx in lights[light]:
#             lights[cx].remove(light)
#         del lights[light]
# print(lights)
part2 = 0
"""
The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
what are the coordinates of the light with ID 2026
"""
