"""
Benchmark 1: CPython 3.15.2
               mean     ±       σ          min     …     max
 Wall Time     51.5 ms  ±     2.6 ms      48.2 ms  …    59.3 ms
 Memory        27.9 MiB ±     0.9 MiB     26.1 MiB …    28.9 MiB

Benchmark 2: pypy 3.12.15
               mean     ±       σ          min     …     max
 Wall Time    215.8 ms  ±    14.6 ms     203.5 ms  …   259.6 ms
 Memory        72.2 MiB ±     0.1 MiB     72.0 MiB …    72.2 MiB

"""

import itertools
import queue

puzzle = [line for line in open("inputs/05.txt").read().strip().split("\n")]


buttons = [b[1:-1] for b in puzzle[0].split()]


def handle_button(display, b):
    if len(b) == 1:
        return int(b) if display == 0 else int(str(display) + b)
    if b.startswith("*"):
        return display * int(b.strip("*"))
    if b.startswith("/"):
        return display // int(b.strip("/"))
    if "->" in b:
        return int(str(display).replace(*b.split("->")))
    if b == "oct":
        return int(oct(display)[2:])
    return 0 if display < 10 else int(str(display)[:-1])


def three_press_results(buttons):
    three_press_results = set([int(handle_button(0, b)) for b in buttons])
    for i in [2, 3]:
        for b_presses in itertools.product(buttons, repeat=i):
            display = 0
            for b in b_presses:
                display = handle_button(display, b)
            three_press_results.add(display)
    return sum(three_press_results)


print(f"1: {three_press_results(buttons)}")


def traverse(buttons):
    results = set()
    q = queue.Queue()
    q.put(0)
    while q.qsize() > 0:
        display = q.get()
        for b in buttons:
            new_display = handle_button(display, b)
            if new_display not in results and new_display < 10000:
                results.add(new_display)
                q.put(new_display)
    return sum(results)


print(f"2: {traverse(buttons)}")
