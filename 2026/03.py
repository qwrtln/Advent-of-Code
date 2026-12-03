# Benchmark 1: CPython 3.14.10
#                    mean ±     σ    min …   max
#  Wall Time [ms]  453.0 ±  17.5  432.2 … 486.2
#  Memory [MiB]     12.1 ±   0.1   12.0 …  12.2
#
# Benchmark 2: pypy 3.12.15
#                    mean ±     σ    min …   max
#  Wall Time [ms]  139.8 ±  12.9  122.7 … 180.2
#  Memory [MiB]     49.9 ±   0.1   49.8 …  50.1
#
import itertools

puzzle = [line for line in open("inputs/03.txt").read().strip().split("\n")]


TREES = set()

for y, line in enumerate(puzzle):
    for x, point in enumerate(line):
        if puzzle[y][x] == "#":
            p = (y, x)
            TREES.add(p)


def in_trees(points):
    for p in points:
        if p not in TREES:
            return False
    return True


def find_any_square_points(p1, p2):
    y_1, x_1 = p1
    y_2, x_2 = p2
    y_d = y_2 - y_1
    x_d = x_2 - x_1
    return ((y_1 - x_d, x_1 + y_d), (y_2 - x_d, x_2 + y_d)), (
        (y_1 + x_d, x_1 - y_d),
        (y_2 + x_d, x_2 - y_d),
    )


def find_all_squares(trees):
    squares = 0
    proper_squares = 0
    for (y_1, x_1), (y_2, x_2) in itertools.combinations(trees, r=2):
        for neis in find_any_square_points((y_1, x_1), (y_2, x_2)):
            if in_trees(neis):
                if x_1 == x_2 or y_1 == y_2:
                    proper_squares += 1
                squares += 1
    return proper_squares // 4, squares // 4


part_1, part_2 = find_all_squares(TREES)
print(f"1: {part_1}")
print(f"2: {part_2}")
