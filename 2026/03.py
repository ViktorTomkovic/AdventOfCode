import sys
from collections import Counter

input = ""
F = []
for line in sys.stdin:
    input = line.rstrip()
    F.append(input)

print(F)

def ob(a,b,c,d):
    return a < 0 or a >= c or b < 0 or b >= d


A = []
P1 = 0
P2 = 0
RX = len(F)
RY = len(F[0])
for r in range(len(F)):
    B = []
    for c in range(len(F[0])):
        C = 0
        for j in range(max(RX,RY)):
            jj = j + 1
            #print("==")
            for g in range(jj):
                y = jj - g
                x = jj - y
                pos1 = [r,c]
                pos2 = [r-x,c-y]
                if ob(pos2[0], pos2[1], RX, RY):
                    continue
                pos3 = [pos2[0]-y, pos2[1]+x]
                if ob(pos3[0], pos3[1], RX, RY):
                    continue
                pos4 = [pos3[0]+x, pos3[1]+y]
                if ob(pos4[0], pos4[1], RX, RY):
                    continue
                pos5 = [pos4[0]+y, pos4[1]-x]
                #print([[x,y], pos1, pos2, pos3, pos4, pos5])
                if(F[pos1[0]][pos1[1]] == "#" and F[pos2[0]][pos2[1]] == "#" and F[pos3[0]][pos3[1]] == "#" and F[pos4[0]][pos4[1]] == "#"):
                    #C += 1
                    P2 += 1
            rr = r - jj
            cc = c - jj
            if rr < 0 or cc < 0:
                continue
            if(F[r][c] == "#" and F[rr][c] == "#" and F[r][cc] == "#" and F[rr][cc] == "#"):
                C += 1
                P1 += 1
        B.append(C)
    A.append(B)
print(A)
print(P1)
print(P2)

