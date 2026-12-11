import sys

input = sys.stdin.read().strip()

acc = 2026

for line in input.splitlines():
    line = line.removeprefix("acc = ")
    if "if" in line:
        line = line + " else acc"
    acc = eval(line)

print(f'P1: {acc}')

# 1500193929 - acc if acc > 750973068 -> 1 [[-399163293, 744302482]]
ranges = [[2026, 2026]]
#ranges = [[-399163293, 744302482]]
#input = "1500193929 - acc if acc > 750973068"

for line in reversed(input.splitlines()):
    line = line.removeprefix("acc = ")
    print(f'{line} -> {len(ranges)} {list(ranges)[:5]}')
    if "if" in line:
        a, op, b, _, _, cop, ca = line.split(' ')
        ca = int(ca)
    else:
        a, op, b = line.split(' ')
        cop = ca = None
    # reading comprehension...
    na = int(a) if op == '-' else int(b)
    newRanges = []
    for start, end in ranges:
        if cop == '<':
            if start >= ca:
#                print(f'a:{(start, end)}')
                newRanges.append([start, end])
            elif end >= ca:
#                print(f'b:{(start, end)}')
                newRanges.append([ca, end])
        if cop == '>':
            if end <= ca:
#                print(f'c:{(start, end)}')
                newRanges.append([start, end])
            elif start <= ca:
#                print(f'd:{(start, end)}')
                newRanges.append([start, ca])

#        print(f'before: {[start, end]}')
        if op == '+':
            start,end = start-na, end-na
        if op == '-':
            start,end = na-end, na-start
#        print(f'after: {[start, end]}')

        if cop == '<':
            if end < ca:
#                print(f'q:{(start, end)}')
                newRanges.append([start, end])
            elif start < ca:
#                print(f'w:{(start, end)}')
                newRanges.append([start, ca-1])
        if cop == '>':
            if start > ca:
#                print(f'e:{(start, end)}')
                newRanges.append([start, end])
            elif end > ca:
#                print(f'r:{(start, end)}')
                newRanges.append([ca+1, end])
        if cop is None:
            newRanges.append([start, end])
        #print([start, end, newRanges])

    newRanges.sort()
    #print(newRanges)
    i = 1
    while i < len(newRanges):
        if newRanges[i-1][1] + 1 >= newRanges[i][0]:
            newRanges[i-1][1] = max(newRanges[i-1][1], newRanges.pop(i)[1])
        else:
            i += 1
    ranges = newRanges
    #print(ranges)
    #print(len(ranges))

def grr(ranges):
    s = 0
    for start, end in ranges:
        s += end - start + 1
    return s
#print(len(ranges))
print(f'P2: {grr(ranges)}')

# 2092236566418249 too high
# 99046908161376
# 131253307259968
