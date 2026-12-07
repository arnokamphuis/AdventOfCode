
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict
import sympy as sp; 
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day07-{runtype}.txt", "r")

lines = [line.split() for line in text_file.readlines()]

vars = ['_'+v for l in lines for v in l if v.lower() != v]
vars = list(set(vars))


rules = []
for line in lines:
    if line[2] == 'at':
        rules.append( '-_' + line[0] + '+' + line[3].replace(',','+1j*') )
    if line[3] == 'from':
        rules.append( '-_' + line[0] + '+_' + line[-1] + '+' + line[2].replace(',','+1j*'))
    if line[2] == 'between':
        rules.append( '-_' + line[0] + '+_' + line[3] + '/2+_' + line[5] + '/2')

res, ans = sp.solve(rules, vars), sp.symbols('_SHOVEL _X')

def part1():
    return str([res[p] for p in ans][0]).replace(' + ', ',')[:-2]

def part2():
    return str([res[p] for p in ans][1]).replace(' + ', ',')[:-2]

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
