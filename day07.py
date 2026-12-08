import collections
import functools

def make_tests():
    return {
        1: [
            (load("data/07.test.txt"), (10185, 13797)),
        ],
        2: [
        ]
    }

def load(filename: str):
    with open(filename) as fp:
        return fp.read()

BETWEEN = "BETWEEN"
KNOWN = "KNOWN"
DISPLACE = "DISPLACE"
SHOVEL = "SHOVEL"

def add(v1: tuple[int, int], v2: tuple[int, int]):
    ax, ay = v1
    bx, by = v2
    return (ax + bx), (ay + by)

def sub(v1: tuple[int, int], v2: tuple[int, int]):
    ax, ay = v1
    bx, by = v2
    return (ax - bx), (ay - by)

def vector2(from_: str):
    vx, vy = from_.split(',')
    return int(vx), int(vy)

def make(line: str):
    match line.split():
        case [name, "is", "between", start, "and", end]:
            #print(start, '-->', name, '<--', end)
            return name, (BETWEEN, start, end)
        case [name, 'is', 'at', point]:
            point_v2 = vector2(point)
            #print("KNOWN", name, point_v2)
            return name, (KNOWN, point_v2)
        case [name, 'is', offset, 'from', reference]:
            offset_v2 = vector2(offset)
            #print("DISPLACED", name, offset_v2, reference)
            return name, (DISPLACE, offset_v2, reference)
        case _:
            raise ValueError("Invalid token")

def parse(data: str):
    lines = data.splitlines()
    return dict(make(l) for l in lines)

def collect(known, offset, midpt):
    """ get a list of all pts that have every dependency met """
    o = [k for (k, (_, __, ref)) in offset.items() if ref in known]
    m = [k for (k, (_, s, e)) in midpt.items() if s in known and e in known]
    return list(set(o + m)) # clean up duplicates

def solve_displace(ref, offset):
    _, pt = ref
    return add(pt, offset)

def solve_between(start, end):
    _, start_pt = start
    _, end_pt = end
    dx, dy = sub(end_pt, start_pt)
    return add(start_pt, (dx // 2, dy // 2))

def solve1(data: str, target=SHOVEL):
    points = parse(data)

    known = dict((k, v) for (k, v) in points.items() if v[0] == KNOWN)
    offset = dict((k, v) for (k, v) in points.items() if v[0] == DISPLACE)
    midpt = dict((k, v) for (k, v) in points.items() if v[0] == BETWEEN)

    find = collections.deque()
    find.extend(collect(known, offset, midpt))

    #print(known)
    #print(find)

    while find:
        pt_to_find = find.popleft()
        directive, *remainder = points[pt_to_find]
        if directive == DISPLACE:
            displace, ref = remainder
            pt = solve_displace(known[ref], displace)
            known[pt_to_find] = KNOWN, pt
            offset.pop(pt_to_find)

        elif directive == BETWEEN:
            left, right = remainder
            pt = solve_between(known[left], known[right])
            known[pt_to_find] = KNOWN, pt
            midpt.pop(pt_to_find)

        else:
            raise Exception("Unknown Unknown??")

        if pt_to_find == target:
            return known[target][1]

        if not find:
            # consume everything before adding more
            find.extend(collect(known, offset, midpt))

        if not find and (offset or midpt):
            raise Exception("Well that's concerning")

    return 0

def solve2(data: str):
    return solve1(data, target='X')

def solve(part: int, data: str):
    dispatch = {1: solve1, 2: solve2}
    return dispatch[part](data)

def test(part: int):
    tests = make_tests()
    for i, (test_data, result) in enumerate(tests[part], 1):
        print(f"Test {part}:{i}", solve(part, test_data), f"expect {result}")

def main():
    data = load("data/07.txt")

    test(1)
    print("Part 1", solve1(data))

    test(2)
    print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
