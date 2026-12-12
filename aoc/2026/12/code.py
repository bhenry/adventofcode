import os
import sys
from collections import deque
from functools import cache
from heapq import heappush, heappop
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
# rooms = sample.strip().split("\n\n\n")

rs = {}
for room in rooms:
    room_id, r_mode, m_mode = room.split("\n\n")
    room_type = room_id.split('"')[1]
    rs[room_type] = (r_mode.splitlines(), m_mode.splitlines())

SIDES = ("LEFT", "RIGHT", "UP", "DOWN")

RECUR = {room_type: r_mode for room_type, (r_mode, _) in rs.items()}
MUNDANE = {room_type: m_mode for room_type, (_, m_mode) in rs.items()}
ROOM_SIZE = len(next(iter(RECUR.values())))

door_at = {}
for room_type, grid in MUNDANE.items():
    doors = {}
    for y in range(ROOM_SIZE):
        if grid[y][0] == ".": doors["LEFT"] = (y, 0)
        if grid[y][ROOM_SIZE - 1] == ".": doors["RIGHT"] = (y, ROOM_SIZE - 1)
    for x in range(ROOM_SIZE):
        if grid[0][x] == ".": doors["UP"] = (0, x)
        if grid[ROOM_SIZE - 1][x] == ".": doors["DOWN"] = (ROOM_SIZE - 1, x)
    door_at[room_type] = doors

base_dist = {}
for room_type, grid in MUNDANE.items():
    for start_side in SIDES:
        start = door_at[room_type][start_side]
        distance = {start: 0}
        queue = deque([start])

        while queue:
            y, x = queue.popleft()
            for ny, nx in (
                (y - 1, x),
                (y + 1, x),
                (y, x - 1),
                (y, x + 1),
            ):
                if (
                    0 <= ny < ROOM_SIZE
                    and 0 <= nx < ROOM_SIZE
                    and grid[ny][nx] == "."
                    and (ny, nx) not in distance
                ):
                    distance[(ny, nx)] = distance[(y, x)] + 1
                    queue.append((ny, nx))

        for end_side in SIDES:
            end = door_at[room_type][end_side]
            base_dist[(room_type, start_side, end_side)] = distance.get(end)

neighbor = {
    "LEFT":  ("RIGHT",  0, -1),
    "RIGHT": ("LEFT",   0,  1),
    "UP":    ("DOWN",  -1,  0),
    "DOWN":  ("UP",     1,  0),
}

@cache
def solve(room_type, depth, start_side, end_side):
    if depth == 0:
        return base_dist[(room_type, start_side, end_side)]

    layout = RECUR[room_type]
    size = len(layout)
    queue = []

    for i in range(size):
        if start_side == "LEFT":
            y, x = i, 0
        elif start_side == "RIGHT":
            y, x = i, size - 1
        elif start_side == "UP":
            y, x = 0, i
        else:  # DOWN
            y, x = size - 1, i

        heappush(queue, (0, y, x, start_side))

    end_states = set()
    for i in range(size):
        if end_side == "LEFT":
            y, x = i, 0
        elif end_side == "RIGHT":
            y, x = i, size - 1
        elif end_side == "UP":
            y, x = 0, i
        else:  # DOWN
            y, x = size - 1, i
        end_states.add((y, x, end_side))

    seen = set()
    while queue:
        distance, y, x, side = heappop(queue)
        state = (y, x, side)

        if state in seen: continue
        seen.add(state)

        if state in end_states: return distance

        child_type = layout[y][x]

        for exit_side in SIDES:
            if exit_side == side: continue
            cost = solve(child_type, depth - 1, side, exit_side)
            if cost is not None:
                heappush(
                    queue,
                    (distance + cost, y, x, exit_side),
                )

        other_side, dy, dx = neighbor[side]
        ny, nx = y + dy, x + dx

        if 0 <= ny < size and 0 <= nx < size:
            heappush(
                queue,
                (distance + 1, ny, nx, other_side),
            )
    return None

EXPANSIONS = 8
depth = EXPANSIONS + 1
print(solve("T", depth, "LEFT", "RIGHT"))
