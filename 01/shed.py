#!/bin/env python3

import fileinput
from collections import Counter

c = [n[0] for n in Counter(int(n) for n in fileinput.input()).most_common()]
print(c[0]*c[1]*c[2])
print(c[-1]*c[-2]*c[-3])
