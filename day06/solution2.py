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
                grid[row][col] = determine_node(row, col, neighbor_map, grid)\
    # we got lucky here that rotating was enough
    # due the randomly selected corner-adjacent nodes, we could have
    # also needed a transformation along the diagonal
    for _ in range(4):
        grid = rotate_grid(grid)
        node_1 = find_coordinates(grid, 1)
        node_2 = find_coordinates(grid, 2)
        node_3 = find_coordinates(grid, 3)
        adj = subtract((47, 30), node_1)
        node_2_adj = add(node_2, adj)
        node_3_adj = add(node_3, adj)
        if node_2_adj == (29, 59) and node_3_adj == (56, 35):
            node_2026 = find_coordinates(grid, 2026)
            return add(node_2026, adj)
    raise ValueError("Solution not found")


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
    We can pick any of the four corners as a starting point.
    The corner will have two adjacent nodes.
    We find them and arbitrarily assign one to position (0, 1) and the other
    to position (1, 0).
    """
    full_grid_size = calculate_grid_size(len(edges))
    result = []
    for _ in range(full_grid_size):
        result.append([None for _ in range(full_grid_size)])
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
            if candidate != west_west and len(neighbor_map[candidate]) <= 3:
                return candidate
        raise ValueError(f"Unable to process {row} {col}")
    elif col == 0:
        north, north_north = grid[row - 1][col], grid[row - 2][col]
        for candidate in neighbor_map[north]:
            if candidate != north_north and len(neighbor_map[candidate]) <= 3:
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


def find_coordinates(grid, node):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == node:
                return row, col
    raise ValueError(f"Node not found: {node}")


def rotate_grid(grid):
    result = []
    for col in range(len(grid)):
        new_row = []
        for row in range(len(grid)):
            new_row.append(grid[row][col])
        result.append(list(reversed(new_row)))
    return result


def add(t1, t2):
    return tuple(x + y for x, y in zip(t1, t2))


def subtract(t1, t2):
    return tuple(x - y for x, y in zip(t1, t2))


def print_grid(grid):
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            value = grid[row][col]
            if value is None:
                print("   .", end=" ")
            else:
                print(f"{value:>4}", end=" ")
        print()
