
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day03-{runtype}.txt", "r")

lines = [list(line.strip()) for line in text_file.readlines()]
R,C = len(lines), len(lines[0])


map = set()

for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char == "#":
            map.add((x,y))

def part1():
    squares = 0
    for (tx, ty) in map:
        for x in range(tx+1,C):
            delta = x - tx
            if (x, ty) in map and (tx, ty+delta) in map and (x, ty+delta) in map:
                squares += 1
    return squares

def part2():
    squares = 0
    for (tx, ty) in map:
        for x in range(tx+1,C):
            dx = x - tx
            for y in range(ty,R):
                dy = y - ty
                if (x,y) in map:
                    if (tx+dx-dy, ty+dy+dx) in map and (tx-dy,ty+dx) in map:
                        squares += 1
    return squares

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
