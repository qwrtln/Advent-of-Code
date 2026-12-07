"""
Benchmark 1: CPython 3.15.2
                mean     ±       σ          min     …     max
  Wall Time    236.9 ms  ±    19.5 ms     218.2 ms  …   275.9 ms
  Memory        73.7 MiB ±     0.1 MiB     73.6 MiB …    73.9 MiB

Benchmark 2: pypy 3.12.15
                mean     ±       σ          min     …     max
  Wall Time    1.663 s   ±   0.080 s      1.528 s   …   1.759 s
  Memory       154.7 MiB ±     2.3 MiB    152.9 MiB …   159.2 MiB

"""

import functools

import z3

puzzle = [line for line in open("inputs/07.txt").read().strip().split("\n")]


@functools.lru_cache(maxsize=1)
def z3_variables():
    return {}


def ensure_z3_variable(key):
    if key not in z3_variables():
        x = z3.Real(f"{key}x")
        y = z3.Real(f"{key}y")
        z3_variables()[key] = (x, y)
    return z3_variables()[key]


def parse_equations(puzzle):
    solver = z3.Solver()

    for l in puzzle:
        if "is at" in l:
            point, coords = l.split(" is at ")
            x, y = coords.split(",")
            z3x, z3y = ensure_z3_variable(point)
            solver.add(z3x == int(x), z3y == int(y))
        elif "from" in l:
            split = l.split()
            left = split[0]
            x, y = split[2].split(",")
            right = split[-1]
            rx, ry = ensure_z3_variable(left)
            lx, ly = ensure_z3_variable(right)
            solver.add(rx == lx + int(x), ry == ly + int(y))
        elif "between" in l:
            split = l.split()
            p1 = split[-1]
            p2 = split[-3]
            point = split[0]
            x, y = ensure_z3_variable(point)
            x1, y1 = ensure_z3_variable(p1)
            x2, y2 = ensure_z3_variable(p2)
            solver.add(x == (x1 + x2) / 2, y == (y1 + y2) / 2)
    solver.check()
    return solver.model()


model = parse_equations(puzzle)

x, y = z3_variables()["SHOVEL"]
print(f"1: {model[x]},{model[y]}")

x, y = z3_variables()["X"]
print(f"2: {model[x]},{model[y]}")
