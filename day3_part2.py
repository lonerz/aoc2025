from collections import defaultdict, deque
import sys
import re
sys.setrecursionlimit(1073741824)

with open('day3_input.txt') as f:
    lines = [l.strip() for l in f.readlines()]

    NUM = 12  # change to 2 for part 1

    ans = 0
    for l in lines:
        temp = ''
        last_i = -1
        for t in range(NUM):
            mx, mxi = -1, -1
            for i in range(last_i + 1, len(l) - (NUM - t) + 1):
                if int(l[i]) > mx:
                    mx = int(l[i])
                    mxi = i
            last_i = mxi
            temp += str(mx)
        ans += int(temp)
    print(ans)

