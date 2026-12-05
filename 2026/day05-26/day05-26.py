
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict, deque
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day05-{runtype}.txt", "r")

buttons = [ l[1:-1] for l in text_file.readline().split()]

def do_button(value, btn):
    # Implementation for button press
    if btn == 'oct':
        value = int(oct(value)[2:])
    elif btn == 'bksp':
        # backspace
        value //= 10
    elif '*' in btn:
        multiplier = int(btn[1:])
        value *= multiplier
    elif '/' in btn:
        divisor = int(btn[1:])
        value //= divisor
    elif '->' in btn:
        from_base, to_base = btn.split('->')
        value = int(str(value).replace(from_base, to_base))
    else:
        value = 10*value + int(btn)

    return value

def find_all(display, max_turns, max_digits):
    found = set()
    q = deque([(display, 0)])  # (display, turns)

    while q:
        value, turns = q.popleft()

        if value in found:
            continue

        if turns > max_turns and max_turns != -1:
            continue
        found.add(value)

        for btn in buttons:
            new_value = do_button(value, btn)
            if len(str(new_value)) <= max_digits:
                q.append((new_value, turns + 1))
    return found

def part1():
    return sum(find_all(0, 3, 4))

def part2():
    return sum(find_all(0, -1, 4))

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
