from __future__ import annotations

import math


def run(lines):
    seed, start, length = parse_input(lines)
    seed_length = len(seed)
    for i in range(25):
        print(i, get_segment(i, seed_length))


def parse_input(lines):
    seed, start, length = None, None, None
    for i, line in enumerate(lines):
        if i == 0:
            seed = line.split(": ")[1]
        elif i == 1:
            start = int(line.split(": ")[1])
        elif i == 2:
            length = int(line.split(": ")[1])
        else:
            raise ValueError(f"More lines than expected")
    return seed, start, length


def get_segment(i, seed_length):
    if i < seed_length:
        return 0
    i -= seed_length
    return math.floor(math.sqrt(2 * i) + 0.5)

    