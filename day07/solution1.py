from __future__ import annotations

from collections import namedtuple
import re

Exact = namedtuple("Exact", ["x", "y"])
Offset = namedtuple("Offset", ["start", "dx", "dy"])
Between = namedtuple("Between", ["start", "end"])

LOCATION_PATTERN = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
OFFSET_PATTERN = re.compile(r"([A-Z]+) is ([0-9+-]+),([0-9+-]+) from ([A-Z]+)")
BETWEEN_PATTERN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def run(lines):
    rules = extract_rules(lines)
    x, y = evaluate("SHOVEL", rules)
    return f"{x},{y}"

def extract_rules(lines):
    result = {}
    for line in lines:
        if m := LOCATION_PATTERN.fullmatch(line):
            result[m.group(1)] = Exact(int(m.group(2)), int(m.group(3)))
        elif m := OFFSET_PATTERN.fullmatch(line):
            result[m.group(1)] = Offset(m.group(4), int(m.group(2)), int(m.group(3)))
        elif m := BETWEEN_PATTERN.fullmatch(line):
            result[m.group(1)] = Between(m.group(2), m.group(3))
        else:
            raise ValueError(f"Invalid line: {line}")
    return result


def evaluate(id: str, rules: dict) -> tuple[int, int]:
    rule = rules[id]
    if isinstance(rule, Exact):
        return rule.x, rule.y
    elif isinstance(rule, Offset):
        start = evaluate(rule.start, rules)
        return start[0] + rule.dx, start[1] + rule.dy
    elif isinstance(rule, Between):
        start = evaluate(rule.start, rules)
        end = evaluate(rule.end, rules)
        dx, dy = (start[0] - end[0]) // 2, (start[1] - end[1]) // 2
        return end[0] + dx, end[1] + dy
    else:
        raise ValueError(f"Unexpected rule {rule}")
