#!/bin/env python3

import fileinput

mm = [[c for c in l.strip()] for l in fileinput.input()]
tt = []
count = 0
for i,rr in enumerate(mm):
    t1 = []
    for j,c in enumerate(rr):
        if c=='#':
            for j0 in t1:
                if (i-j+j0,j0,j) in tt:
                    count += 1
                tt.append((i,j0,j))
            t1.append(j)

print(count)
