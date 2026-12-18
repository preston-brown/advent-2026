from __future__ import annotations

from collections import Counter, defaultdict
import math

COLORS = 'oygbvr'

def run(lines):
    program = _sort_program(lines[0])
    return _calculate_distance(program)

def blah():
    p
    program = "r" + lines[0]
    map = _build_distance_map()
    distance = 0
    for i in range(len(program) - 1):
        instruction = program[i] + program[i + 1]
        distance += map[instruction]
    return distance



def _sort_program(program):
    program = "".join(sorted(program, key=lambda x: COLORS.find(x), reverse=True))
    return "r" + program

def _calculate_distance(program):
    map = _build_distance_map()
    distance = 0
    for i in range(len(program) - 1):
        instruction = program[i] + program[i + 1]
        distance += map[instruction]
    return distance


def _build_distance_map():
    result = {}
    for p1, c1 in enumerate(COLORS):
        for c2 in COLORS:
            p2 = (COLORS + COLORS).find(c2, p1 + 1)
            result[c1 + c2] = p2 - p1
    return result
