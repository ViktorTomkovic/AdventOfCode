import sys
from collections import Counter

input = ""
#for line in sys.stdin:
#    input = line
input = sys.stdin.read()
input = input.rstrip()

M = { "r" : 0, "o":1, "y": 2, "g":3, "b":4, "v":5}

cur = 0
next = 0
steps = 0
C = Counter[str]()
for letter in input:
    next = M[letter]
    step = next - cur
    if (step <= 0):
        step += 6
    #print(step)
    steps += step
    cur = next
    C[letter] += 1

print(steps)

print(C)


