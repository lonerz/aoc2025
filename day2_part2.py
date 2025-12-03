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
            works = False
            for m in range(2, len(t) + 1):
                if len(t) % m == 0:
                    temp = True
                    f = t[:len(t)//m]
                    for x in range(m - 1):
                        if f != t[len(t)//m*(x+1):len(t)//m*(x+2)]:
                            temp = False
                    if temp:
                        works = True
            if works:
                ans += z
    print(ans)

