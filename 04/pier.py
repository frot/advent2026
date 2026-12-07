#!/bin/env python3

import fileinput

count = 0
for line in fileinput.input():
    ll = line.strip().rstrip('?')
    n = len(set(c for c in ll if c != '?'))
    if n<2:
        count += 1
        #print(line.strip(), "", 1)
    elif n==len(ll):
        count += n
        #print(line.strip(), "", n)
    else:
        for n1,c1 in enumerate(ll[n:], start=n):
            pp = [c for c in ll[:n1]]
            for n2,c2 in enumerate(ll[n1:], start=n1):
                if pp[(n2-n1)%n1] != c2 and c2 != '?':
                    if pp[(n2-n1)%n1] == '?':
                        pp[(n2-n1)%n1] = c2
                    else:
                        pp.append(c1)
                        break
            else:
                break
        count += len(pp)
        #print(line.strip(), pp, len(pp))

print(count)
