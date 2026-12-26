from __future__ import annotations


def run(lines):
    seed, start, length = parse_input(lines)
    string = grow_string(seed, start + length)
    password = string[start - 1:start + length - 1]
    return password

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


def grow_string(seed, size):
    result = seed
    i = 0
    while len(result) < size:
        result = result + "".join(reversed(result[i:2 * i + 1]))
        i += 1
    return result
