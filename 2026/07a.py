import sys
import math
from collections import deque

input = sys.stdin.read().strip()

N0 = {}
N1 = {}
N2 = {}
AND = " and "
LAND = len(AND)
FROM = "from "
LFROM = len(FROM)
for line in input.splitlines():
    rest = line
    # parse label
    si = rest.find(" ")
    label = rest[:si]
    rest = rest[si+1:]

    # cut "is "
    si = rest.find(" ")
    rest = rest[si+1:]

    # parse kind
    si = rest.find(" ")
    kind = rest[:si]
    rest = rest[si+1:]

    match kind:
        case "at":
            comma = rest.find(",")
            N0[label] = (int(rest[:comma]), int(rest[comma+1:]))
        case "between":
            divider = rest.find(AND)
            print(["======> ",rest[divider + LAND:]])
            N2[label] = (rest[:divider], rest[divider + LAND:])
        case _:
            comma = kind.find(",")
            #print([line, rest, comma])
            N1[label] = ((int(kind[:comma]), int(kind[comma+1:])), rest[LFROM:])

#print(N0)
#print(N1)
#print(N2)

def position(label):
    #print(label)
    if label in N0:
        return N0[label]
    elif label in N1:
        ((tx, ty), labelFrom) = N1[label]
        (px, py) = position(labelFrom)
        return (px + tx, py + ty)
    elif label in N2:
        (labelA, labelB) = N2[label]
        (ax, ay) = position(labelA)
        (bx, by) = position(labelB)
        return ((ax + bx) / 2, (ay + by) / 2)
    else:
        assert False

print(position("SHOVEL"))

RES = N0.copy()
UN = set(list(N1.keys()) + list(N2.keys()))

#UN.remove(label)
while UN:
    print("=========")
    #print(RES)
    solvedLabels = set()
    for unsolved in UN:
        # print(unsolved)
        if unsolved in N1:
            ((tx, ty), labelFrom) = N1[unsolved]
            if labelFrom in RES:
                (px, py) = RES[labelFrom]
                RES[unsolved] = (px + tx, py + ty)
                solvedLabels.add(unsolved)
        elif unsolved in N2:
            (labelA, labelB) = N2[unsolved]
            if (labelA in RES) and (labelB in RES):
                (ax, ay) = RES[labelA]
                (bx, by) = RES[labelB]
                RES[unsolved] = ((ax + bx) / 2, (ay + by) / 2)
                solvedLabels.add(unsolved)
        else:
            assert False

    print("*********")
    print(solvedLabels)
    print("*********")
    UN = UN - solvedLabels
    if not solvedLabels:
        break

# print(RES)

minX = min(x for (x, y) in RES.values())
maxX = max(x for (x, y) in RES.values())
minY = min(y for (x, y) in RES.values())
maxY = max(y for (x, y) in RES.values())

DD = 10
W = maxX - minX + 1 + DD
H = maxY - minY + 1 + DD
print([minX, maxX, minY, maxY, W, H])

TRES = [(x - minX, y - minY) for (x, y) in RES.values()]
TRES2 = {key: (x - minX, y - minY) for key, (x, y) in RES.items()}

print(len(TRES2))
print(TRES2["SHOVEL"])
#print(TRES2["X"])

from PIL import Image, ImageDraw

# Create an image as input:
nodeImage = Image.new(mode="RGB", size=(W, H), color="white")
pixelMap = nodeImage.load()
canvas = ImageDraw.Draw(nodeImage)

ppp = (0,0)
for label, (x, y) in TRES2.items():
    #print([x, y, W, H])
    #pixelMap[x,y] = (0, 0, 0)
    #ppp = (x, y)
    fc = "red"
    if label == "SHOVEL":
        fc = "green"
    canvas.rectangle([(x,y), (x+DD, y+DD)], fill = fc, outline = "black")

#nodeImage.save("output/giantX.png", format="png")

#     2593,   4708
#+   15417,  10241
#    18010,  15949
