#!/bin/env python3

import fileinput

mm = [[c for c in l.strip()] for l in fileinput.input()]
t1 = []
tt = set()
count = 0
for i,rr in enumerate(mm):
    for j,c in enumerate(rr):
        if c=='#':
            for i0,j0 in t1:
                if j0 < j:
                    p = (i0-j+j0,j0+i-i0,i-j+j0,j+i-i0)
                    #print("have", (i0,j0,i,j), " want", p)
                    if p in tt:
                        count += 1
                    tt.add((i0,j0,i,j))
            t1.append((i,j))

print(count)
