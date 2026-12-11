import heapq
import math

type point = tuple[int, int]

def make_tests():
    return {
        1: [
            (load("data/10.test.txt"), 48384),
        ],
        2: [
        ]
    }

def load(filename: str):
    with open(filename) as fp:
        return fp.read()

def print_coords(c: set[point], size: point):
    for y in range(size[1]):
        for x in range(size[0]):
            if (x, y) in c:
                print("X", end="")
            else:
                print(".", end="")
        print()
    print()

def parse(data: str):
    lines = data.splitlines()
    maps = []
    acc = set()
    robots = set()
    destinations = set()

    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == '.' or char == '@' or char == 'S':
                acc.add((x, y))
            if char == '@':
                robots.add((x, y))
            if char == 'S':
                destinations.add((x, y))

        if line.strip() == '':
            maps.append((set(acc), set(robots), set(destinations)))
            acc.clear()
            robots.clear()
            destinations.clear()

    maps.append((set(acc), set(robots), set(destinations)))

    return maps

def neighbours(maze: set[point], point):
    x, y = point
    go = [ (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1) ]
    return [g for g in go if g in maze]

def walk(start: point, dests: set[point], maze: set[point]):

    visited = set()
    frontier = []
    heapq.heappush(frontier, (0, start))

    while frontier:
        dist, current = heapq.heappop(frontier)

        if current in dests:
            return dist

        if current in visited:
            continue

        visited.add(current)
        options = neighbours(maze, current)
        for o in options:
            if o not in visited:
                heapq.heappush(frontier, (dist + 1, o))

    return 0  # length of the path

def solve1(data: str):
    maps = parse(data)

    return math.prod(
        sum(walk(r, dests, maze) for r in robots)
        for (maze, robots, dests) in maps
    )

def solve2(data: str):
    return 0

def solve(part: int, data: str):
    dispatch = {1: solve1, 2: solve2}
    return dispatch[part](data)

def test(part: int):
    tests = make_tests()
    for i, (test_data, result) in enumerate(tests[part], 1):
        print(f"Test {part}:{i}", solve(part, test_data), f"expect {result}")

def main():
    data = load("data/10.txt")

    test(1)
    print("Part 1", solve1(data))

    test(2)
    print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
