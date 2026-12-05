import itertools
import re

test1 = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

test2 = """????ry"""

test3 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r"""

COLORS = "roygbv"
UNKNOWN = "?"
UNKNOWN_SET = set(UNKNOWN)


def load(filename: str):
    with open(filename) as fp:
        return fp.read().splitlines()

def cmp(pattern: str, test: str):
    """Compare strings allowing for question marks to be anything"""
    return bool(re.match(pattern.replace("?", ".") + "$", test))

def combos(base: str, fillers: str):
    unknowns = base.count(UNKNOWN)
    options = fillers if fillers else COLORS
    #print("combos for", base, options)

    if unknowns == 0:
        # simplest case: all characters are known
        yield base
        return

    for selection in itertools.product(options, repeat=unknowns):
        i = iter(selection)
        build = ''.join(c if c != '?' else next(i) for c in base)
        yield build

def count_instructions(barcode: str, lengths=None):
    barcode_uses = set(barcode)
    unique_colors = ''.join(barcode_uses - UNKNOWN_SET)
    max_needed = len(barcode)
    min_needed = max(len(unique_colors), 1) # need at least as many as we have unique colors

    sizes = lengths if lengths else range(min_needed, max_needed + 1)
    for i in sizes:
        #print(f"doing size {i}")
        repeats = max_needed // i + 1
        base = barcode[:i]
        for pattern in combos(base, unique_colors):
            printed = (pattern * repeats)[:max_needed]
            #print(pattern, printed)
            if cmp(barcode, printed):
                #print(pattern, printed, 'matches', barcode, 'length', i)
                return i

    raise Exception("Did not find a match!")

def n_split(n, s):
    repeats = len(s) // n + 1
    parts = [s[n * x: n * x + n] for x in range(repeats)]
    if parts[-1] == '':
        parts.pop()
    return parts

def find_minimum_repeat(barcode):
    total = len(barcode)
    for i in range(1, total):
        parts = n_split(i, barcode)
        can_overlap = all(len(set(x) - UNKNOWN_SET) <= 1 for x in itertools.zip_longest(*parts, fillvalue=UNKNOWN))
        if can_overlap:
            return i
    return total

def verify_minimum(length, candidate):
    parts = n_split(length, candidate)
    explore = [''.join(set(x) - UNKNOWN_SET) for x in itertools.zip_longest(*parts, fillvalue=UNKNOWN)]
    barcode = ''.join([x if x else UNKNOWN for x in explore])
    return count_instructions(barcode, [length])


def solve1(data: list[str], fn):
    return sum(count_instructions(barcode) for barcode in data)

def solve2(data: list[str]):
    combined = "".join(data)
    size = find_minimum_repeat(combined)
    return verify_minimum(size, combined)

def main():
    data = load("data/04.txt")

    for fn in [count_instructions, find_minimum_repeat]:
        print(f"=== {fn.__name__} version ===")
        print("Test 1a", solve1(test1.splitlines(), fn), "expect 16")
        print("Test 1b", solve1(test2.splitlines(), fn), "expect 2")
        print("Part 1", solve1(data, fn))
        print()

    # even that's crunchy
    print("Test 2a", solve2(test3.splitlines()), "expect 16")
    print("Part 2", solve2(data))


if __name__ == '__main__':
    main()
