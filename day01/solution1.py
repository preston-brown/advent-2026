from __future__ import annotations

from collections import Counter, defaultdict
import math

def run(lines):
    dd = defaultdict(int)
    for line in lines:
        value = int(line)
        dd[value] += 1
    c = Counter(dd)
    most_common = [x for (x, y) in c.most_common(3)]
    return math.prod(most_common)
