
# read command-line parameters and based on that read the input file
import sys
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day02-{runtype}.txt", "r")

order = list("roygbv")

program = list(text_file.read().splitlines()[0])


def part1():
    waypoint_index = 0
    order_index = 0
    total_steps = 0
    for waypoint_index in range(len(program)):
        next_waypoint = program[waypoint_index]
        curr_waypoint = order[order_index]
        next_order_index = order.index(next_waypoint)
        if next_order_index > order_index:
            steps = next_order_index - order_index
        else:
            steps = len(order) - order_index + next_order_index
        total_steps += steps
        order_index = next_order_index

    return total_steps



def part2():
    global program
    reshuffeled_program = program.copy()
    waypoint_index = 0
    order_index = 0
    total_steps = 0
    total_waypoints = len(reshuffeled_program)
    for waypoint_index in range(total_waypoints):
        for i in range(len(order)):
            next_order_index = order_index - i
            if next_order_index < 0:
                next_order_index += len(order)
            next_candidate = order[next_order_index]
            if next_candidate not in reshuffeled_program[waypoint_index:]:
                continue
            idx = reshuffeled_program[waypoint_index:].index(next_candidate)
            if idx != -1:
                steps = len(order) - i
                total_steps += steps
                # reshuffle the program to move the next candidate to the current waypoint index
                reshuffeled_program = reshuffeled_program[:waypoint_index] + [order[next_order_index]] + reshuffeled_program[waypoint_index:waypoint_index + idx] + reshuffeled_program[waypoint_index +idx + 1:]
                order_index = next_order_index
                break
    return total_steps

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
