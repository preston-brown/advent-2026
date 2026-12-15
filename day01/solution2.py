from __future__ import annotations

from collections import defaultdict
import math

def run(lines):
    dd = defaultdict(int)
    for line in lines:
        value = int(line)
        dd[value] += 1
    foo = sorted([x for x in dd.items()], key=lambda x: x[1], reverse=False)
    bar = [x for (x, y) in foo][:3]
    return math.prod(bar)
