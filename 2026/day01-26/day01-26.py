
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict

runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day01-{runtype}.txt", "r")

lines = [int(line.split()[0]) for line in text_file.readlines()]

def part1():
    counts = defaultdict(int)
    for line in lines:
        counts[line] += 1
    counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    return counts[0][0] * counts[1][0] * counts[2][0]

def part2():
    counts = defaultdict(int)
    for line in lines:
        counts[line] += 1
    counts = sorted(counts.items(), key=lambda x: x[1], reverse=False)
    return counts[0][0] * counts[1][0] * counts[2][0]

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
