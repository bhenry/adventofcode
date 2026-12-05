import os
import sys
from itertools import product
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

BUTTONS = ["[9]", "[bksp]", "[oct]", "[1->9]", "[4]", "[/3]", "[*7]", "[*9]", "[0->7]"]

# BUTTONS = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]

def calc(num, button):
    match button:
        case "[9]":
            return int(f"{num}9")
        case "[bksp]":
            return num // 10
        case "[oct]":
            return int(oct(num)[2:])
        case "[1->9]":
            return int(str(num).replace("1", "9"))
        case "[4]":
            return int(f"{num}4")
        case "[/3]":
            return num // 3
        case "[*7]":
            return num * 7
        case "[*9]":
            return num * 9
        case "[0->7]":
            return int(str(num).replace("0", "7"))
        case "[/2]":
            return num // 2
        case _:
            raise ValueError(f"Unknown button: {button}")

possible = set()
combos = list(product(BUTTONS, repeat=3))
for combo in combos:
    num = 0
    for button in combo:
        num = calc(num, button)
        possible.add(num)
part1 = sum(possible)
print(part1)



possible = {0}

while True:
    added = False
    for p in possible.copy():
        for button in BUTTONS:
            num = calc(p, button)
            if (len(str(num)) > 4):
                continue
            if num in possible:
                continue
            possible.add(num)
            added = True
    if not added:
        break

part2 = sum(possible)
print(part2)
