
# read command-line parameters and based on that read the input file
import sys
from collections import defaultdict
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day09-{runtype}.txt", "r")

lines = [list(line.strip()) for line in text_file.readlines()]
R, C = len(lines), len(lines[0])
board = defaultdict(str)
circuit_count = 0
for y in range(R):
    for x in range(C):
        board[(x,y)] = lines[y][x]
        if lines[y][x]!='#':
            circuit_count += 1

for y in range(R):
    board[(-1,y)] = '#'
    board[( C,y)] = '#'
for x in range(C):
    board[(x,-1)] = '#'
    board[(x, R)] = '#'

UP    = ( 0,-1)
DOWN  = ( 0, 1)
LEFT  = (-1, 0)
RIGHT = ( 1, 0)
nbrs = [UP, RIGHT, DOWN, LEFT] # up, right, down, left


def calculate_cost(board):
    costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }
    total = 0
    for y in range(R):
        for x in range(C):
            if board[(x,y)] in costs:
                total += costs[board[(x,y)]] * (1 + y + 1000*x)

    return total


possible = {
    'L': set([UP,RIGHT]),
    'F': set([DOWN,RIGHT]),
    'J': set([UP,LEFT]),
    '7': set([DOWN,LEFT]),
    '|': set([UP,DOWN]),
    '-': set([LEFT,RIGHT]),
    '.': set([LEFT,UP,DOWN,RIGHT]),
    '#': set()
}

def print_circuit(board):
    print('*'*80)
    for y in range(R):
        for x in range(C):
            print(board[(x,y)], end='')
        print()
    print('*'*80)


def graph_to_board(graph):
    dirgraph = {
        pos: set([(nbr[0]-pos[0], nbr[1]-pos[1]) for nbr in graph[pos]]) for pos in graph
    }

    board = {
        pos:  [p  for p in possible if possible[p]==dirgraph[pos]] for pos in dirgraph
    }

    board = {
        pos: v[0] if len(v)==1 else '.' for pos,v in board.items() 
    }

    return board



def solve(board, part):
    board = { pos: s for pos,s in board.items() if pos[0]!=-1 and pos[0]!=C and pos[1]!=-1 and pos[1]!=R}
    graph = { pos: possible[circuit] for pos,circuit in board.items() }
    graph = { pos: { (pos[0]+d[0], pos[1]+d[1]) for d in graph[pos] if (pos[0]+d[0], pos[1]+d[1]) in graph } for pos in graph }

    cg = {}
    while not cg == graph:
        cg = graph.copy()

        for pos in graph:
            if len(graph[pos])==2:
                continue

            # keep neighbors for which the current node is a possible neighbor of that neighbor
            graph[pos] =  {other for other in graph[pos] if other in graph and pos in graph[other]}
            # get the neighbors of the current node that are done
            done = { nbr for nbr in graph[pos] if len(graph[nbr])==2 }

            if len(done) == 2:
                graph[pos] = done

            if len(done)==1 and part==2:
                # get the single neighbor that is done
                a, (b,) = pos, done
                # traverse neighbors that are done (follow the loop)
                while len(graph[b])==2:
                    # get the next neighbor and remove self from neighbor list to 
                    # avoid going back to where we came from
                    a, (b,) = b, graph[b] - {a}

                # loop finished
                # remove the neighbour that is illegal
                graph[pos] -= {b}

    return graph_to_board(graph)

def part1():
    return calculate_cost(solve(board.copy(),1))


def part2():
    return calculate_cost(solve(board.copy(),2))

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
