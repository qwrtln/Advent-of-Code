"""
Benchmark 1: CPython 3.15.2
                mean     ±       σ          min     …     max
  Wall Time     55.0 ms  ±     3.6 ms      51.0 ms  …    71.6 ms
  Memory        23.2 MiB ±     0.2 MiB     22.7 MiB …    23.6 MiB

Benchmark 2: pypy 3.12.15
                mean     ±       σ          min     …     max
  Wall Time    193.5 ms  ±     7.9 ms     185.2 ms  …   215.0 ms
  Memory        70.6 MiB ±     0.2 MiB     70.1 MiB …    70.8 MiB

"""

import collections
import queue

puzzle = [line for line in open("inputs/06.txt").read().strip().split("\n")]

lights = collections.defaultdict(list)


for l in puzzle:
    source, dest = l.split("-")
    for d in dest.split(","):
        s = int(source)
        d = int(d)
        lights[s].append(d)
        lights[d].append(s)


def part_1(graph):
    def find_edge_lines(graph):
        def find_two_lines(graph, start):
            q = queue.Queue()
            q.put([start])
            edges = []
            while q.qsize() > 0:
                path = q.get()
                for n in graph[path[-1]]:
                    if n not in path:
                        if len(lights[n]) == 2:
                            result = path + [n]
                            edges.append(result)
                        elif len(lights[n]) == 3:
                            q.put(path + [n])
            return edges

        corners = {
            l: neighbors for l, neighbors in lights.items() if len(neighbors) == 2
        }
        first_corner = list(corners.keys())[0]
        return find_two_lines(graph, first_corner)

    def find_central_point(graph, edge_lines, target_distance):
        distance_map = collections.defaultdict(
            lambda: collections.defaultdict(lambda: 0)
        )
        for line in edge_lines:
            for node in line:
                distance_map[node][tuple(line)] = 0

        for line in edge_lines:
            current_edge = tuple(line)
            current_line = line[1:-1]
            distance = 1
            while distance <= target_distance:
                new_line = []
                for node in current_line:
                    for nei in graph[node]:
                        if (
                            len(graph[nei]) == 4
                            and current_edge not in distance_map[nei]
                        ):
                            distance_map[nei][current_edge] = distance
                            new_line.append(nei)
                            if len(distance_map[nei]) == 2 and all(
                                v == target_distance for v in distance_map[nei].values()
                            ):
                                return nei
                            break
                distance += 1
                current_line = new_line

    edge_lines = find_edge_lines(lights)
    target_distance = len(edge_lines[0]) // 2
    return find_central_point(graph, edge_lines, target_distance)


def part_2(graph):
    target = 2026
    coords1 = (47, 30)
    coords2 = (29, 59)
    coords3 = (56, 35)

    def shortest_distance(start, end):
        q = queue.Queue()
        q.put((start, 0))
        visited = set()
        while q.qsize() > 0:
            node, distance = q.get()
            for nei in graph[node]:
                if nei == end:
                    return distance + 1
                if nei not in visited:
                    visited.add(nei)
                    q.put((nei, distance + 1))
        return 0

    def find_candidates(coords, start, end):
        d = shortest_distance(start, end)
        candidates = []
        for i in range(d + 1):
            candidates.append((coords[0] + i, coords[1] + (d - i)))
            candidates.append((coords[0] - i, coords[1] + (d - i)))
            candidates.append((coords[0] + i, coords[1] - (d - i)))
            candidates.append((coords[0] - i, coords[1] - (d - i)))
        return set(candidates)

    c1 = find_candidates(coords1, 1, target)
    c2 = find_candidates(coords2, 2, target)
    c3 = find_candidates(coords3, 3, target)

    candidates = c1 & c2 & c3

    for node in graph:
        c1 = find_candidates(coords1, 1, node)
        c2 = find_candidates(coords2, 2, node)
        c3 = find_candidates(coords3, 3, node)
        possible_coords = c1 & c2 & c3
        if len(possible_coords) == 1:
            new_coords = list(possible_coords)[0]
            c = find_candidates(new_coords, node, target)
            narrower = c & candidates
            if len(narrower) == 1:
                x, y = list(narrower)[0]
                return f"{x},{y}"
            if len(narrower) > 0 and len(narrower) < len(candidates):
                candidates = narrower


print(f"1: {part_1(lights)}")
print(f"2: {part_2(lights)}")
