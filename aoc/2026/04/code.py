import os
import sys
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

lines = raw.split("\n")

# sample = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???
# """
# lines = sample.strip().split("\n")

def min_instructions(barcode):
    n = len(barcode)

    for period in range(1, n + 1):
        pattern = [None] * period
        valid = True

        for i, color in enumerate(barcode):
            if color == "?":
                continue

            slot = i % period
            if pattern[slot] is None:
                pattern[slot] = color
            elif pattern[slot] != color:
                valid = False
                break

        if valid:
            return period

    return n


def total_instructions(barcodes):
    return sum(min_instructions(barcode) for barcode in barcodes)

part1 = total_instructions(lines)
print(part1)

part2 = min_instructions("".join(lines))
print(part2)
