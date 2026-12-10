import itertools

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


def verify_hole_closed(board, hole):
    y, x = hole
    openings = 0
    for direction, (y, x) in get_neighbors(y, x).items():
        if cell_state(board, y, x, direction) == "open":
            openings += 1
    return openings == 2


fixed_board = fix_board(puzzle)
for l in fixed_board:
    print(l)


print(f"1: {calculate_cost(fixed_board)}")

holes = find_holes(fixed_board)

possibilities = 1
for h, fills in holes.items():
    possibilities *= len(fills)

print(f"Possibilities to check for part 2: {possibilities}")

# for p in itertools.product(*list(holes.values())):
#     pass
