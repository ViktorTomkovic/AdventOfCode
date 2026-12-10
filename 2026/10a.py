import sys
from collections import deque
from heapq import heapify, heappop, heappush
import pprint
import time
from datetime import datetime

input = sys.stdin.read().strip()

regions = [region.splitlines() for region in input.split("\n\n")]

#print(regions[0])

def splitIntoMazes(region):
    splits = []
    for column in range(1, len(region[0])):
        if all(row[column] == '#' for row in region):
            splits.append(column)

    mazes = []
    left = 0
    for right in splits:
        maze = []
        for row in region:
            maze.append(row[left:right+1])
        mazes.append(maze)
        left = right
    return mazes

def indexOf(grid, char):
    for row in range(len(grid)):
        for column in range(len(grid[0])):
            if grid[row][column] == char:
                return (row, column)
    assert False

def makeGrid(rows, columns, value):
    grid = []
    for row in range(rows):
        grid.append([value for col in range(columns)])
    return grid

MAX = 100000
def BFS(grid, start, end):
    dist = {}
    prev = {}
    f_value = {}
    g_value = {}
    h_value = {}
    sr, sc = start
    dist[(sr,sc)] = 0
    visited = set()
    Q = [(0, start, start)]
    heapify(Q)
    while Q:
        (d, (cr, cc), p) = heappop(Q)
        if (cr, cc) in visited:
            continue
        visited.add((cr,cc))
        if grid[cr][cc] == '#':
            continue
        dist[(cr,cc)] = d
        prev[(cr,cc)] = p
        #if (cr, cc) == end:
        #    break
        for dr, dc in [(-1,0), (1,0), (0,-1), (0, 1)]:
            nr, nc = (cr + dr, cc + dc)
            heappush(Q, (d+1, (nr, nc), (cr, cc)))

    return (dist, prev)

mazes = splitIntoMazes(regions[0])
[print(r) for r in mazes[0]]
transposedMazes = [list(x) for x in zip(*mazes)]
[print(r) for r in mazes]
[print(r) for r in transposedMazes]

maze = mazes[0]
dist, prev = BFS(maze, indexOf(maze, '@'), indexOf(maze, 'S'))
sr,sc = indexOf(maze, 'S')
#print(prev)

#[print(r) for r in dist]
#print(dist[(sr,sc)])

P1 = 1
for region in regions:
    mazes = splitIntoMazes(region)
    regionLen = 0
    for maze in mazes:
        start = indexOf(maze, '@')
        sr,sc = indexOf(maze, 'S')
        dist, prev = BFS(maze, start, (sr,sc))
        mazeLen = dist[(sr,sc)]
        regionLen += mazeLen
    print(regionLen)
    P1 *= regionLen

print(f'P1: {P1}')

############################### PART2

def makeMultiNode(grids,r,c):
    dim = len(grids)
    vec = []
    for i in range(dim):
        vec.append((r,c))
    return tuple(vec)

def move(grids, multiNode, dir):
    #print(f'mn:{multiNode}')
    a = list(multiNode)
    b = []
    dr, dc = dir
    #print(a)
    for i, cccccc in enumerate(a):
        #print(cccccc)
        r, c = cccccc
        tr, tc = r + dr, c + dc
        if grids[i][tr][tc] == "#":
            # not able to move
            tr, tc = r, c
        b.append((tr, tc))
    return tuple(b)

def calculate_h_value(multiNode, end):
    value = 0
    (er, ec) = list(end)[0]
    for (r,c) in list(multiNode):
        value += ((r-er)*(r-er) + (c-ec)*(c-ec))
    return value

MAX = 10000000
def BFS2(grids, start, end):
    toEndValue = []
    for grid in grids:
        toEndValue.append(BFS(grid, end[0], start[0]))
    calc_h = lambda mn: max([toEndValue[i][0][mn[i]] for i in range(len(mn))])
    dist = {}
    prev = {}
    f_value = {}
    g_value = {}
    h_value = {}
    dist[start] = 0
    f_value[start] = 0
    g_value[start] = 0
    h_value[start] = 0
    visited = set()
    Q = [(0, start, start)]
    heapify(Q)
    while Q:
        (distance, multiNode, previous) = heappop(Q)
        if multiNode in visited:
            continue
        if distance > dist.get(multiNode, MAX):
            continue
        visited.add(multiNode)
        dist[multiNode] = distance
        prev[multiNode] = previous
        if multiNode == end:
            break
        for dir in [(-1,0), (1,0), (0,-1), (0, 1)]:
            nextNode = move(grids, multiNode, dir)
            g_new = g_value[multiNode] + 1
            #h_new = calculate_h_value(multiNode, end)
            h_new = calc_h(multiNode)
            f_new = g_new+h_new
            if f_new < f_value.get(nextNode, MAX):
                f_value[nextNode] = f_new
                g_value[nextNode] = g_new
                h_value[nextNode] = h_new
                heappush(Q, (g_new, nextNode, multiNode))

    return (g_value, prev)

mazes = splitIntoMazes(regions[0])
maze = mazes[0]
transposedMazes = [list(x) for x in zip(*mazes)]
#[print(r) for r in mazes]
#[print(r) for r in transposedMazes]
#print(f'wtf:{len(mazes)}')
(sr, sc) = indexOf(maze, '@')
(er, ec) = indexOf(maze, 'S')
start2 = makeMultiNode(mazes, sr, sc)
end2 = makeMultiNode(mazes, er, ec)
#print(start2)
#dist, prev = BFS2(mazes, start2, end2)
#print(dist[end2])

def makePath(prev, end):
    curr = end
    next = prev[curr]
    path = []
    path.append(curr)
    path.append(next)
    while curr != next:
        path.append(next)
        curr = next
        next = prev[next]
    return path

#vpath = makePath(prev, end2)
#print(" -> ".join(pprint.pformat(e) for e in vpath[::-1]))

P2 = 1
hm = datetime.now()
factors = []
for region in regions:
    mazes = splitIntoMazes(region)
    transposedMazes = [list(x) for x in zip(*mazes)]
    [print(r) for r in transposedMazes]
    regionLen = 0
    maze = mazes[0]
    (sr, sc) = indexOf(maze, '@')
    (er, ec) = indexOf(maze, 'S')
    start2 = makeMultiNode(mazes, sr, sc)
    end2 = makeMultiNode(mazes, er, ec)
    dist, prev = BFS2(mazes, start2, end2)
    #print(dist)
    regionLen = dist[end2]
    print(regionLen)
    P2 *= regionLen
    factors.append(regionLen)
    hm2 = datetime.now()
    print(f'elapsed: {hm2 - hm}')
    hm = hm2

print(f'factors: {factors} P2: {P2}')

# 1625451520 too high 608*77*32*31*35
# factors: [34, 30, 31, 76, 607] P2: 1458693840 too high
# [30, 29, 70, 573] P2: 34895700 * 24 = 837496800
