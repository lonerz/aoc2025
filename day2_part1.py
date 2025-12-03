from collections import defaultdict, deque
import sys
import re
sys.setrecursionlimit(1073741824)

with open('day2_input.txt') as f:
    line = f.read().strip()
    lines = line.split(',')

    ans = 0
    for l in lines:
        x,y = l.split('-')
        x,y = int(x), int(y)
        for z in range(x, y + 1):
            t = str(z)
            if len(t) % 2 == 0 and t[:len(t)//2] == t[len(t)//2:]:
                ans += z
    print(ans)

