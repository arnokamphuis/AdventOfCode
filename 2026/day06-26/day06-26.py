
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict
import heapq
from math import sqrt
from copy import deepcopy

runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day06-{runtype}.txt", "r")

connections = {int(k): list(map(int,v.split(','))) for k,v in [line.strip().split('-') for line in text_file.readlines()]}

full_connected = defaultdict(list)

for k,v in connections.items():
    for t in v:
        full_connected[k].append(t)
        full_connected[t].append(k)


def filter_four_connected(full_connected):
    four_connected = {k:v for k,v in full_connected.items() if len(v) == 4}

    for k,v in four_connected.items():
        ids = v.copy()
        for t in ids:
            if t not in four_connected.keys():
                four_connected[k].remove(t)
    return four_connected.copy()

def part1():

    grid = deepcopy(full_connected)
    
    ids = None
    grid = filter_four_connected(grid)
    while len(grid)>0:
        ids = list(grid.keys())
        grid = filter_four_connected(grid)

    return ids[0]


def shortest_path(grid, start, end):

    q = []
    back = defaultdict(int)

    def backtrace():
        path = []
        n = end
        while n:
            path.insert(0, n)
            if n == start:
                return path
            n = back[n]
        return None

    heapq.heappush(q, (0, start, None))
    while q:
        p, id, prev = heapq.heappop(q)

        if id in back:
            continue
        back[id] = prev

        if id == end:
            return backtrace()

        for n in grid[id]:
            if n not in back:
                heapq.heappush(q, (p+1, n, id))
        
    return None


def part2():
    corners = {k:v for k,v in full_connected.items() if len(v)==2}
    corner_ids = list(corners.keys())

    size = int(sqrt(len(full_connected)))

    connected = defaultdict(set)
    for cid1 in corners.keys():
        for cid2 in corners.keys():
            if cid1 != cid2:
                if len(shortest_path(full_connected, cid1, cid2))==size:
                    connected[cid1].add(cid2)
                    connected[cid2].add(cid1)

    opposite_corner = corner_ids[0]
    for i in range(1,4):
        if len((connected[corner_ids[0]] - connected[corner_ids[i]]))==0:
            opposite_corner = corner_ids[i]
    opposite_corners = set([corner_ids[0], opposite_corner])
    other_corners = list(set(corner_ids) - opposite_corners)
    opposite_corners = list(opposite_corners)

    actual_pos = defaultdict(tuple)
    actual_pos[opposite_corners[0]] = (0,0)
    actual_pos[other_corners[0]] = (0,size-1)
    actual_pos[other_corners[1]] = (size-1,0)
    actual_pos[opposite_corners[1]] = (size-1,size-1)

    corner_ids[0] = opposite_corners[0]
    corner_ids[1] = other_corners[0]
    corner_ids[2] = opposite_corners[1]
    corner_ids[3] = other_corners[1]

    def fill_positions_on_path(f_id, t_id, path):
        f_pos = actual_pos[f_id]
        t_pos = actual_pos[t_id]
        (dx, dy) = (int((t_pos[0] - f_pos[0])/(size-1)), int((t_pos[1] - f_pos[1])/(size-1)))
        cp = f_pos
        for p in path:
            actual_pos[p] = cp
            cp = (cp[0]+dx, cp[1]+dy)

    top_left_to_top_right = shortest_path(full_connected, corner_ids[0], corner_ids[1])
    bot_left_to_bot_right = shortest_path(full_connected, corner_ids[2], corner_ids[3])

    fill_positions_on_path(corner_ids[0], corner_ids[1], top_left_to_top_right)
    fill_positions_on_path(corner_ids[2], corner_ids[3], bot_left_to_bot_right)


    for i in range(0,len(top_left_to_top_right)):
        top = top_left_to_top_right[i]
        bottom = bot_left_to_bot_right[len(bot_left_to_bot_right)-i-1]
        top_to_bottom = shortest_path(full_connected,top,bottom)
        fill_positions_on_path(top, bottom, top_to_bottom)


    def transform(positions, rot, hflip, vflip):
        sign = 1
        if rot == -1:
            sign = -1
            rot = 1
        newpos = defaultdict(tuple)
        for k, pos in positions.items():
            nap = (hflip * ((1-rot)*pos[0]+sign*rot*pos[1]), vflip * (rot*pos[0]+sign*(1-rot)*pos[1]))
            newpos[k] = nap                 
        return newpos

    desired_pos = defaultdict(tuple)
    if runtype == 'real':
        desired_pos[1] = (47,30)
        desired_pos[2] = (29,59)
        desired_pos[3] = (56,35)
    else:
        desired_pos[1] = (11,20)
        desired_pos[2] = (10,22)
        desired_pos[3] = (12,20)


    transforms = defaultdict(list)
    for rot in [-1,0,1]:
        sign = 1
        if rot == -1:
            sign = -1
            rot = 1
        for hflip in [1,-1]:
            for vflip in [1,-1]:
                delta_x = set()
                delta_y = set()
                for i in [1,2,3]:
                    nap = (hflip * ((1-rot)*actual_pos[i][0]+sign*rot*actual_pos[i][1]), vflip * (rot*actual_pos[i][0]+sign*(1-rot)*actual_pos[i][1]))
                    delta_x.add( desired_pos[i][0] - nap[0])
                    delta_y.add( desired_pos[i][1] - nap[1])
                transforms[(rot, sign, hflip, vflip)] = [delta_x, delta_y]

    find_id = 2026 if runtype == "real" else 7
    for k, v in transforms.items():
        if len(v[0])==1 and len(v[1])==1:
            rot, sign, hflip, vflip = k
            nap = (list(v[0])[0] + hflip * ((1-rot)*actual_pos[find_id][0]+sign*rot*actual_pos[find_id][1]), list(v[1])[0] + vflip * (rot*actual_pos[find_id][0]+sign*(1-rot)*actual_pos[find_id][1]))
            return str(nap).replace(' ','')[1:-1]
    return 0

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
