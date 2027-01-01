from __future__ import annotations

from enum import Enum


class Direction(Enum):
    NORTH = 1
    SOUTH = 2
    EAST = 3
    WEST = 4

    @property
    def offset(self):
        if self == Direction.NORTH:
            return -1, 0
        elif self == Direction.SOUTH:
            return 1, 0
        elif self == Direction.EAST:
            return 0, 1
        elif self == Direction.WEST:
            return 0, -1
        else:
            raise ValueError(f"Unexpected value: {self}")

    def flip(self):
        return {
            Direction.NORTH: Direction.SOUTH,
            Direction.SOUTH: Direction.NORTH,
            Direction.EAST: Direction.WEST,
            Direction.WEST: Direction.EAST,
        }[self]


ACCESS_POINTS = {
    '|': {Direction.NORTH, Direction.SOUTH},
    '-': {Direction.EAST, Direction.WEST},
    'F': {Direction.EAST, Direction.SOUTH},
    '7': {Direction.WEST, Direction.SOUTH},
    'L': {Direction.NORTH, Direction.EAST},
    'J': {Direction.NORTH, Direction.WEST},
}


PRINT_TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}


class Grid:

    def __init__(self, r, c):
        self._rows = []
        for _ in range(r):
            self._rows.append([None for _ in range(c)])

    def __iter__(self):
        return iter(self._rows)

    def get(self, r: int, c: int):
        """
        Gets an item from the grid. 
        Returns None for indexes not within the grid. 
        """
        if r < 0 or c < 0:
            return None
        try:
            return self._rows[r][c]
        except IndexError:
            return None

    def put(self, r: int, c: int, v: str):
        assert r >= 0 and c >= 0
        self._rows[r][c] = v

    def get_neighbor(self, r: int, c: int, d: Direction):
        return self.get(r + d.offset[0], c + d.offset[1])


def run(lines):
    grid = init_grid(lines)
    resolve_traces(grid)
    return calculate_print_time(grid)


def init_grid(lines):
    r = len(lines)
    c = len(lines[0])
    result = Grid(r, c)
    for r, line in enumerate(lines):
        for c, char in enumerate(list(line)):
            result.put(r, c, char)
    return result


def resolve_traces(grid: Grid):
    """
    Replaces damaged traces with undamaged traces until no more replacements are possible.
    """
    changed = True
    while changed:
        changed = False
        damaged_traces = search_grid(grid, '.')
        for r, c in damaged_traces:
            new_value = resolve_trace(r, c, grid)
            if new_value is not None:
                changed = True
                grid.put(r, c, new_value)


def search_grid(grid, v):
    """
    Finds the coordinates of all cells in the grid with value `v`.
    """
    result = set()
    for r, row in enumerate(grid):
        for c, char in enumerate(row):
            if char == v:
                result.add((r, c))
    return result


def resolve_trace(r: int, c: int, grid: Grid):
    """
    Determines which trace, if any, can replace the damaged trace located at (r, c).
    """
    all_candidates, undamaged_candidates = set(), set()
    for d in Direction:
        neighbor = grid.get_neighbor(r, c, d)
        if neighbor is not None:
            if neighbor in ACCESS_POINTS and d.flip() in ACCESS_POINTS[neighbor]:
                undamaged_candidates.add(d)
                all_candidates.add(d)
            elif neighbor == '.':
                all_candidates.add(d)
    if len(undamaged_candidates) == 2:
        candidates = undamaged_candidates
    elif len(all_candidates) == 2:
        candidates = all_candidates
    else:
        candidates = None
    if candidates:
        for k, v in ACCESS_POINTS.items():
            if v == candidates:
                return k
        raise ValueError("Why didn't we find a match")
    else:
        return None


def calculate_print_time(grid: Grid):
    result = 0
    for r, row in enumerate(grid):
        for c, char in enumerate(row):
            pt = PRINT_TIMES.get(char, 0)
            result += (pt * (1 + r + (c * 1000)))
    return result
