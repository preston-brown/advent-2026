from __future__ import annotations

from dataclasses import dataclass
import re

from sympy import Eq, linsolve, parse_expr, solve, Symbol, symbols

LOCATION_PATTERN = re.compile(r"([A-Z]+) is at ([0-9]+),([0-9]+)")
OFFSET_PATTERN = re.compile(r"([A-Z]+) is ([0-9+-]+),([0-9+-]+) from ([A-Z]+)")
BETWEEN_PATTERN = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


@dataclass(frozen=True)
class Equation:
    variables: list[str]
    coefficients: list[int]
    value: int


def run(lines):
    x_equations, y_equations = extract_equations(lines)
    x = solve_for_X(x_equations)
    y = solve_for_X(y_equations)
    return f"{x},{y}"


def extract_equations(lines) -> tuple[list[Equation], list[Equation]]:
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


def solve_for_X(equations: list[Equation]) -> int:
    equations = convert_to_sympy_equations(equations)
    sol = solve(equations)
    return sol[Symbol('X')]


def convert_to_sympy_equations(equations: list[Equation]):
    result = []
    variables = set()
    for eq in equations:
        variables.update(eq.variables)
    symbols = {name: Symbol(name) for name in variables}
    for eq in equations:
        terms = [f"({c} * {v})" for c, v in zip(eq.coefficients, eq.variables)]
        left = " + ".join(terms)
        result.append(Eq(parse_expr(left, local_dict=symbols), eq.value))
    return result
