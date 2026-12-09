#!/bin/env python3

import fileinput

btns = [(n[1], n[-2]) for n in next(fileinput.input()).strip().split()]
nums = set(['0'])

def search(nn0):
    nn = set()
    for n0 in nn0:
        for b in btns:
            if b[0] == b[1]:
                if n0 == '0': n = b[0]
                else: n = n0 + b[0]
            elif b[0] == '*':
                n = str(int(n0)*int(b[1]))
            elif b[0] == '/':
                n = str(int(n0)//int(b[1]))
            elif b[0] == 'o':
                n = oct(int(n0))[2:]
            elif b[0] == 'b':
                n = n0[:-1] if len(n0) > 1 else '0'
            else:
                n = n0.replace(b[0], b[1])
            #print(n0, b, n)
            if len(n) < 5 and n not in nums:
                nn.add(n)
    return nn

nn = nums
while nn:
    nn = search(nn)
    #print(nn)
    nums |= nn
    
print(sum(int(n) for n in nums))
