from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
import re

LOCATION_PATTERN = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
OFFSET_PATTERN = re.compile(r"([A-Z]+) is ([0-9+-]+),([0-9+-]+) from ([A-Z]+)")
BETWEEN_PATTERN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


@dataclass(frozen=True, eq=False)
class Equation:
    variables: list[str]
    coefficients: list[Fraction]
    value: int


class Matrix:

    def __init__(self, m, n):
        self._m, self._n = m, n
        self._rows = []
        for _ in range(m):
            self._rows.append([0 for _ in range(n)])

    def __iter__(self):
        for row in self._rows:
            yield row

    @property
    def m(self):
        return self._m

    @property
    def n(self):
        return self._n

    def set_value(self, r, c, val):
        self._rows[r][c] = val

    def get_value(self, r, c):
        return self._rows[r][c]

    def get_row(self, r):
        return list(self._rows[r])

    def multiply(self, r, m):
        """
        Multiply row `r` by number `m`.
        `m` may be either an integer or a fraction.
        `m` may not be zero.
        Converting fractions back to integers when possible cuts running time in half!
        """
        assert m != 0
        row = [v * m for v in self._rows[r]]
        self._rows[r] = self._normalize(row)

    def add(self, r1, m, r2):
        """
        Multiply row `r1` by `m` and add the result to row `r2`.
        Row `r1` is unchanged by this operation.
        `m` can be an integer or a fraction.
        `m` cannot be zero.
        """
        assert m != 0
        row = [v1 * m + v2 for v1, v2 in zip(self._rows[r1], self._rows[r2])]
        self._rows[r2] = self._normalize(row)

    def find_pivot(self, c):
        """
        Find a row where the value in col `c` is not zero and all values to the left are zero.
        """
        for i, row in enumerate(self._rows):
            if row[c] != 0 and all(v == 0 for v in row[:c]):
                return i
        return None

    def _normalize(self, row):
        """
        Convert any whole fractions in this row into integers.
        This actually cuts run time in half!
        """
        return [
            v.numerator if isinstance(v, Fraction) and v.is_integer() else v
            for v in row
        ]


def run(lines):
    x_equations, y_equations = extract_equations(lines)
    x = solve_for_X(x_equations)
    y = solve_for_X(y_equations)
    return f"{x},{y}"


def extract_equations(lines) -> tuple[list[Equation], list[Equation]]:
    """
    Extract the systems of equations from the input.
    Since the equations describe a point on a 2D grid, we keep the equations
    pertaining to x and y separate.
    """
    result_x, result_y = [], []
    for line in lines:
        if m := LOCATION_PATTERN.fullmatch(line):
            var = m.group(1)
            x, y = int(m.group(2)), int(m.group(3))
            result_x.append(Equation([var], [1], x))
            result_y.append(Equation([var], [1], y))
        elif m := OFFSET_PATTERN.fullmatch(line):
            var1, var2 = m.group(1), m.group(4)
            x, y = int(m.group(2)), int(m.group(3))
            result_x.append(Equation([var1, var2], [1, -1], x))
            result_y.append(Equation([var1, var2], [1, -1], y))
        elif m := BETWEEN_PATTERN.fullmatch(line):
            var1, var2, var3 = m.group(1), m.group(2), m.group(3)
            result_x.append(Equation([var1, var2, var3], [2, -1, -1], 0))
            result_y.append(Equation([var1, var2, var3], [2, -1, -1], 0))
        else:
            raise ValueError(f"Invalid line: {line}")
    return result_x, result_y


def solve_for_X(equations: list[Equation]):
    """
    Once you solve the matrix, we can find the solution for X
    by finding the single row in the matrix that has a 1 in the column
    that corresponds to X and zeroes in all other columns.
    """
    subset = filter_equations(equations)
    variables = {v for eq in subset for v in eq.variables}
    column_map = {v: i for i, v in enumerate(variables)}
    matrix = build_matrix(subset, column_map)
    solve_matrix(matrix)
    X_col = column_map["X"]
    solutions = [row for row in matrix if row[X_col] != 0]
    assert 1 == len(solutions)
    solution = solutions[0]
    assert sum(solution[:-1]) == 1 and set([0, 1]) == set(solution[:-1])
    return solution[-1]


def filter_equations(equations: list[Equation]):
    """
    Find equations that could be involved in calculating the value of X.
    Note that "X" is a location marked on the 2D map. Don't confuse this with
    (x, y) used to define a coordinate on that map.
    """
    result = set()
    queue = deque(["X"])
    already_queued = set(["X"])
    while queue:
        variable = queue.popleft()
        related_equations = [eq for eq in equations if variable in eq.variables]
        result.update(related_equations)
        related_variables = [v for eq in related_equations for v in eq.variables]
        for v in related_variables:
            if not v in already_queued:
                queue.append(v)
                already_queued.add(v)
    return result


def build_matrix(equations, column_map):
    """
    Load all the provided equations into the matrix
    putting their coefficients in the columns indicated by `column_map`.
    """
    result = Matrix(len(equations), len(column_map) + 1)
    for r, eq in enumerate(equations):
        for variable_name, coefficient in zip(eq.variables, eq.coefficients):
            c = column_map[variable_name]
            result.set_value(r, c, coefficient)
        result.set_value(r, -1, eq.value)
    return result


def solve_matrix(matrix: Matrix):
    """
    For each column in the matrix, find a pivot. 
    If a pivot exists, multiply it so its leading entry is 1. 
    Then use it with the add operation to zero out all other values in that column.
    """
    for c in range(matrix.n - 1):
        pivot = matrix.find_pivot(c)
        if pivot is not None:
            matrix.multiply(pivot, Fraction(1, matrix.get_value(pivot, c)))
            target_rows = [
                r for r, row in enumerate(matrix) if r != pivot and row[c] != 0
            ]
            for t in target_rows:
                matrix.add(pivot, -1 * matrix.get_value(t, c), t)
