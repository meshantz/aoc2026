import collections
import itertools

tests = {
    1: [
        ('[9] [*9] [/2] [1->9] [oct] [bksp]', 4268),
    ],
    2: [
        ('[9] [*9] [/2] [1->9] [oct] [bksp]', 35332647),
    ]
}

MAX_DIGITS = 4
MAX_VALUE = 9999

def load(filename: str):
    with open(filename) as fp:
        return fp.read()

def add(n: int):
    def fn(inp: int):
        base = '' if not inp else str(inp)
        if len(base) == MAX_DIGITS:
            return inp
        return int(base + str(n))
    return fn

def mul(n: int):
    def fn(inp: int):
        maybe = inp * n
        if maybe > MAX_VALUE:
            return inp
        return maybe
    return fn

def div(n: int):
    def fn(inp: int):
        return inp // n
    return fn

def replace(a: str, b: str):
    def fn(inp: int):
        orig = str(inp)
        return int(orig.replace(a, b))
    return fn

def octal(inp: int):
    maybe = int(oct(inp)[2:])
    if maybe > MAX_VALUE:
        return inp
    return maybe

def bksp(inp: int):
    trunc = str(inp)[:-1]
    if trunc:
        return int(trunc)
    return 0

def make(token: str):
    match (token[1], token[2]):
        case ('b', _):
            return bksp
        case ('o', _):
            return octal
        case ('*', val):
            return mul(int(val))
        case ('/', val):
            return div(int(val))
        case (val, ']'):
            return add(int(val))
        case (a, '-'):
            return replace(a, token[4])
        case _:
            raise Exception("Unknown Button")


def parse(data: str):
    buttons = data.splitlines()[0].split()
    return [make(b) for b in buttons]

def solve1(data: str, max_depth = 3):
    buttons = parse(data)

    unexplored_results = collections.deque()
    unexplored_results.append((0, 0))
    explored_results = set()

    while unexplored_results:
        explore, found_depth = unexplored_results.popleft()
        for btn in buttons:
            result = btn(explore)
            if result in explored_results:
                continue

            new_depth = found_depth + 1

            if new_depth <= max_depth:
                unexplored_results.append((result, new_depth))

        explored_results.add(explore)

    #print(explored_results)
    return sum(explored_results)

def solve2(data: str):
    return solve1(data, float('inf'))

def solve(part: int, data: str):
    dispatch = {1: solve1, 2: solve2}
    return dispatch[part](data)

def test(part: int):
    for i, (test_data, result) in enumerate(tests[part], 1):
        print(f"Test {part}:{i}", solve(part, test_data), f"expect {result}")

def main():
    data = load("data/05.txt")

    test(1)
    print("Part 1", solve1(data))

    test(2)
    print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
