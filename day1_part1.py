from collections import defaultdict, deque
import sys
import re
sys.setrecursionlimit(1073741824)

with open('day1_input.txt') as f:
    lines = [l.strip() for l in f.readlines()]

    ans = 0
    dial = 50
    for l in lines:
        n = int(l[1:])
        if l[0] == 'R':
            dial = (dial + int(l[1:])) % 100
        else:
            dial = (dial - int(l[1:]) + 100) % 100
        if dial == 0:
            ans += 1
    print(ans)

