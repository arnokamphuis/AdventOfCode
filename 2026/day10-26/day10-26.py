
# read command-line parameters and based on that read the input file
from math import prod
import sys
import heapq
from collections import defaultdict, deque
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day10-{runtype}.txt", "r")

lines = [list(line.strip()) for line in text_file.readlines()]
indices = [-1] + [i  for i,l in enumerate(lines) if len(l)==0] + [len(lines)]
overviews = [lines[f+1:t] for f,t in list(zip(indices,indices[1:]))]
maps = [{(x,y):c for y,line in enumerate(overview) for x, c in enumerate(line) } for overview in overviews]


def find_begin_end(m):
    start = []
    end = []
    for (x,y),place in m.items():
        if place == '@':
            start.append((x,y))
            m[(x,y)] = '.'
        if place == 'S':
            end.append((x,y))
            m[(x,y)] = '.'
    return start, end, m

maps = [ find_begin_end(m) for m in maps ]

def find_shortest_path(m, s, e):
    def dist(a,b):
        return a[0]-b[0]+a[1]-b[1]
    
    pq = []
    visited = set()
    heapq.heappush(pq, (dist(s,e),0,s))

    while pq:
        _, l, pos = heapq.heappop(pq)

        if pos == e:
            return l
        if pos in visited:
            continue
        visited |= {pos}

        for d in [(-1,0),(1,0),(0,1),(0,-1)]:
            new_pos = (pos[0]+d[0], pos[1]+d[1])
            if new_pos in visited: continue
            if m[2][new_pos] == '#': continue
            heapq.heappush(pq, (l+1+dist(new_pos,e), l+1, new_pos))

    return -1

def sync_find_shortest_path(m, s, e):
    dim = len(s)
    dist = {s:0 for s in e}

    q = deque()
    for p in e:
        q.append(p)
    while q:
        p = q.popleft()
        for d in [(-1,0),(1,0),(0,1),(0,-1)]:
            np = (p[0]+d[0],p[1]+d[1])
            if m[2][np] != '#' and np not in dist:
                dist[np] = 1 + dist[p]
                q.append(np)

    pq = []
    heapq.heappush(pq, (max([dist[p] for p in s]),0,tuple(s)))

    distances = defaultdict(lambda: 1e9)
    distances[tuple(s)] = 0

    while pq:
        p, l, pos = heapq.heappop(pq)

        if pos == e:
            return l

        for d in [(-1,0),(1,0),(0,1),(0,-1)]:
            new_pos = [(pos[i][0]+d[0], pos[i][1]+d[1]) for i in range(dim)]

            for i in range(dim):
                if m[2][new_pos[i]] == '#': 
                    new_pos[i] = pos[i]

            if l+1 < distances[tuple(new_pos)]:
                distances[tuple(new_pos)] = l+1

                if new_pos not in pq:
                    new_dist = max([dist[p] for p in new_pos])
                    heapq.heappush(pq, (l+1+new_dist, l+1, new_pos))

    return -1

def find_pairs_and_distances(maps):
    pairs = []
    scores = defaultdict()
    for m in maps:
        connections = defaultdict(int)
        for s in m[0]:
            for e in m[1]:
                d = find_shortest_path(m,s,e)
                if d > -1:
                    connections[(s,e)] = d
        pairs.append(connections.keys())
        scores[tuple(connections.keys())] = sum(connections.values())
    return pairs, prod(scores.values())

def part1():
    _,score = find_pairs_and_distances(maps)
    return score

def part2():
    total = 1
    pairs,_ = find_pairs_and_distances(maps)

    for pidx, m in enumerate(maps):
        pair = pairs[pidx]
        starts = [s for s,_ in pair]
        ends = [e for _,e in pair]
        total *= sync_find_shortest_path(m, starts, ends)

    return total

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
