from collections import defaultdict, deque
import sys
import re
sys.setrecursionlimit(1073741824)

with open('day3_input.txt') as f:
    lines = [l.strip() for l in f.readlines()]

    ans = 0
    for l in lines:
        mx, mxi = -1, -1
        for i,x in enumerate(l):
            if int(x) > mx and i != len(l) - 1:
                mx = int(x)
                mxi = i
        nx, nxi = -1, -1
        for i in range(mxi + 1, len(l)):
            if int(l[i]) > nx:
                nx = int(l[i])
                nxi = i
        ans += int(str(mx) + str(nx))
    print(ans)

