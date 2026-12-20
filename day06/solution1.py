from __future__ import annotations

from collections import defaultdict, deque
import re

LINE_PATTERN = re.compile(r"([0-9]+)\-([0-9,]+)")


def run(lines):
    edges = extract_edges(lines)
    neighbor_map = build_neighbor_map(edges)
    grid = init_grid(edges, neighbor_map)
    for row in range(len(grid)):
        for col in range(len(grid)):
            if grid[row][col] is None:
                grid[row][col] = determine_node(row, col, neighbor_map, grid)
    return grid[-1][-1]


def extract_edges(lines) -> list[tuple[int, int]]:
    result = []
    for line in lines:
        m = LINE_PATTERN.fullmatch(line)
        node, neighbors = int(m.group(1)), [int(x) for x in m.group(2).split(",")]
        for neighbor in neighbors:
            result.append((node, neighbor))
    return result


def build_neighbor_map(edges) -> dict[int, set[int]]:
    """
    Use the edges to construct a dict that shows each node's neighbors.
    """
    result = defaultdict(set)
    for edge in edges:
        result[edge[0]].add(edge[1])
        result[edge[1]].add(edge[0])
    return result


def calculate_grid_size(edge_count) -> int:
    """
    Given the number of edges, you can determine the dimensions of a
    fully connected square graph.
    A fully connected square graph of size n contains (n * 2) nodes and
    has 2 * n * (n - 1) edges.
    """
    n = 1
    while True:
        product = 2 * n * (n - 1)
        if product == edge_count:
            return n
        if product > edge_count:
            raise ValueError(f"No solution found: {edge_count}")
        n += 1


def init_grid(edges, neighbor_map):
    """
    Initialize a grid we can fill in to find the solution.
    Grid can be smaller than the size of the actual grid of lights.
    We can pick any of the four corners as a starting point.
    The corner will have two adjacent nodes.
    We find them and arbitrarily assign one to position (0, 1) and the other
    to position (1, 0).
    """
    full_grid_size = calculate_grid_size(len(edges))
    small_grid_size = full_grid_size // 2 + 1
    result = []
    for _ in range(small_grid_size):
        result.append([None for _ in range(small_grid_size)])
    corner = [k for k, v in neighbor_map.items() if len(v) == 2][0]
    result[0][0] = corner
    neighbors = list(neighbor_map[corner])
    result[0][1] = neighbors[0]
    result[1][0] = neighbors[1]
    return result


def determine_node(row, col, neighbor_map, grid) -> int:
    """
    Determine the node that belongs in position (row, col)
    using the values already in the grid and the provided neighbor mapping.
    """
    if row == 0:
        west, west_west = grid[row][col - 1], grid[row][col - 2]
        for candidate in neighbor_map[west]:
            if candidate != west_west and len(neighbor_map[candidate]) == 3:
                return candidate
        raise ValueError(f"Unable to process {row} {col}")
    elif col == 0:
        north, north_north = grid[row - 1][col], grid[row - 2][col]
        for candidate in neighbor_map[north]:
            if candidate != north_north and len(neighbor_map[candidate]) == 3:
                return candidate
        raise ValueError(f"Unable to process {row} {col}")
    elif row > 0 and col > 0:
        north, west = grid[row - 1][col], grid[row][col - 1]
        northwest = grid[row - 1][col - 1]
        candidates = neighbor_map[north] & neighbor_map[west]
        for candidate in candidates:
            if candidate != northwest:
                return candidate
        raise ValueError(f"Unable to process {row} {col}")
    else:
        raise ValueError(f"Invalid row/col: {row} {col}")


def print_grid(grid):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            value = grid[row][col]
            if value is None:
                print("   .", end=" ")
            else:
                print(f"{value:>4}", end=" ")
        print()
