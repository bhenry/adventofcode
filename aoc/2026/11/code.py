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
# lines = sample.strip().split("\n")

def calc(lines, s):
    acc = s
    for line in lines:
        code = line.split("=", 1)[1]
        if "if" in code: code = code + " else acc"
        acc = eval(code)
    return acc

print("part1: ", calc(lines, 2026))

def merge(intervals):
    intervals.sort()
    out = []
    for lo, hi in intervals:
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def clip(intervals, lo, hi):
    result = []
    for a, b in intervals:
        x, y = max(a, lo), min(b, hi)
        if x <= y:
            result.append((x, y))
    return result


def reverse_expr(intervals, expr):
    expr = expr.strip()

    if expr.startswith("acc + "):
        k = int(expr[len("acc + "):])
        return [(a - k, b - k) for a, b in intervals]

    if expr.endswith(" - acc"):
        k = int(expr[:-len(" - acc")].strip())
        return [(k - b, k - a) for a, b in intervals]

wanted = [(2026, 2026)]

for line in reversed(lines):
    rhs = line.split("=", 1)[1].strip()

    if " if " not in rhs:
        wanted = merge(reverse_expr(wanted, rhs))
        continue

    expr, condition = rhs.split(" if ", 1)
    _, op, threshold = condition.split()
    c = int(threshold)

    true_inputs = reverse_expr(wanted, expr)

    if op == "<":
        true_inputs = clip(true_inputs, -float("inf"), c - 1)
        false_inputs = clip(wanted, c, float("inf"))
    else:
        true_inputs = clip(true_inputs, c + 1, float("inf"))
        false_inputs = clip(wanted, -float("inf"), c)

    wanted = merge(true_inputs + false_inputs)

print("part2: ", sum(b - a + 1 for a, b in wanted))
