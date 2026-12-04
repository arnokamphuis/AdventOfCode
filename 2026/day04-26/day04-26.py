
# read command-line parameters and based on that read the input file
import sys
runtype = sys.argv[1]
runpart = int(sys.argv[2])
if len(sys.argv) > 3:
    runs = int(sys.argv[3])
else:
    runs = 1

text_file = open(f"day04-{runtype}.txt", "r")

barcodes = [line.strip() for line in text_file.readlines()]

def total_instructions(barcode):
    for i in range(1,len(barcode)+1):
        items = []
        for j in range(1, len(barcode)+1, i):
            items.append(barcode[j-1:j-1+i])
        items[-1] = items[-1].ljust(i, "?")
        correct = True
        for j in range(i):
            target = items[0][j]
            for k in range(len(items)):
                if items[k][j] != '?' and target == '?':
                    target = items[k][j]
                if items[k][j] == '?' or items[k][j] == target:
                    continue
                else:
                    correct = False
                    break
            else:
                if not correct:
                    break
        if correct:
            return i

    return float('nan')


def part1():
    total = 0
    for barcode in barcodes:
        total += total_instructions(barcode)
    return total


def part2():
    barcode = ''.join(barcodes)
    return total_instructions(barcode)

if runpart == 1 or runpart == 0:
    for run in range(runs):
        resp1 = part1()
    print("Part 1: {}".format(resp1))

if runpart == 2 or runpart == 0:
    for run in range(runs):
        resp2 = part2()
    print("Part 2: {}".format(resp2))
    
