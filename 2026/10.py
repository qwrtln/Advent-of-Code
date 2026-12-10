import collections
import queue

puzzle = [line for line in open("inputs/10.txt").read().strip().split("\n")]


def parse_regions(puzzle):
    regions = []
    r = []
    for l in puzzle:
        if l == "":
            regions.append(r)
            r = []
            continue
        r.append(l)
    regions.append(r)

    return regions


def find_robots(region):
    robots = []
    for y in range(len(region)):
        for x in range(len(region[0])):
            if region[y][x] == "@":
                robots.append((y, x))
    return robots


def get_neighbors(position):
    y, x = position
    return [(y, x - 1), (y - 1, x), (y, x + 1), (y + 1, x)]


def find_shelter_path(robot, region):
    q = queue.Queue()
    q.put((robot, ""))
    visited = set()
    while q.qsize() > 0:
        position, path = q.get()
        visited.add(position)
        for d in "UDLR":
            nei = move(d, position)
            y, x = nei
            if region[y][x] == "S":
                return path + d
            elif region[y][x] == "." and nei not in visited:
                q.put((nei, path + d))
    return ""


def move(direction, robots):
    y, x = robots
    match direction:
        case "U":
            return (y - 1, x)  # for (y, x) in robots]
        case "D":
            return (y + 1, x)  # for (y, x) in robots]
        case "L":
            return (y, x - 1)  # for (y, x) in robots]
        case "R":
            return (y, x + 1)  # for (y, x) in robots]
        case _:
            raise RuntimeError("wtf")


def all_sheltered(robots, region):
    for y, x in robots:
        if region[y][x] != "S":
            return False
    return True


def print_region(region, robots):
    lines = []
    for y in range(len(region)):
        line = ""
        for x in range(len(region[0])):
            if (y, x) in robots:
                line += "@"
            elif region[y][x] == "@":
                line += "."
            else:
                line += region[y][x]
        lines.append(line)
    for l in lines:
        print(l)


def find_broadcast_steps(robots, region):
    q = queue.Queue()
    q.put((tuple(robots), ""))
    visited = set()
    while q.qsize() > 0:
        positions, path = q.get()
        visited.add(positions)
        for d in "UDLR":
            new_positions = []
            for i, old_position in enumerate(positions, start=1):
                new_position = move(d, old_position)
                y, x = new_position
                if region[y][x] == "#":
                    new_positions.append(old_position)
                else:
                    new_positions.append(new_position)
            if all_sheltered(new_positions, region):
                return path + d
            putting = tuple(new_positions)
            if putting not in visited:
                q.put((putting, path + d))
    return ""


def part1(regions):
    result = 1
    robot_path_map = collections.defaultdict(dict)
    for i, r in enumerate(regions):
        robots = find_robots(r)
        steps = 0
        for robot in robots:
            path = find_shelter_path(robot, r)
            steps += len(path)
            robot_path_map[i][robot] = path
        result *= steps
    return result, robot_path_map


def part2(regions):
    target = len(regions)
    result = 1
    i = 1
    for r in regions:
        path = find_broadcast_steps(find_robots(r), r)
        print(path)
        result *= len(path)
        print(f"Region {i}/{target} done")
        i += 1
    return result


regions = parse_regions(puzzle)
result_1, robot_path_map = part1(regions)

print(f"1: {result_1}")
#
# for region, path_map in robot_path_map.items():
#     print(f"Region {region}:")
#     for robot, path in path_map.items():
#         print(f"  {robot=}")
#         print(f"  {path} - {len(path)}")
# print(f"2: {part2(regions)}")
