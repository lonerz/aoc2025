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
            ans += n // 100
            ans += (1 if dial + n % 100 >= 100 and n % 100 and dial else 0)
            dial = (dial + int(l[1:])) % 100
        else:
            ans += n // 100
            ans += (1 if dial - (n % 100) <= 0 and n % 100 and dial else 0)
            dial = (dial - int(l[1:]) + 100) % 100
    print(ans)

