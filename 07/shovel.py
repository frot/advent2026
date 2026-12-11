#!/bin/env python3

import fileinput
from collections import defaultdict
from pprint import pprint


loc = {}
der = defaultdict(list)
for line in fileinput.input():
    ll = line.strip().split()
    if ll[2] == 'at':
        cc = ll[3].split(',')
        loc[ll[0]] = (int(cc[0]), int(cc[1]))
    elif ll[2] == 'between':
        der[ll[0]].append(('xbe', ll[3], ll[5]))
        der[ll[3]].append(('xbf', ll[0], ll[5]))
        der[ll[5]].append(('xaf', ll[3], ll[0]))
    else:
        cc = ll[2].split(',')
        der[ll[0]].append(('from', (int(cc[0]), int(cc[1])), ll[4]))
        der[ll[4]].append(('from', (-int(cc[0]),-int(cc[1])), ll[0]))


def derive(name, loc, der):
    while der:
        print(len(loc), len(der))
        loc2 = {}
        der2 = defaultdict(list)
        for k, vv in der.items():
            if k not in loc:
                btw = {}
                for v in vv:
                    if v[0] == 'from' and v[2] in loc:
                        (x1, y1) = loc[v[2]]
                        (x2, y2) = v[1]
                        loc2[k] = (x1+x2, y1+y2)
                        break
                    elif v[1] in loc and v[2] in loc:
                        (x1, y1) = loc[v[1]]
                        (x2, y2) = loc[v[2]]
                        if v[0] == 'xbe':
                            # A is between B and C
                            loc2[k] =  (x1 + (x2-x1)/2, y1 + (y2-y1)/2)
                        elif v[0] == 'xbf':
                            # A is before B and C
                            loc2[k] = (x1 - (x2-x1), y1 - (y2-y1))
                        elif v[0] == 'xaf':
                            # A is after B and C
                            loc2[k] = (x2 + (x2-x1), y2 + (y2-y1))
                        break
                    else:
                        der2[k].append(v)
        loc |= loc2
        der = der2
        if not loc2:
            print("Fail!")
            pprint(der)
            return
        if name in loc:
            (x, y) = loc[name]
            print(f'{int(x)},{int(y)}')
            return

    
#derive('SHOVEL', loc, der)
derive('X', loc, der)

# 663967,621041 incorrect
