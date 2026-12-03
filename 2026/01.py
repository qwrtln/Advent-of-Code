import collections
import math

puzzle = [line for line in open("inputs/01.txt").read().strip().split("\n")]
counts = collections.Counter([int(l.strip()) for l in puzzle]).most_common()
ITEMS = 3


def find_common(counts: list[tuple[int, int]], items: int, most: bool = True) -> int:
    subarray = counts[-items:] if most else counts[:items]
    return math.prod(c[0] for c in subarray)


print(f"1: {find_common(counts, ITEMS)}")
print(f"2: {find_common(counts, ITEMS, False)}")
