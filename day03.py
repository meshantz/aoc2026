import functools
import itertools
import collections

tests = [
    ("""#...#
.....
.....
.....
#...#""", 1),
    ("""#.###
.##.#
##.##
.#.#.
.##.#""", 1),
    ("""#..#
.##.
.##.
#..#""", 2),
    ("""#...#
.....
..#.#
.....
#.#.#""", 2),
    (""".##..
.##.#
.....
#.##.
..##.""", 2),
    ("""#.#.#
.....
#.#.#
.....
#.#.#""", 5),
    ("""#####
#####
#####
#####
#####""", 30),
]

tests2 = [
    ("""#.###
.##.#
##.##
.#.#.
.##.#""", 5),
    ("""#######
#######
#######
#######
#######
#######
#######""", 196),
]

TREE = "#"
GROUND = "."

type TreeMap = set[tuple[int, int]]

def load(filename: str):
    with open(filename) as fp:
        return fp.read().splitlines()

def parse(data: list[str]) -> TreeMap:
    s = set()
    for j, row in enumerate(data):
        for i, char in enumerate(row):
            if char == TREE:
                s.add((i, j))
    return s

def manhattan(pt1: tuple[int, int], pt2: tuple[int, int], as_abs=True):
    x1, y1 = pt1
    x2, y2 = pt2
    return (x1 - x2, y1 - y2)

def solve1(data: TreeMap):
    rowwise: dict[int, tuple[int, int]] = {}
    for x, y in data:
        rowwise.setdefault(y, []).append(x)

    squares = 0
    for y, trees in rowwise.items():
        for left, right in itertools.combinations(trees, 2):
            side = abs(right - left)
            #print("checking", y, ":", left, right, side)
            # at (left, y), (right, y) need (left, y + side), (right, y + side)
            # only forward, so we don't get duplicates
            need = y + side
            if (left, need) in data and (right, need) in data:
                squares += 1

    return squares

def print_square(square, size):
    x, y = size
    print(square)
    for line in range(y):
        for char in range(x):
            if (char, line) in square:
                print(TREE, end="")
            else:
                print(GROUND, end="")
        print()

def solve2(data: TreeMap):
    squares = 0
    for first, second in itertools.combinations(data, 2):
        # only forward, so we don't get duplicates
        left, right = sorted([first, second])
        dx, dy = manhattan(left, right)

        #print(left, right, dx, dy, end=" ")

        slope = float('inf')
        if dx:
            slope = dy / dx

        if slope > 0:
            #print()
            continue

        dx, dy = abs(dx), abs(dy)
        leftoff = (left[0] + dy, left[1] + dx)
        rightoff = (right[0] + dy, right[1] + dx)
        square = [left, right, leftoff, rightoff]

        if leftoff in data and rightoff in data and len(set(square)) == 4:
            #print("found", square, slope)
            #print_square(square, (5, 5))
            squares += 1
        else:
            #print()
            pass

    return squares

def main():
    data = load("data/03.txt")

    for i, (test, result) in enumerate(tests):
        print(f"Test 1:{i}", solve1(parse(test.splitlines())), f"expect {result}")

    print("Part 1", solve1(parse(data)))

    for i, (test, result) in enumerate(tests2):
        print(f"Test 2:{i}", solve2(parse(test.splitlines())), f"expect {result}")

    print("Part 2", solve2(parse(data)))

if __name__ == '__main__':
    main()
