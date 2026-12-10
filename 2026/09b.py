import sys
from itertools import chain
import copy

input = sys.stdin.read().strip()

lines = input.splitlines()
COLUMNS = len(lines[0])
ROWS = len(lines)
print([COLUMNS, ROWS])

GRID = []
wall = ['#' for i in range(COLUMNS+2)]
GRID.append(wall)
for line in lines:
    row = ['#']
    for ch in line:
        row.append(ch)
    row.append('#')
    GRID.append(row)
GRID.append(copy.deepcopy(wall))

def printGrid():
    [print("".join(line)) for line in GRID]

# union-set
PARENT = copy.deepcopy(GRID)
# init union-set
for r in range(ROWS+2):
    for c in range(COLUMNS+2):
        PARENT[r][c] = (r,c)

def usFind(r,c):
    (pr, pc) = PARENT[r][c]
    if (pr, pc) == (r,c):
        return (r,c)
    PARENT[r][c] = usFind(pr, pc)
    return PARENT[r][c]

def usMerge(ra, ca, rb, cb):
    (rAr, rAc) = usFind(ra, ca)
    (rBr, rBc) = usFind(rb, cb)
    if (rAr, rAc) != (rBr, rBc):
        PARENT[rAr][rAc] = PARENT[rBr][rBc]

def usConnected(ra, ca, rb, cb):
    (rAr, rAc) = usFind(ra, ca)
    (rBr, rBc) = usFind(rb, cb)
    return (rAr, rAc) == (rBr, rBc)


def printParent():
    for r in range(ROWS+2):
        for c in range(COLUMNS+2):
            PARENT[r][c] = usFind(r,c)
    [print((line)) for line in PARENT]

printParent()

CMAP = {'|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13}
CSET = set(CMAP.keys())
S_FORBID = { 'N': {'-', '7', 'F'},
            'W': {'|', 'F', 'L'},
            'S': {'-', 'J', 'L'},
            'E': {'|', 'J', '7'}}
W_FORBID = { 'N': {'|', 'J', 'L'},
            'W': {'-', 'J', '7'},
            'S': {'|', 'F', '7'},
            'E': {'-', 'F', 'L'}}
WSET = set(['F', '-', 'L'])
NSET = set(['F', '|', '7'])
ESET = set(['7', '-', 'J'])
SSET = set(['J', '|', 'L'])
WWAL2 = set(['J', '|', '7', '#'])
NWAL2 = set(['J', '-', 'L', '#'])
EWAL2 = set(['L', '|', 'F', '#'])
SWAL2 = set(['F', '-', '7', '#'])
WWAL = set(['J', '|', '7', '#', '.'])
NWAL = set(['J', '-', 'L', '#', '.'])
EWAL = set(['L', '|', 'F', '#', '.'])
SWAL = set(['F', '-', '7', '#', '.'])

def resolveUs(r, c):
    if GRID[r][c] in ESET: usMerge(r,c,r,c-1)
    if GRID[r][c] in WSET: usMerge(r,c,r,c+1)
    if GRID[r][c] in NSET: usMerge(r,c,r+1,c)
    if GRID[r][c] in SSET: usMerge(r,c,r-1,c)

# union base
for r in range(1,ROWS+1):
    for c in range(1,COLUMNS+1):
        resolveUs(r,c)

printParent()

def resolve2(r, c, p2):
    if GRID[r][c] != '.':
        return None
    possible = CSET.copy()
    if GRID[r-1][c] in NSET:
        possible = possible.difference(S_FORBID['N'])
    if GRID[r][c-1] in WSET:
        possible = possible.difference(S_FORBID['W'])
    if GRID[r+1][c] in SSET:
        possible = possible.difference(S_FORBID['S'])
    if GRID[r][c+1] in ESET:
        possible = possible.difference(S_FORBID['E'])
    if GRID[r-1][c] in NWAL2:
        possible = possible.difference(W_FORBID['N'])
    if GRID[r][c-1] in WWAL2:
        possible = possible.difference(W_FORBID['W'])
    if GRID[r+1][c] in SWAL2:
        possible = possible.difference(W_FORBID['S'])
    if GRID[r][c+1] in EWAL2:
        possible = possible.difference(W_FORBID['E'])
    if (p2 and usConnected(r,c,r-1,c) and GRID[r-1][c] == "."):
        possible = possible.difference(W_FORBID['N'])
    if (p2 and usConnected(r,c,r,c-1) and GRID[r][c-1] == "."):
        possible = possible.difference(W_FORBID['W'])
    if (p2 and usConnected(r,c,r+1,c) and GRID[r+1][c] == "."):
        possible = possible.difference(W_FORBID['S'])
    if (p2 and usConnected(r,c,r,c+1) and GRID[r][c+1] == "."):
        possible = possible.difference(W_FORBID['E'])
    if len(possible) == 1:
        x = possible.pop()
        GRID[r][c] = x
        resolveUs(r,c)
        return [x, r, c]


    x = None
    if GRID[r-1][c] in NSET and GRID[r][c+1] in ESET and GRID[r+1][c] in SWAL and GRID[r][c-1] in WWAL:
        x = 'L'
    elif GRID[r-1][c] in NSET and GRID[r][c+1] in EWAL and GRID[r+1][c] in SSET and GRID[r][c-1] in WWAL:
        x = '|'
    elif GRID[r-1][c] in NSET and GRID[r][c+1] in EWAL and GRID[r+1][c] in SWAL and GRID[r][c-1] in WSET:
        x = 'J'
    elif GRID[r-1][c] in NWAL and GRID[r][c+1] in ESET and GRID[r+1][c] in SSET and GRID[r][c-1] in WWAL:
        x = 'F'
    elif GRID[r-1][c] in NWAL and GRID[r][c+1] in EWAL and GRID[r+1][c] in SSET and GRID[r][c-1] in WSET:
        x = '7'
    elif GRID[r-1][c] in NWAL and GRID[r][c+1] in ESET and GRID[r+1][c] in SWAL and GRID[r][c-1] in WSET:
        x = '-'
    else:
        x = None
    if x is not None:
        GRID[r][c] = x
        resolveUs(r,c)
        return [x, r, c]

    return None

ALL_CHANGED = []
printGrid()
change = True
while change:
    change = False
    resolved = []
    for row in range(1,ROWS+1):
        for column in range(1,COLUMNS+1):
            r = resolve2(row, column, False)
            if r is not None:
                resolved.append(r)
                change = True
    #printGrid()
    #print(resolved)
    [ALL_CHANGED.append(r) for r in resolved]
    #print(change)

printParent()
printGrid()

#print(ALL_CHANGED)

def printTime(x, r, c):
    position = r + c*1000 - 1000
    value = CMAP[x]
    return position * value

CH_TIME = 0
for [x, r, c] in ALL_CHANGED:
    pt = printTime(x, r, c)
    CH_TIME += pt
    #print([x, r, c, pt])

PART1=0
dots = 0
all = 0

for row in range(1,ROWS+1):
    for column in range(1,COLUMNS+1):
        if GRID[row][column] in CSET:
            PART1 += printTime(GRID[row][column], row, column)
        if GRID[row][column] == '.':
            dots += 1
        if GRID[row][column] != '#':
            all += 1

print(PART1)

print([dots, all])

print(ALL_CHANGED[0])


change = True
while change:
    change = False
    resolved = []
    for row in range(1,ROWS+1):
        for column in range(1,COLUMNS+1):
            r = resolve2(row, column, True)
            if r is not None:
                resolved.append(r)
                change = True
    #printGrid()
    #print(resolved)
    [ALL_CHANGED.append(r) for r in resolved]
    #print(change)

printGrid()

# Here you go, infidels..
for r in range(1,ROWS+1):
    for c in range(1,COLUMNS+1):
        if GRID[r][c] == '.':
            print([r,c])
            x = None
            y = None
            # down
            if GRID[r-1][c] in NSET:
                if GRID[r+1][c] == '.':
                    x = '|'
                    if GRID[r+2][c] in SSET: y = '|'
                    if GRID[r+1][c+1] in ESET: y = 'L'
                    if GRID[r+1][c-1] in WSET: y = 'J'
                    assert y is not None
                    GRID[r+1][c] = y
                if GRID[r][c+1] == '.':
                    x = 'L'
                    if GRID[r][c+2] in ESET: y = '-'
                    if GRID[r-1][c+1] in NSET: y = 'J'
                    if GRID[r+1][c+1] in SSET: y = '7'
                    assert y is not None
                    GRID[r][c+1] = y
                if GRID[r][c-1] == '.':
                    x = 'J'
                    if GRID[r][c-2] in WSET: y = '-'
                    if GRID[r-1][c-1] in NSET: y = 'L'
                    if GRID[r+1][c-1] in SSET: y = 'F'
                    assert y is not None
                    GRID[r][c-1] = y
            # up
            if GRID[r+1][c] in SSET:
                if GRID[r-1][c] == '.':
                    x = '|'
                    if GRID[r-2][c] in NSET: y = '|'
                    if GRID[r-1][c-1] in WSET: y = '7'
                    if GRID[r-1][c+1] in ESET: y = 'F'
                    assert y is not None
                    GRID[r-1][c] = y
                if GRID[r][c+1] == '.':
                    x = 'F'
                    if GRID[r][c+2] in ESET: y = '-'
                    if GRID[r-1][c+1] in NSET: y = 'J'
                    if GRID[r+1][c+1] in SSET: y = '7'
                    assert y is not None
                    GRID[r][c+1] = y
                if GRID[r][c-1] == '.':
                    x = '7'
                    if GRID[r][c-2] in WSET: y = '-'
                    if GRID[r-1][c-1] in NSET: y = 'L'
                    if GRID[r+1][c-1] in SSET: y = 'F'
                    assert y is not None
                    GRID[r][c-1] = y
            # left
            if GRID[r][c+1] in ESET:
                if GRID[r][c-1] == '.':
                    x = '-'
                    if GRID[r][c-2] in WSET: y = '-'
                    if GRID[r-1][c-1] in NSET: y = 'L'
                    if GRID[r+1][c-1] in SSET: y = 'F'
                    assert y is not None
                    GRID[r][c-1] = y
                if GRID[r+1][c] == '.':
                    x = 'F'
                    if GRID[r+2][c] in SSET: y = '|'
                    if GRID[r+1][c-1] in WSET: y = 'J'
                    if GRID[r+1][c+1] in ESET: y = 'L'
                    assert y is not None
                    GRID[r+1][c] = y
                if GRID[r-1][c] == '.':
                    x = 'F'
                    if GRID[r-2][c] in NSET: y = '|'
                    if GRID[r-1][c-1] in WSET: y = '7'
                    if GRID[r-1][c+1] in ESET: y = 'F'
                    assert y is not None
                    GRID[r-1][c] = y
            # right
            if GRID[r][c-1] in WSET:
                if GRID[r][c+1] == '.':
                    x = '-'
                    if GRID[r][c+2] in ESET: y = '-'
                    if GRID[r-1][c+1] in NSET: y = 'J'
                    if GRID[r-1][c+1] in SSET: y = '7'
                    assert y is not None
                    GRID[r][c+1] = y
                if GRID[r-1][c] == '.':
                    x = 'J'
                    if GRID[r-2][c] in NSET: y = '|'
                    if GRID[r-1][c+1] in ESET: y = 'F'
                    if GRID[r-1][c+1] in WSET: y = '7'
                    assert y is not None
                    GRID[r-1][c] = y
                if GRID[r+1][c] == '.':
                    x = '7'
                    if GRID[r+2][c] in SSET: y = '|'
                    if GRID[r+1][c+1] in ESET: y = 'L'
                    if GRID[r+1][c+1] in WSET: y = 'J'
                    assert y is not None
                    GRID[r+1][c] = y
            assert x is not None
            assert y is not None
            GRID[r][c] = x

printParent()
printGrid()

PART2 = 0
for row in range(1,ROWS+1):
    for column in range(1,COLUMNS+1):
        if GRID[row][column] in CSET:
            PART2 += printTime(GRID[row][column], row, column)
print(PART2)

