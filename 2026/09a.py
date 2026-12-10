import sys
from itertools import chain
sys.setrecursionlimit(100000)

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
GRID.append(wall)

def printGrid():
    [print("".join(line)) for line in GRID]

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


def resolve2(r, c):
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
    if len(possible) == 1:
        x = possible.pop()
        GRID[r][c] = x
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
            r = resolve2(row, column)
            if r is not None:
                resolved.append(r)
                change = True
    #printGrid()
    #print(resolved)
    [ALL_CHANGED.append(r) for r in resolved]
    #print(change)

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

assert False
grid = GRID.copy()
def dfs(r, c, rf, cf, l, wl, grid):
    if l == wl:
        for row in range(1,ROWS+1):
            for column in range(1,COLUMNS+1):
                if grid[row][column] == '.':
                    return False

    if grid[r][c] in CSET:
        if grid[r][c] == '-':
            if cf == c - 1:
                return dfs(r,c+1, r,c, l+1, wl, grid)
            if cf == c + 1:
                return dfs(r,c-1, r,c, l+1, wl, grid)
    if grid[r][c] == '.':
        pass

