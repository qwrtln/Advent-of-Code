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


print(f"1: {part_1(lights)}")
