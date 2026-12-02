#!/bin/env python3

import fileinput

n = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

def solve(prog):
    p0 = 0
    c = 0
    for p1 in prog:
        c += (p1 - p0) % 6 or 6
        p0 = p1
    
    print(c)


prog1 = [n[p] for p in next(fileinput.input()).strip()]
solve(prog1)

prog2 = sorted(prog1, reverse=True)
solve(prog2)
