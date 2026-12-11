
# read command-line parameters and based on that read the input file
import sys
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day11-{runtype}.txt", "r")

lines = [line.split() for line in text_file.readlines()]

program = []

for line in lines:
    value = int(line[4] if line[3] == '+' else line[2])
    op    = line[3]
    if len(line)>5:
        cond_op  = line[-2]
        cond_val = int(line[-1])
    else:
        cond_op  = None
        cond_val = None

    program.append((op,value,cond_op,cond_val))

def execute_instruction(inst, val):
    (op,value,cond_op,cond_val) = inst
    if cond_op:
        if cond_op == '<' and val >= cond_val: return val
        if cond_op == '>' and val <= cond_val: return val

    if op == '+': return val + value
    if op == '-': return value - val

    assert(False)

def part1():
    val = 2026
    for inst in program: val = execute_instruction(inst,val)
    return val

def upd(op, val, value):
    if op == '+': return val - value
    if op == '-': return value - val
    assert(False)

def interval_update(intervals, inst):
    (op,value,cond_op,cond_val) = inst

    new_intervals = []
    for intval in intervals:
        l, r = intval

        rl, rr = upd(op, l, value), upd(op, r, value)
        l1, r1 = min(rl, rr), max(rl, rr)

        if cond_op == '>':
            l1 = max(l1, cond_val + 1)
        if cond_op == '<':
            r1 = min(r1, cond_val - 1)
        if l1 <= r1:
            new_intervals.append([l1,r1])

        if not cond_op:
            continue

        l2, r2 = l,r
        if cond_op == '>':
            r2 = min(r2, cond_val)
        if cond_op == '<':
            l2 = max(l2, cond_val)
        if l2 <= r2:
            new_intervals.append([l2,r2])

    new_intervals.sort(key=lambda interval: interval[0])
    intervals = []
    for ni in new_intervals:
        if len(intervals) > 0:
            if ni[0] <= intervals[-1][1] + 1:
                intervals[-1][1] = max(intervals[-1][1], ni[1])
                continue
        intervals.append(ni)

    # print(f"returning {intervals}")
    return intervals


def part2():
    intervals = [[2026,2026]]
    for inst in program[::-1]:
        intervals = interval_update(intervals,inst)
    count = 0
    for intval in intervals:
        count += intval[1] - intval[0] + 1
    return count

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
