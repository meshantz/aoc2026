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

def solve1(data: list[str]):
    return sum(count_instructions(barcode) for barcode in data)

def solve2(data: list[str]):
    combined = "".join(data)
    #print(combined)

    # look for contradictions
    total = len(combined)
    length_options = []
    for i in range(1, total):
        parts = n_split(i, combined)
        #print(f"len {i} parts", parts)
        can_overlap = all(len(set(x) - UNKNOWN_SET) <= 1 for x in itertools.zip_longest(*parts, fillvalue=UNKNOWN))
        if can_overlap:
            length_options.append(i)

    #print(length_options)

    parts = n_split(length_options[0], combined)
    #print(parts)
    explore = [''.join(set(x) - UNKNOWN_SET) for x in itertools.zip_longest(*parts, fillvalue=UNKNOWN)]
    barcode = ''.join([x if x else UNKNOWN for x in explore])
    #print(barcode)
    #print(barcode.count(UNKNOWN))
    #print(len(barcode), len(combined))

    return count_instructions(barcode, [length_options[0]])

def main():
    data = load("data/04.txt")

    print("Test 1a", solve1(test1.splitlines()), "expect 16")
    print("Test 1b", solve1(test2.splitlines()), "expect 2")
    print("Part 1", solve1(data))

    # even that's crunchy
    print("Test 2a1", solve1(test3.splitlines()))
    print("Test 2a", solve2(test3.splitlines()), "expect 16")
    print("Part 2", solve2(data))


if __name__ == '__main__':
    main()
