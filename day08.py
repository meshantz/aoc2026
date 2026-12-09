import math

def make_tests():
    return {
        0: [
            (load("data/08.test.txt"), 'dceacbed'),
        ],
        1: [
            (load("data/08.test.txt"), 'dceacbed'),
        ],
        2: [
            (load("data/08.test.txt"), 'edebcaac'),
        ]
    }

def load(filename: str):
    with open(filename) as fp:
        return fp.read()

def parse(data: str):
    one, two, three = data.splitlines()
    return one.split()[-1].strip(), int(two.split()[-1]), int(three.split()[-1])

def triangular(n: int):
    return (n * (n + 1)) // 2

def tri_root(t: int):
    return int(math.floor((math.sqrt(8 * t + 1) - 1) / 2))

def previous(i: int, seed_length: int):
    if (i <= seed_length):
        #print('in seed')
        return i

    pos_after_end = i - (seed_length + 1)
    root = tri_root(pos_after_end)
    left = triangular(root)
    l_offset = pos_after_end - left
    r_offset = root + 1 - l_offset

    return root + r_offset

def char_at(i: int, seed: str):
    seed_length = len(seed)
    p = i
    while(p > seed_length):
        p = previous(p, seed_length)
    return seed[p - 1]

def solve1v2(data: str, offset=0):
    seed, start, length = parse(data)
    return ''.join(char_at(i, seed) for i in range(start + offset, start + offset + length))

def solve1(data: str):
    seed, start, length = parse(data)
    print(seed, start, length)

    generated = seed
    total = start + length
    i = 0
    while len(generated) < total:
        i += 1
        left = i - 1
        right = left + i
        gen = generated[left:right]
        chars = ''.join(generated[j] for j in range(right-1, left-1, -1))
        generated = ''.join([generated, chars])
        #print(left, right, gen, chars)
        #print('now:', generated)

    return generated[start-1:total-1]

def solve2(data: str):
    return solve1v2(data, 100000000000000)

def solve(part: int, data: str):
    dispatch = {1: solve1, 2: solve2, 0: solve1v2}
    return dispatch[part](data)

def test(part: int):
    tests = make_tests()
    for i, (test_data, result) in enumerate(tests[part], 1):
        print(f"Test {part}:{i}", solve(part, test_data), f"expect {result}")

def main():
    data = load("data/08.txt")

    test(1)
    print("Part 1", solve1(data))
    test(0)
    print("Part 1v2", solve1v2(data))

    test(2)
    print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
