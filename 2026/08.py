import functools

puzzle = [line for line in open("inputs/08-test.txt").read().strip().split("\n")]

seed = puzzle[0].split()[1]
start = int(puzzle[1].split()[-1])  # + 100000000000000
length = int(puzzle[2].split()[-1])


def find_password(seed, start, length):
    needle = ""
    string = seed + seed[0]
    i = 1
    while start + length > len(string):
        part = string[i : (2 * i) + 1][::-1]
        string += part
        i += 1
        if i == 9:
            needle = string
    return string[start - 1 : start + length - 1]


print(f"1: {find_password(seed, start, length)}")


# n = 14142136

check = {
    "0": "abcde",
    "1": "abcdea",
    "2": "abcdeacb",
    "3": "abcdeacbedc",
    "4": "abcdeacbedccaed",
    "5": "abcdeacbedccaedebcae",
    "6": "abcdeacbedccaedebcaecdebca",
    "7": "abcdeacbedccaedebcaecdebcaaccdebc",
    "8": "abcdeacbedccaedebcaecdebcaaccdebcdeaccdeb",
    "9": "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccde",
    "10": "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd",
    "11": "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc",
}
