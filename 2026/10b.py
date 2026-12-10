import sys
from collections import deque
from collections.abc import Iterable
#from heapq import heapify, heappop, heappush
import heapq
import pprint
import time
from datetime import datetime

input = sys.stdin.read().strip()

regions = [region.splitlines() for region in input.split("\n\n")]

#print(regions[0])

def parseData(region):
    splits = []
    for column in range(1, len(region[0])):
        if all(row[column] == '#' for row in region):
            splits.append(column)

    mazes = []
    starts = []
    ends = []
    grid = []
    left = 0
    for right in splits:
        for row in range(len(region)):
            for column in range(left, right+1):
                if region[row][column] == '@':
                    starts.append(row + column*1j)
                if region[row][column] == 'S':
                    ends.append(row + column*1j)
                if region[row][column] != '#':
                    grid.append(row + column*1j)
        left = right
    return grid, starts, ends

#class Cell:
#    def __init__(self):

#def makeIter(x): 
#    try: 
#        return iter(x) 
#    except TypeError: 
#        # We seem to be dealing with something that cannot be itereated over. 
#        return iter((x,))

def makeNode(grid, current, delta):
    if not isinstance(current, Iterable):
        newPos = current + delta
        if newPos not in grid:
            newPos = current
        return newPos
    new = []
    for part in current:
        newPart = part + delta
        if newPart not in grid:
            newPart = part
        new.append(newPart)
    #print(new)
    return tuple(new)

MAX = 100000

def astar(grid, start, end, hFun, computeAll):
    hackSoComplexNumberComparisonNeverHappens = 1
    cameFrom = {}
    openSet = [(0, hackSoComplexNumberComparisonNeverHappens, start)]
    heapq.heapify(openSet)
    closedSet = set()
    # distance from start
    gValue = {}
    gValue[start] = 0
    # heuristic guess - distance to end
    hValue = {}
    hValue[start] = hFun(start)
    # computed f = g + h
    fValue = {}
    fValue[start] = gValue[start] + hValue[start]

    #print(openSet)
    while openSet:
        #print(['iter', openSet, closedSet])
        d, _, currentV = heapq.heappop(openSet)
        #print(['current', d, currentV, start, currentV in closedSet])
        if currentV in closedSet:
            continue
        closedSet.add(currentV)
        if currentV == end and not computeAll:
            return gValue, cameFrom
        gNew = gValue[currentV] + 1
        for delta in [1, -1, 1j, -1j]:
            neighbor = makeNode(grid, currentV, delta)
            #print(neighbor)
            if neighbor not in closedSet and gNew < gValue.get(neighbor, MAX):
                hValue[neighbor] = hFun(neighbor)
                gValue[neighbor] = gNew
                fValue[neighbor] = hValue[neighbor] + gValue[neighbor]
                cameFrom[neighbor] = currentV
                hackSoComplexNumberComparisonNeverHappens += 1
                #print(['push', fValue[neighbor], neighbor])
                heapq.heappush(openSet, (fValue[neighbor], hackSoComplexNumberComparisonNeverHappens, neighbor))
    if computeAll:
        return gValue, cameFrom
    assert False

HDIJKSTRA = lambda node: 0
def bbbb(hvalues):
    def aaaa(node):
        if not isinstance(node, Iterable):
            return hvalues[node]
        return max([hvalues[part] for part in node])
    return aaaa
P1 = 1
P2 = 1
now1 = datetime.now()
for region in regions:
    grid, starts, ends = parseData(region)
    #print(grid, starts[0], ends[0])
    p1p = 0
    precomputedH = {}
    for i in range(len(starts)):
        asdf = astar(grid, ends[i], starts[i], HDIJKSTRA, True)[0]
        p1pp = asdf[starts[i]]
        #print(f'robot{i}: {p1pp}')
        p1p += p1pp
        precomputedH.update(asdf)
    p2dist, _ = astar(grid, tuple(starts), tuple(ends), bbbb(precomputedH), False)
    p2pp = p2dist[tuple(ends)]
    print(f'Single: {p1p}')
    print(f'Broadcast: {p2pp}')
    P1 *= p1p
    P2 *= p2pp
    now2 = datetime.now()
    print(f'Elapsed: {now2 - now1}')
    now1 = now2

print(f'P1: {P1}')
print(f'P2: {P2}')
