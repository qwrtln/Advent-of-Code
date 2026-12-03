import collections
import itertools
import operator

puzzle = [line for line in open("inputs/03.txt").read().strip().split("\n")]


HEIGHT = len(puzzle)
WIDTH = len(puzzle[0])
TREES = set()
ROW_MAPPING = collections.defaultdict(set)
COL_MAPPING = collections.defaultdict(set)

for y, line in enumerate(puzzle):
    for x, point in enumerate(line):
        if puzzle[y][x] == "#":
            p = (y, x)
            TREES.add(p)
            ROW_MAPPING[y].add(p)
            COL_MAPPING[x].add(p)


def find_proper_square_points(p1, p2):
    y_1, x_1 = p1
    y_2, x_2 = p2
    if x_1 != x_2 and y_1 != y_2:
        assert False, "impossible"
    if x_1 == x_2:
        y_d = abs(y_2 - y_1)
        if x_1 + y_d < WIDTH and x_2 + y_d < WIDTH:
            yield (y_1, x_1 + y_d), (y_2, x_2 + y_d)
        if x_1 - y_d >= 0 and x_2 - y_d >= 0:
            yield (y_1, x_1 - y_d), (y_2, x_2 - y_d)
    else:
        assert False, "impossible"


def in_range(points):
    for y, x in points:
        return 0 <= y < HEIGHT and 0 <= x < WIDTH


def find_any_square_points(p1, p2):
    y_1, x_1 = p1
    y_2, x_2 = p2
    y_d = abs(y_2 - y_1)
    x_d = abs(x_2 - x_1)
    if (0 <= y_1 - x_d and 0 <= x_1 - y_d) and (0 <= y_2 - x_d and 0 <= x_2 - y_d):
        yield (y_1 - x_d, x_1 - y_d), (y_2 - x_d, x_2 - y_d)
    if (y_1 + x_d < HEIGHT and x_1 + x_d < WIDTH) and (
        y_2 + x_d < HEIGHT and x_2 + y_d < WIDTH
    ):
        yield (y_1 + x_d, x_1 + y_d), (y_2 + x_d, x_2 + y_d)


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
        row_neis = [n for n in ROW_MAPPING[y] if n != t]
        for n in col_neis:
            for p1, p2 in find_proper_square_points(t, n):
                if p1 in trees and p2 in trees:
                    square = [t, n, p1, p2]
                    square.sort(key=operator.itemgetter(0, 1))
                    squares.add(tuple(square))
    return len(squares)


def find_all_squares(trees):
    squares = set()
    for p1, p2 in itertools.pairwise(trees):
        for n1, n2 in find_any_square_points(p1, p2):
            if n1 in trees and n2 in trees:
                print("CODE SQUARE, I REPEAT, CODE SQUARE")
                square = [p1, p2, n1, n2]
                print_square(square)
                square.sort(key=operator.itemgetter(0, 1))
                squares.add(tuple(square))
    return len(squares)


print(f"1: {find_proper_squares(TREES)}")
# print(f"2: {find_all_squares(TREES)}")
