
# read command-line parameters and based on that read the input file
from collections import defaultdict, deque
from heapq import heappop, heappush
import math
import sys

runtype = sys.argv[1]
runpart = int(sys.argv[2])
runs = int(sys.argv[3]) if len(sys.argv) > 3 else 1

with open(f"day12-{runtype}.txt", "r") as text_file:
    lines = [line.strip() for line in text_file]

starts = [i for i, s in enumerate(lines) if s.startswith("Room")]
blocksize = starts[1]-starts[0]
mapsize = -1

recursives = defaultdict(dict)
mundanes   = defaultdict(set)

for s in starts:
    block = lines[s:s+blocksize]
    name = block[0][6]

    mapsize = len(block[2])

    recursives[name] = {(x,y):c  for y, line in enumerate(block[2:2+mapsize]) for x, c in enumerate(line)}
    mundanes[name]   = {(x,y)  for y, line in enumerate(block[3+mapsize:3+2*mapsize]) for x, c in enumerate(line) if c=='.'}

for m in mundanes.values():
    assert((0,mapsize//2) in m)
    assert((mapsize//2,0) in m)
    assert((mapsize-1,mapsize//2) in m)
    assert((mapsize//2,mapsize-1) in m)

UP = (0,-1)
DOWN = (0,1)
LEFT = (-1,0)
RIGHT = (1,0)

entrances = {0: {
    LEFT:  (0,mapsize//2), 
    UP:    (mapsize//2,0), 
    RIGHT: (mapsize-1,mapsize//2),
    DOWN:  (mapsize//2,mapsize-1)
}}

DIRS = [UP, RIGHT, DOWN, LEFT]

sides = defaultdict(defaultdict)
for name,r in recursives.items():
    side = defaultdict(list)
    side[UP]    = [r[(i,0)] for i in range(mapsize)]
    side[DOWN]  = [r[(i,mapsize-1)] for i in range(mapsize)]
    side[LEFT]  = [r[(0,i)] for i in range(mapsize)]
    side[RIGHT] = [r[(mapsize-1,i)] for i in range(mapsize)]
    sides[name] = side

def find_shortest_path(m, s, e):
    if s == e:
        return 0
    q = deque([(0, s)])
    seen = {s}
    while q:
        l, (px, py) = q.popleft()
        nl = l + 1
        for dx, dy in DIRS:
            np = (px + dx, py + dy)
            if np == e:
                return nl
            if np not in seen and np in m:
                seen.add(np)
                q.append((nl, np))
    return -1

levels = defaultdict(defaultdict)
for name, m in mundanes.items():
    short = defaultdict(defaultdict)
    for d1 in DIRS: 
        for d2 in DIRS:
            if d1 <= d2: continue
            e1 = entrances[0][d1]
            e2 = entrances[0][d2]
            l = find_shortest_path(m,e1,e2)
            if l>-1:
                short[d1][(e1,e2)] = l
                short[d2][(e2,e1)] = l
    levels[0][name] = short


def solve_path(G, s, e):
    ex, ey = e
    pq = [(abs(s[0] - ex) + abs(s[1] - ey), 0, s)]
    dist = {s: 0}
    inf = math.inf

    while pq:
        _, l, p = heappop(pq)
        if p == e:
            return l
        if l > dist[p]:
            continue

        for np, length in G[p].items():
            nl = l + length
            if nl < dist.get(np, inf):
                dist[np] = nl
                heappush(pq, (nl + abs(np[0] - ex) + abs(np[1] - ey), nl, np))
    return -1

def solve(level, room):
    child_width = pow(mapsize, level)
    entrs = defaultdict(set)
    G = defaultdict(dict)
    prev_levels = levels[level - 1]
    rec_room = recursives[room]

    for y in range(mapsize):
        oy = child_width * y
        for x in range(mapsize):
            child_room = rec_room[(x, y)]
            if child_room in prev_levels:
                subsolve = prev_levels[child_room]
            else:
                subsolve = solve(level - 1, child_room)

            if subsolve:
                ox = child_width * x
                for direction, on_border in (
                    (LEFT, x == 0),
                    (RIGHT, x == mapsize - 1),
                    (UP, y == 0),
                    (DOWN, y == mapsize - 1),
                ):
                    edges = subsolve.get(direction)
                    if not edges:
                        continue
                    for (p1, p2), length in edges.items():
                        e1 = (p1[0] + ox, p1[1] + oy)
                        e2 = (p2[0] + ox, p2[1] + oy)
                        G[e1][e2] = length
                        if on_border:
                            entrs[direction].add(e1)

    for e1, neighbors in G.items():
        x1, y1 = e1
        for dx, dy in DIRS:
            p1 = (x1 + dx, y1 + dy)
            if p1 in G and p1 not in neighbors:
                neighbors[p1] = 1
                G[p1][e1] = 1

    short = defaultdict(dict)
    for d1, ent1 in entrs.items():
        for d2, ent2 in entrs.items():
            for e1 in ent1:
                for e2 in ent2:
                    if e1 >= e2:
                        continue
                    path_res = solve_path(G, e1, e2)
                    if path_res > -1:
                        short[d1][(e1, e2)] = path_res
                        short[d2][(e2, e1)] = path_res
    levels[level][room] = short

    return short


def part1():
    recursion = 9
    width = pow(mapsize, recursion + 1)
    result = solve(recursion, 'T')
    best = math.inf
    for r in result.values():
        for p, l in r.items():
            if p[0][0] == 0 and p[1][0] == width - 1 and l < best:
                best = l
    return 0 if best is math.inf else best

def part2():
    return 0

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
