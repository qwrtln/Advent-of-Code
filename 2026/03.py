import collections
import itertools
import operator

puzzle = [line for line in open("inputs/03.txt").read().strip().split("\n")]


HEIGHT = len(puzzle)
WIDTH = len(puzzle[0])
TREES = set()
COL_MAPPING = collections.defaultdict(set)

for y, line in enumerate(puzzle):
    for x, point in enumerate(line):
        if puzzle[y][x] == "#":
            p = (y, x)
            TREES.add(p)
            COL_MAPPING[x].add(p)


def find_proper_square_points(p1, p2):
    y_1, x_1 = p1
    y_2, x_2 = p2
    if x_1 != x_2 and y_1 != y_2:
        assert False, "impossible"
    if x_1 == x_2:
        y_d = abs(y_2 - y_1)
        yield (y_1, x_1 + y_d), (y_2, x_2 + y_d)
        yield (y_1, x_1 - y_d), (y_2, x_2 - y_d)
    else:
        assert False, "impossible"


def in_range(points):
    for y, x in points:
        if not (0 <= y < HEIGHT and 0 <= x < WIDTH):
            return False
    return True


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
    if (y_d > 0 and x_d > 0) or (y_d < 0 and x_d < 0):
        y_d = abs(y_d)
        x_d = abs(x_d)
        yield (y_1 - x_d, x_1 + y_d), (y_2 - x_d, x_2 + y_d)
        yield (y_1 + x_d, x_1 - y_d), (y_2 + x_d, x_2 - y_d)
    else:
        y_d = abs(y_d)
        x_d = abs(x_d)
        yield (y_1 + x_d, x_1 + y_d), (y_2 + x_d, x_2 + y_d)
        yield (y_1 - x_d, x_1 - y_d), (y_2 - x_d, x_2 - y_d)


def print_square(points):
    for y in range(HEIGHT):
        line = ""
        for x in range(WIDTH):
            if (y, x) in points:
                line += "#"
            else:
                line += "."
        print(line)


def find_proper_squares(trees):
    squares = set()
    for t in trees:
        y, x = t
        col_neis = [n for n in COL_MAPPING[x] if n != t]
        for n in col_neis:
            for p1, p2 in find_proper_square_points(t, n):
                if in_range((p1, p2)) and in_trees((p1, p2)):
                    square = [t, n, p1, p2]
                    square.sort(key=operator.itemgetter(0, 1))
                    squares.add(tuple(square))
    return len(squares)


def find_all_squares(trees):
    squares = set()
    for points in itertools.combinations(trees, r=2):
        for neis in find_any_square_points(*points):
            if in_range(neis) and in_trees(neis):
                square = [*points, *neis]
                square.sort(key=operator.itemgetter(0, 1))
                squares.add(tuple(square))
    return len(squares)


print(f"1: {find_proper_squares(TREES)}")
print(f"2: {find_all_squares(TREES)}")
