import collections

puzzle = [line for line in open("inputs/02.txt").read().strip().split("\n")][0]

WAYPOINTS = "roygbv"


def calculate_distance(puzzle):
    total_distance = 0
    position = 0
    for target in puzzle:
        distance = 0
        if target == WAYPOINTS[position]:
            position += 1
            position %= len(WAYPOINTS)
            distance += 1
        while target != WAYPOINTS[position]:
            position += 1
            position %= len(WAYPOINTS)
            distance += 1
        total_distance += distance

    return total_distance


def find_longest_distance(puzzle):
    colors = collections.Counter(puzzle)
    max_waypoints = "r" + WAYPOINTS[1:][::-1]  # always starts with r
    return calculate_distance("".join(c * colors[c] for c in max_waypoints))


print(f"1: {calculate_distance(puzzle)}")
print(f"2: {find_longest_distance(puzzle)}")
