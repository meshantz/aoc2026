import dataclasses

def make_tests():
    return {
        1: [
            (load("data/09.test1.txt"), 290521),
            (load("data/09.test2.txt"), 50104),
            (load("data/09.test3.txt"), 1853455),
        ],
        2: [
        ]
    }

NORTH = 0, -1
SOUTH = 0, 1
EAST = 1, 0
WEST = -1, 0

DIRECTIONS = [NORTH, EAST, SOUTH, WEST]

BLOCKED = 'B'
CONNECTION = 'C'
UNKNOWN = 'U'

@dataclasses.dataclass
class Known:
    display_char: str
    connections: tuple[tuple[int, int], tuple[int, int]] | None

    @classmethod
    def make(cls, char: str):
        if char == 'F':
            return cls(char, (SOUTH, EAST))
        elif char == '7':
            return cls(char, (SOUTH, WEST))
        elif char == 'J':
            return cls(char, (NORTH, WEST))
        elif char == 'L':
            return cls(char, (NORTH, EAST))
        elif char == '-':
            return cls(char, (WEST, EAST))
        elif char == '|':
            return cls(char, (SOUTH, NORTH))

        raise ValueError("Unknown Known!")

    @classmethod
    def join(cls, d1, d2):
        # directions sort to W, N, S, E
        d1_, d2_ = sorted([d1, d2])
        if (d1_, d2_) == (SOUTH, EAST):
            return cls('F', (SOUTH, EAST))
        elif (d1_, d2_) == (WEST, SOUTH):
            return cls('7', (SOUTH, WEST))
        elif (d1_, d2_) == (NORTH, EAST):
            return cls('L', (NORTH, EAST))
        elif (d1_, d2_) == (WEST, NORTH):
            return cls('J', (NORTH, WEST))
        elif (d1_, d2_) == (WEST, EAST):
            return cls('-', (WEST, EAST))
        elif (d1_, d2_) == (NORTH, SOUTH):
            return cls('|', (SOUTH, NORTH))

        raise ValueError(f"Unknown connection ({d1}, {d2})!")

    def is_connectable(self, from_direction):
        to_direction = inverse(from_direction)
        return to_direction in self.connections

def load(filename: str):
    with open(filename) as fp:
        return fp.read()

def parse(data: str):
    knowns = dict()
    unknowns = set()

    for y, line in enumerate(data.splitlines()):
        for x, char in enumerate(line):
            if char == '.':
                unknowns.add((x, y))
            elif char == '#':
                continue
            else:
                knowns[(x, y)] = Known.make(char)

    return knowns, unknowns

def add(v1: tuple[int, int], v2: tuple[int, int]):
    ax, ay = v1
    bx, by = v2
    return (ax + bx), (ay + by)

def neighbours(x: int, y: int):
    for direction in DIRECTIONS:
        yield direction, add((x, y), direction)

def inverse(direction):
    if direction == NORTH:
        return SOUTH
    elif direction == SOUTH:
        return NORTH
    elif direction == EAST:
        return WEST
    elif direction == WEST:
        return EAST

    raise ValueError("Bad direction")

def step(knowns, unknowns):
    next_knowns = dict(knowns)
    next_unknowns = set()
    count_changes = 0

    connections = []
    options = []

    for pos in unknowns:
        connections.clear()
        options.clear()
        count_changes += 1

        for d, n in neighbours(*pos):
            if n in unknowns:
                options.append(d)
            if n in knowns and knowns[n].is_connectable(d):
                connections.append(d)

        if len(connections) == 2:
            next_knowns[pos] = Known.join(*connections)
        elif len(connections) == 0 and len(options) == 2:
            next_knowns[pos] = Known.join(*options)
        elif len(connections) == 1 and len(options) == 1:
            d1 = connections[0]
            d2 = options[0]
            next_knowns[pos] = Known.join(d1, d2)
        else:
            count_changes -= 1
            next_unknowns.add(pos)

    return next_knowns, next_unknowns, count_changes

TRACE_COST = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def cost(x, y, trace):
    return (1 + y + x * 1000) * TRACE_COST[trace]

def time_to_finish(knowns):
    return sum(cost(x, y, k.display_char) for ((x, y), k) in knowns.items())

def print_board(size, knowns):
    x, y = size
    for j in range(y):
        for i in range(x):
            if (i, j) in knowns:
                print(knowns[(i, j)].display_char, end='')
            else:
                print('.', end='')
        print()

def solve1(data: str):
    knowns, unknowns = parse(data)
    changed = True

    c = 0
    while changed:
        c += 1
        knowns, unknowns, change_count = step(knowns, unknowns)
        #print(c, len(knowns), len(unknowns), change_count)
        changed = change_count > 0

    #size = len(data.splitlines()[0]), len(data.splitlines())
    #print_board(size, knowns)
    return time_to_finish(knowns)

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
    data = load("data/09.txt")

    test(1)
    print("Part 1", solve1(data))

    test(2)
    #print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
