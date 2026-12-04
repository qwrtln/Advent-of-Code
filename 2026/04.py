# Benchmark 1: CPython 3.14.10
#                    mean ±     σ    min …   max
#  Wall Time     39.1 ms  ±     2.2 ms      36.1 ms  …    49.9 ms
#  Memory        13.6 MiB ±     0.1 MiB     13.2 MiB …    13.6 MiB
#
# Benchmark 2: pypy 3.12.15
#                    mean ±     σ    min …   max
#  Wall Time    154.5 ms  ±    10.9 ms     143.3 ms  …   180.0 ms
#  Memory        70.1 MiB ±     0.1 MiB     69.9 MiB …    70.2 MiB
#

puzzle = [line for line in open("inputs/04.txt").read().strip().split("\n")]


def check_length(code, length):
    i = 0
    subs = []
    while i * length < len(code):
        subs.append(code[i * length : (i + 1) * length])
        i += 1
    for j in range(length):
        char = None
        for s in subs:
            if len(s) <= j or s[j] == "?":
                continue
            if not char:
                char = s[j]
            elif s[j] != char:
                return False
    return True


def find_shortest(code):
    set_code = set(code)
    length = len(set_code)
    if length == 1 and "?" in set_code:
        return 1
    if "?" in code:
        length -= 1
    while not check_length(code, length):
        length += 1
    return length


part_1 = 0
for l in puzzle:
    part_1 += find_shortest(l)


print(f"1: {part_1}")
print(f"2: {find_shortest(''.join(puzzle))}")
