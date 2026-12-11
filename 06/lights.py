#!/bin/env python3

import fileinput
from collections import defaultdict

ll1 = {line.split('-')[0]: line.strip().split('-')[1].split(',') for line in fileinput.input()}
ll2 = defaultdict(list)
for k, vv in ll1.items():
    ll2[k].extend(vv)
    for v in vv:
        ll2[v].append(k)

dd = []
for k,v in ll2.items():
    if len(v) == 2:
        j = 0
        d = {k: 0}
        nn = set(v)
        while nn:
            j += 1
            nn2 = set()
            for n in nn:
                if n not in d:
                    d[n] = j
                    nn2 |= set(ll2[n])
            nn = nn2
        dd.append(d)

# part 1
print(set(dd[0].items()) & set(dd[1].items()) & set(dd[2].items()))

# part 2
print(dd[0]['1'], dd[1]['1'], dd[2]['1'], dd[3]['1'])
print(dd[0]['2'], dd[1]['2'], dd[2]['2'], dd[3]['2'])
print(dd[0]['3'], dd[1]['3'], dd[2]['3'], dd[3]['3'])
print(dd[0]['2026'], dd[1]['2026'], dd[2]['2026'], dd[3]['2026'])

"""
17 49 63 31
64 38 16 42
13 35 67 45
42 30 38 50

dd[3] = origo?

y=(80-d2+d1)/2
x=d1-y

"""

def co(d1, d2):
    y=(80-d2+d1)/2
    return (d1-y, y)

(x1,y1) = co(dd[3]['1'], dd[2]['1'])
(xoff,yoff) = (47-x1,30-y1)

(x2,y2) = co(dd[3]['2'], dd[2]['2'])
print(x2+xoff, y2+yoff)

(xx,yx) = co(dd[3]['2026'],dd[2]['2026'])
print(f'{int(xx+xoff)},{int(yx+yoff)}')
