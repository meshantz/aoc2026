import math

def load(filename: str):
    with open(filename) as fp:
        return fp.read().splitlines()

def main():
    data = load("data/01.txt")
    counts = {}
    for d in data:
        counts.setdefault(d, 0)
        counts[d] += 1
    dd = sorted(counts.items(), key= lambda a: a[1])
    print("Part 1", math.prod([int(a) for a, _ in dd[-3:]]))
    print("Part 2", math.prod([int(a) for a, _ in dd[:3]]))

if __name__ == '__main__':
    main()
