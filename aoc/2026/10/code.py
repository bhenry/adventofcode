import os
import sys
import heapq
from itertools import count
from collections import deque
APP_DIR = os.path.abspath(__file__).split("aoc")[0]
sys.path.append(APP_DIR)
from lib.util import nums, rawfile
path_to_day = os.path.dirname(__file__)
raw = rawfile(f'{path_to_day}/input.txt')

grids = raw.split("\n\n")

sample = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""
# grids = sample.strip().split("\n\n")

def t2g(grid):
    g = {"bots": [], "shelters": []}
    for y, row in enumerate(grid.split("\n")):
        for x, c in enumerate(row):
            g[(x, y)] = c
            if c == "@":
                g["bots"].append((x, y))
            if c == "S":
                g["shelters"].append((x, y))
    return g

def neighbors(pos):
    x, y = pos
    return [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]

def calc(grid):
    g = t2g(grid)
    c = 0
    for bot, shelter in zip(g["bots"], g["shelters"]):
        queue = deque([(bot, 0)])
        visited = set()
        while queue:
            pos, dist = queue.popleft()
            if pos == shelter:
                c += dist
                break
            if pos in visited:
                continue
            visited.add(pos)
            for n in neighbors(pos):
                if g.get(n) != "#" and n not in visited:
                    queue.append((n, dist + 1))
    return c

part1 = 1
for grid in grids:
    part1 *= calc(grid)
print(part1)

def calc2(grid):
    g = t2g(grid)
    rows = grid.splitlines()
    walkable = {
        (x, y)
        for y, row in enumerate(rows)
        for x, c in enumerate(row)
        if c != "#"
    }
    unassigned = set(walkable)
    moves = (
        (0, 1),
        (0, -1),
        (-1, 0),
        (1, 0),
    )
    def adjacent(pos):
        x, y = pos
        for dx, dy in moves:
            nxt = (x + dx, y + dy)
            if nxt in walkable:
                yield nxt
    components = []
    while unassigned:
        start = unassigned.pop()
        component = {start}
        stack = [start]
        while stack:
            pos = stack.pop()
            for nxt in adjacent(pos):
                if nxt in unassigned:
                    unassigned.remove(nxt)
                    component.add(nxt)
                    stack.append(nxt)
        components.append(component)
    pairs = []
    for component in components:
        bots = [p for p in g["bots"] if p in component]
        shelters = [p for p in g["shelters"] if p in component]

        if not bots and not shelters:
            continue

        pairs.append((bots[0], shelters[0]))

    pairs.sort(key=lambda pair: pair[0])
    start = tuple(bot for bot, _ in pairs)
    goal = tuple(shelter for _, shelter in pairs)

    distance_to_goal = []
    for shelter in goal:
        distances = {shelter: 0}
        queue = deque([shelter])

        while queue:
            pos = queue.popleft()
            for nxt in adjacent(pos):
                if nxt not in distances:
                    distances[nxt] = distances[pos] + 1
                    queue.append(nxt)

        distance_to_goal.append(distances)

    def heuristic(state):
        return max(
            distances[pos]
            for pos, distances in zip(state, distance_to_goal)
        )

    transitions = {}
    for pos in walkable:
        x, y = pos
        destinations = []
        for dx, dy in moves:
            nxt = (x + dx, y + dy)
            destinations.append(nxt if nxt in walkable else pos)
        transitions[pos] = tuple(destinations)

    serial = count()
    start_h = heuristic(start)
    heap = [(start_h, 0, next(serial), start)]
    best_g = {start: 0}

    while heap:
        _, dist, _, state = heapq.heappop(heap)

        if dist != best_g.get(state):
            continue
        if state == goal:
            return dist

        for direction in range(4):
            nxt_state = tuple(
                transitions[pos][direction] for pos in state
            )
            nxt_dist = dist + 1

            if nxt_dist < best_g.get(nxt_state, float("inf")):
                best_g[nxt_state] = nxt_dist
                priority = nxt_dist + heuristic(nxt_state)
                heapq.heappush(
                    heap,
                    (priority, nxt_dist, next(serial), nxt_state),
                )

part2 = 1
for grid in grids:
    part2 *= calc2(grid)
print(part2)
