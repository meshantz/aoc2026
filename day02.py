import functools
import itertools
import collections

waypoints = itertools.cycle("roygbv")

def load(filename: str):
    with open(filename) as fp:
        return fp.read().splitlines()[0].strip()

@functools.cache
def dist(start: str, end: str):
    #print(f"calculating {start} to {end}")
    result = 0
    started = False

    while True:
        cur = next(waypoints)
        if started:
            result += 1
        if cur == end and started:
            break
        if cur == start and not started:
            started = True

    #print(f"got {result}")
    return result

def solve1(data: str):
    path = "r" + data
    return sum(dist(a, b) for a, b in zip(path[:-1], path[1:]))

def solve2(data: str):
    path = "r" + data
    counts = collections.Counter(path)
    #print(counts)
    total = 0

    present = [w for w in "rvbgyo" if w in counts]

    for w in present:
        c = counts[w] - 1
        #print(w, c)
        total += c * 6

    gaps = sum(dist(a, b) for a, b in zip(present[:-1], present[1:]))
    #print(total, gaps)
    return total + gaps

def main():
    data = load("data/02.txt")
    print("Test 1a", solve1('obbvb'), "expect 16")
    print("Test 1b", solve1('roygbv'), "expect 11")
    print("Test 1c", solve1('vbgyor'), "expect 30")
    print("Test 1d", solve1('vvvvvv'), "expect 35")
    print("Part 1", solve1(data))

    print("Test 2a", solve2('rybryb'), "expect 32")
    print("Test 2b", solve2('vrvbvg'), "expect 33")
    print("Test 2c", solve2('groovyyoyo'), "expect 55")
    print("Test 2d", solve2('roygbvroygbvroygbv'), "expect 103")
    print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
