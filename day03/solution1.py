from __future__ import annotations

from collections import namedtuple

Tree = namedtuple("Tree", ["row", "col"])


class Forest:

    def __init__(self):
        self._trees: list[Tree] = []

    def add_tree(self, row, col):
        self._trees.append(Tree(row, col))

    def get_trees(self):
        return list(self._trees)

    def get_trees_to_east(self, row, col):
        return [t for t in self._trees if t.row == row and t.col > col]

    def get_trees_to_south(self, row, col):
        return [t for t in self._trees if t.row > row and t.col == col]

    def tree_exists(self, row, col):
        for t in self._trees:
            if t.row == row and t.col == col:
                return True
        return False


def run(lines):
    forest = get_forest(lines)
    return count_squares(forest)


def get_forest(lines) -> Forest:
    result = Forest()
    for row, line in enumerate(lines):
        for col, char in enumerate(list(line)):
            if char == "#":
                result.add_tree(row, col)
    return result


def count_squares(forest: Forest):
    result = 0
    for nw in forest.get_trees():
        for ne in forest.get_trees_to_east(nw.row, nw.col):
            dx = ne.col - nw.col
            if forest.tree_exists(nw.row + dx, nw.col) and forest.tree_exists(
                nw.row + dx, ne.col
            ):
                result += 1
    return result
