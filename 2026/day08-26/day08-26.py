
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict
from math import ceil, sqrt
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day08-{runtype}.txt", "r")

lines = [line.split() for line in text_file.readlines()]

seed = lines[0][-1]
pwstart = int(lines[1][-1])
pwlen   = int(lines[2][-1])


def find_step(l):
    if l < len(seed):
        return 0    
    l = l - (len(seed)-1)
    return ceil((-1+sqrt(1+8*l))/2)    

def offset(step):
    s = step - 1
    return len(seed) + s*(s+1)//2

def find_idx(place):
    step = find_step(place)
    idx = 2*step-2 + offset(step) - place

    if idx < len(seed):
        return idx
    else:
        return find_idx(idx)

def find_char(idx):
    return seed[find_idx(idx)]

def part1():
    start = pwstart-1
    end = start + pwlen

    return ''.join([find_char(i) for i in range(start,end)])


def part2():
    start = 100000000000000 + pwstart-1
    end = start + pwlen
    return ''.join([find_char(i) for i in range(start,end)])

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
