import itertools
import math
import queue

puzzle = [line for line in open("inputs/09.txt").read().strip().split("\n")]

chars = {
    ".": "▿",
    "7": "┐",
    "L": "└",
    "F": "┌",
    "J": "┘",
    "-": "─",
    "|": "│",
    "#": "𜱃",
}


def get_neighbors(y, x):
    return {"L": (y, x - 1), "U": (y - 1, x), "R": (y, x + 1), "D": (y + 1, x)}


def cell_state(puzzle, y, x, direction):
    match direction:
        case "U":
            if puzzle[y][x] in "┐│┌":
                return "open"
            elif puzzle[y][x] in "𜱃┘└─":
                return "blocked"
            return "?"
        case "D":
            if puzzle[y][x] in "┘│└":
                return "open"
            elif puzzle[y][x] in "𜱃┐│┌─":
                return "blocked"
            return "?"
        case "L":
            if puzzle[y][x] in "└─┌":
                return "open"
            elif puzzle[y][x] in "𜱃┘│┐":
                return "blocked"
            return "?"
        case "R":
            if puzzle[y][x] in "┘─┐":
                return "open"
            elif puzzle[y][x] in "𜱃└│┌":
                return "blocked"
            return "?"


def handle_cell(puzzle, y, x):
    neis = get_neighbors(y, x)
    if (
        cell_state(puzzle, *neis["U"], "U") == "blocked"
        and cell_state(puzzle, *neis["L"], "L") == "blocked"
        and cell_state(puzzle, *neis["D"], "D") in ("open", "?")
        and cell_state(puzzle, *neis["R"], "R") in ("open", "?")
    ) or (
        cell_state(puzzle, *neis["U"], "U") in ("blocked", "?")
        and cell_state(puzzle, *neis["L"], "L") in ("blocked", "?")
        and cell_state(puzzle, *neis["D"], "D") == "open"
        and cell_state(puzzle, *neis["R"], "R") == "open"
    ):
        return "┌"
    if (
        cell_state(puzzle, *neis["U"], "U") == "blocked"
        and cell_state(puzzle, *neis["R"], "R") == "blocked"
        and cell_state(puzzle, *neis["D"], "D") in ("open", "?")
        and cell_state(puzzle, *neis["L"], "L") in ("open", "?")
    ) or (
        cell_state(puzzle, *neis["U"], "U") in ("blocked", "?")
        and cell_state(puzzle, *neis["R"], "R") in ("blocked", "?")
        and cell_state(puzzle, *neis["D"], "D") == "open"
        and cell_state(puzzle, *neis["L"], "L") == "open"
    ):
        return "┐"
    if (
        cell_state(puzzle, *neis["D"], "D") == "blocked"
        and cell_state(puzzle, *neis["R"], "R") == "blocked"
        and cell_state(puzzle, *neis["U"], "U") in ("open", "?")
        and cell_state(puzzle, *neis["L"], "L") in ("open", "?")
    ) or (
        cell_state(puzzle, *neis["D"], "D") in ("blocked", "?")
        and cell_state(puzzle, *neis["R"], "R") in ("blocked", "?")
        and cell_state(puzzle, *neis["U"], "U") == "open"
        and cell_state(puzzle, *neis["L"], "L") == "open"
    ):
        return "┘"
    if (
        cell_state(puzzle, *neis["D"], "D") == "blocked"
        and cell_state(puzzle, *neis["L"], "L") == "blocked"
        and cell_state(puzzle, *neis["U"], "U") in ("open", "?")
        and cell_state(puzzle, *neis["R"], "R") in ("open", "?")
    ) or (
        cell_state(puzzle, *neis["D"], "D") in ("blocked", "?")
        and cell_state(puzzle, *neis["L"], "L") in ("blocked", "?")
        and cell_state(puzzle, *neis["U"], "U") == "open"
        and cell_state(puzzle, *neis["R"], "R") == "open"
    ):
        return "└"
    if (
        cell_state(puzzle, *neis["R"], "R") == "open"
        and cell_state(puzzle, *neis["L"], "L") == "open"
    ) or (
        cell_state(puzzle, *neis["U"], "U") == "blocked"
        and cell_state(puzzle, *neis["D"], "D") == "blocked"
        and cell_state(puzzle, *neis["R"], "R") in ("open", "?")
        and cell_state(puzzle, *neis["L"], "L") in ("open", "?")
    ):
        return "─"
    if (
        cell_state(puzzle, *neis["U"], "U") == "open"
        and cell_state(puzzle, *neis["D"], "D") == "open"
    ) or (
        cell_state(puzzle, *neis["R"], "R") == "blocked"
        and cell_state(puzzle, *neis["L"], "L") == "blocked"
        and cell_state(puzzle, *neis["U"], "U") in ("open", "?")
        and cell_state(puzzle, *neis["D"], "D") in ("open", "?")
    ):
        return "│"


def fix_board(puzzle, debug=False):
    border = "𜱃" * (len(puzzle[0]) + 2)
    fixed_puzzle = [border]

    for line in puzzle:
        new_line = line
        for k, v in chars.items():
            new_line = new_line.replace(k, v)
        fixed_puzzle.append(f"𜱃{new_line}𜱃")
    fixed_puzzle.append(border)

    iterated_puzzle = fixed_puzzle
    changes = float("inf")
    i = 1
    while changes > 0:
        if debug:
            print(f"Run {i}")
            i += 1
        changes = 0
        new_puzzle = [border]
        for y in range(1, len(iterated_puzzle) - 1):
            line = "𜱃"
            for x in range(1, len(iterated_puzzle[0]) - 1):
                # print(f"Handling {y=} {x=}")
                if iterated_puzzle[y][x] == "▿":
                    if new_element := handle_cell(iterated_puzzle, y, x):
                        line += new_element
                        if debug:
                            print(
                                f"{y} {x} was {iterated_puzzle[y][x]} and is {new_element}"
                            )
                        changes += 1
                    else:
                        line += iterated_puzzle[y][x]
                else:
                    line += iterated_puzzle[y][x]
            line += "𜱃"
            new_puzzle.append(line)
        new_puzzle.append(border)
        iterated_puzzle = new_puzzle
        if debug:
            print(f"Finished with {changes} changes")
            for l in iterated_puzzle:
                print(l)
            input()
    return iterated_puzzle


def calculate_cost(board):
    costs = {
        "│": 2,
        "─": 3,
        "┌": 5,
        "┐": 7,
        "└": 11,
        "┘": 13,
    }
    cost = 0
    for y in range(1, len(board) - 1):
        for x in range(1, len(board[0]) - 1):
            part = board[y][x]
            if part in costs:
                print_factor = y + 1000 * (x - 1)
                cost += costs[part] * print_factor
    return cost


def possible_hole_fills(hole, board):
    y, x = hole
    neis = get_neighbors(y, x)
    if cell_state(board, *neis["U"], "U") == "open":
        if cell_state(board, *neis["D"], "D") == "blocked":
            return ("┘", "└")
        if cell_state(board, *neis["R"], "R") == "blocked":
            return ("┘", "│")
        if cell_state(board, *neis["L"], "L") == "blocked":
            return ("└", "│")
        return ("┘", "└", "│")
    if cell_state(board, *neis["D"], "D") == "open":
        if cell_state(board, *neis["U"], "U") == "blocked":
            return ("┐", "┌")
        if cell_state(board, *neis["R"], "R") == "blocked":
            return ("┐", "│")
        if cell_state(board, *neis["L"], "L") == "blocked":
            return ("┌", "│")
        return ("┐", "┌", "│")
    if cell_state(board, *neis["L"], "L") == "open":
        if cell_state(board, *neis["R"], "R") == "blocked":
            return ("┐", "┘")
        if cell_state(board, *neis["U"], "U") == "blocked":
            return ("┐", "─")
        if cell_state(board, *neis["D"], "D") == "blocked":
            return ("┘", "─")
        return ("┐", "┘", "─")
    if cell_state(board, *neis["R"], "R") == "open":
        if cell_state(board, *neis["L"], "L") == "blocked":
            return ("└", "┌")
        if cell_state(board, *neis["U"], "U") == "blocked":
            return ("┌", "─")
        if cell_state(board, *neis["D"], "D") == "blocked":
            return ("└", "─")
        return ("┌", "└", "─")
    if cell_state(board, *neis["U"], "U") == "blocked":
        return ("┐", "─", "┌")
    if cell_state(board, *neis["D"], "D") == "blocked":
        return ("┘", "─", "└")
    if cell_state(board, *neis["L"], "L") == "blocked":
        return ("┌", "└", "│")
    if cell_state(board, *neis["R"], "R") == "blocked":
        return ("┐", "┘", "│")
    if all([cell_state(board, *neis[d], d) == "?" for d in "UDLR"]):
        return ("┐", "┘", "│", "┌", "└", "─")


def find_holes(board):
    holes = {}
    for y in range(1, len(board) - 1):
        for x in range(1, len(board[0]) - 1):
            if board[y][x] == "▿":
                holes[(y, x)] = possible_hole_fills((y, x), board)
    return holes


def cluster_holes(board, holes):
    clusters = []
    processed = set()
    for y, x in holes.keys():
        if (y, x) not in processed:
            cluster = {(y, x): holes[(y, x)]}
            q = queue.Queue()
            q.put((y, x))
            while q.qsize() > 0:
                yq, xq = q.get()
                for yn, xn in get_neighbors(yq, xq).values():
                    if (yn, xn) not in processed and (yn, xn) in holes:
                        cluster[(yn, xn)] = holes[(yn, xn)]
                        q.put((yn, xn))
                        processed.add((yn, xn))
            clusters.append(cluster)
    return clusters


def verify_hole_closed(board, hole, debug=False):
    y, x = hole
    if debug:
        print(f"Checking if {board[y][x]} fills {hole=}")
        output = ""
        for j in range(y - 1, y + 2):
            for i in range(x - 1, x + 2):
                output += board[j][i]
            output += "\n"
        output += "~~~"
        print(output)

    match board[y][x]:
        case "┐":
            return (
                cell_state(board, y, x - 1, "L") == "open"
                and cell_state(board, y + 1, x, "D") == "open"
            )
        case "└":
            return (
                cell_state(board, y - 1, x, "U") == "open"
                and cell_state(board, y, x + 1, "R") == "open"
            )
        case "┌":
            return (
                cell_state(board, y + 1, x, "D") == "open"
                and cell_state(board, y, x + 1, "R") == "open"
            )
        case "┘":
            return (
                cell_state(board, y - 1, x, "U") == "open"
                and cell_state(board, y, x - 1, "L") == "open"
            )
        case "─":
            return (
                cell_state(board, y, x + 1, "R") == "open"
                and cell_state(board, y, x - 1, "L") == "open"
            )
        case "│":
            return (
                cell_state(board, y + 1, x, "D") == "open"
                and cell_state(board, y - 1, x, "U") == "open"
            )
        case default:
            raise RuntimeError(f"wtf: {board[y][x]}")


fixed_board = fix_board(puzzle)
for l in fixed_board:
    print(l)


print(f"1: {calculate_cost(fixed_board)}")

holes = find_holes(fixed_board)
clusters = cluster_holes(fixed_board, holes)

from pprint import pprint

pprint(clusters)


def fill_works(board, holes, debug=False):
    for hole in holes:
        if not verify_hole_closed(board, hole, debug):
            return False
    return True


def next_point(board, y, x, direction):
    match board[y][x]:
        case "┐":
            if direction == "U":
                return (y, x - 1), "L"
            elif direction == "R":
                return (y + 1, x), "D"
            raise RuntimeError(f"Can't reach: {board[y][x]} from {direction}")
        case "└":
            if direction == "D":
                return (y, x + 1), "R"
            elif direction == "L":
                return (y - 1, x), "U"
            raise RuntimeError(f"Can't reach: {board[y][x]} from {direction}")
        case "┌":
            if direction == "U":
                return (y, x + 1), "R"
            elif direction == "L":
                return (y + 1, x), "D"
            raise RuntimeError(f"Can't reach: {board[y][x]} from {direction}")
        case "┘":
            if direction == "D":
                return (y, x - 1), "L"
            elif direction == "R":
                return (y - 1, x), "U"
            raise RuntimeError(f"Can't reach: {board[y][x]} from {direction}")
        case "─":
            if direction == "L":
                return (y, x - 1), "L"
            elif direction == "R":
                return (y, x + 1), "R"
            raise RuntimeError(f"Can't reach: {board[y][x]} from {direction}")
        case "│":
            if direction == "U":
                return (y - 1, x), "U"
            elif direction == "D":
                return (y + 1, x), "D"
            raise RuntimeError(f"Can't reach: {board[y][x]} from {direction}")
        case default:
            raise RuntimeError(f"wtf: {board[y][x]}")


def verify_no_loops(board, holes, debug=False):
    """▿┐└┌┘─│"""
    processed = set()
    for y, x in holes:
        if (y, x) not in processed:
            current_wire = []
            direction = (
                "D" if board[y][x] in "└┘│" else "U" if board[y][x] in "┐┌" else "L"
            )
            point, direction = next_point(board, y, x, direction)
            if debug:
                print(f"Checking {point=}")
                print(f"{current_wire=}")
            while point not in current_wire:
                y, x = point
                if board[y][x] == "▿":
                    processed.update(current_wire)
                    break
                current_wire.append(point)
                try:
                    point, direction = next_point(board, y, x, direction)
                    if debug:
                        print(f"Checking {point=}")
                        print(f"{current_wire=}")
                except RuntimeError:
                    print(f"Runtime error for {point} from {direction}")
                    print(current_wire)
                    output = ""
                    for j in range(y - 1, y + 2):
                        for i in range(x - 1, x + 2):
                            output += board[j][i]
                        output += "\n"
                    output += "~~~"
                    print(output)
                    if debug:
                        print("Hit a broken wire")
                    return False
            if point in current_wire:
                print("Found a loop")
                return False
    if debug:
        print("No loops, all good!")
    return True


# candidates = [
#     ("│", "│", "│", "└", "┘", "─", "─", "─", "─"),
#     ("│", "│", "│", "└", "┘", "─", "└", "─", "─"),
#     ("│", "│", "│", "└", "│", "┐", "┌", "┘", "└"),
# ]

candidates = [
    (
        "┐",
        "└",
        "┘",
        "┐",
        "┌",
        "┐",
        "└",
        "└",
        "┘",
        "┘",
        "┌",
        "┐",
        "┘",
        "│",
        "│",
        "│",
        "│",
    ),
    (
        "┐",
        "│",
        "┘",
        "┌",
        "└",
        "┐",
        "┘",
        "┌",
        "┘",
        "│",
        "│",
        "┘",
        "└",
        "┐",
        "┐",
        "└",
        "│",
    ),
    (
        "┐",
        "│",
        "┘",
        "┌",
        "└",
        "─",
        "┘",
        "─",
        "─",
        "│",
        "┐",
        "┘",
        "└",
        "┐",
        "┐",
        "└",
        "│",
    ),
]

possibilities = 1
filled_holes = {}
for c in clusters:
    for fill_option in itertools.product(*c.values()):
        debug = False
        temp_board = fixed_board.copy()
        for hole, fill in zip(c.keys(), fill_option):
            y, x = hole
            line = temp_board[y]
            temp_board[y] = line[:x] + fill + line[x + 1 :]
        # if fill_option in candidates:
        #     debug = True
        # print("Extra carefully checking")
        # print(list(c.keys()))
        if fill_works(temp_board, list(c.keys()), debug):
            # print(f"{fill_option=} works!")
            # if fill_option in candidates:
            if verify_no_loops(temp_board, c.keys(), debug):
                # print("And it has no holes")
                print(f"{fill_option=} works")
                # for l in temp_board:
                #     print(l)
                # print(f"{fill_option=} works")
                # input("See?")
        # else:
        #     print(f"{fill_option=} is no good")
        # possibilities += math.prod([len(f) for f in fills])

# print(f"Possibilities to check for part 2: {possibilities}")
