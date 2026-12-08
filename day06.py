import collections
import itertools

tests = {
    1: [
        ('''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3''', 6),
    ],
    2: [
    ]
}

def load(filename: str):
    with open(filename) as fp:
        return fp.read()

def parse(data: str):
    connections = {}
    lines = data.splitlines()
    for l in lines:
        pt1, cx = l.split('-')
        for pt2 in cx.split(','):
            a, b = int(pt1), int(pt2)
            connections.setdefault(a, set()).add(b)
            connections.setdefault(b, set()).add(a)
    return connections

def solve1try1(data: str):
    mesh = parse(data)
    corners = [k for k, v in mesh.items() if len(v) == 2]

    found_right = found_bottom = None
    diagonalize = collections.deque()
    diagonalize.append((0,0))
    flattened = set()
    options = {(0, 0): set([corners[0]])} # start at any corner
    grid: dict[tuple[int, int], int] = {}
    positions: dict[int, tuple[int, int]] = {}
    clear: dict[int, set[int]] = {}

    bail = 3
    print(diagonalize)
    print(options)
    print(flattened)
    print(grid)

    while diagonalize and bail:
        print(f"--- round {bail} ---")
        bail -= 1
        posX, posY = pos = diagonalize.popleft()
        is_top = posY == 0
        is_bottom = posY == found_bottom
        is_left = posX == 0
        is_right = posX == found_right

        choice = options[pos].pop()
        print(f"Adding {choice} at {pos}")
        grid[pos] = choice
        positions[choice] = pos
        flattened.add(choice)

        new_neighbours = [n for n in mesh[choice] if n not in flattened]
        if len(new_neighbours) == 1 and (is_top or is_right):
            diagonalize.append((posX + 1, posY))
            options.setdefault((posX + 1, posY), set()).update(new_neighbours)
            clear.setdefault(new_neighbours[0], set()).add(posX + 1, posY)

        elif len(new_neighbours) == 1 and (is_left or is_bottom):
            diagonalize.append((posX, posY + 1))
            options.setdefault((posX, posY + 1), set()).update(new_neighbours)
            clear.setdefault(new_neighbours[0], set()).add(posX, posY + 1)

        elif new_neighbours:
            diagonalize.append((posX + 1, posY))
            options.setdefault((posX + 1, posY), set()).update(new_neighbours)
            diagonalize.append((posX, posY + 1))
            options.setdefault((posX, posY + 1), set()).update(new_neighbours)
            for n in new_neighbours:
                clear.setdefault(n, set()).update([(posX + 1, posY), (posX, posY + 1)])

        for c in clear.get(choice, set()):
            print(f"Clearing {choice} from {c} options")
            options.get(c, set()).discard(choice)

        print(new_neighbours)
        print(diagonalize)
        print(options)
        print(flattened)
        print(grid)

    return 0

RIGHT = 1, 0
LEFT = -1, 0
DOWN = 0, 1
UP = 0, -1

def advance(pos: tuple[int, int], direction: tuple[int, int]):
    x, y = pos
    dx, dy = direction
    print(f"{pos} -> ({x+dx}, {y+dy})")
    return x + dx, y + dy

def solve1(data: str):
    mesh = parse(data)
    return solve_mesh(mesh)

def solve_mesh(mesh):
    corners = [k for k, v in mesh.items() if len(v) == 2]
    edges = [k for k, v in mesh.items() if len(v) == 3]
    print(corners)
    #print(edges)

    start = corners[0] # start at any corner
    x, y = pos = 0, 0
    grid: dict[tuple[int, int], int] = {} #{pos: start}
    positions: dict[int, tuple[int, int]] = {} #{start: pos}
    build = collections.deque()
    build.append(start)
    #build.append(list(mesh[start])[0]) # pick a direction
    flattened = set() # set([start])
    remaining = set(mesh)
    #remaining.remove(start)

    directions = itertools.cycle([RIGHT, DOWN, LEFT, UP])
    direction = next(directions)
    #pos = advance(pos, direction)
    is_start = True

    while build:
        choice = build.popleft()

        grid[pos] = choice
        positions[choice] = pos
        # should only be one
        new_neighbour = [n for n in mesh[choice] if n not in flattened and n in edges]

        pos = advance(pos, direction)

        if len(new_neighbour) > 1:
            if is_start:
                # okay to just pick one. but on next round we need to check outer...
                build.append(new_neighbour[0])
                flattened.add(choice)
                remaining.remove(choice)
                is_start = False
            else:
                print(f"unexpected {pos}: {choice} {new_neighbour} {mesh[choice]}")
                break
        elif not new_neighbour:
            # turn the corner
            new_corner = [n for n in mesh[choice] if n not in flattened and n in corners]
            if len(new_corner) > 1:
                print(f"unexpected 2 {pos}: {choice} {new_neighbour} {mesh[choice]}")
            elif not new_corner:
                print("move in")
                # move in
                flattened.add(choice)
                remaining.remove(choice)
                pos = advance(pos, RIGHT)
                pos = advance(pos, DOWN)
                for found in flattened:
                    mesh.pop(found)
                for found in flattened:
                    for adj in mesh.values():
                        adj.discard(found)

                if len(remaining) == 1:
                    return remaining.pop()

                return solve_mesh(mesh)
            else:
                build.extend(new_corner)
                flattened.add(choice)
                remaining.remove(choice)

            direction = next(directions)
        else:
            build.extend(new_neighbour)
            flattened.add(choice)
            remaining.remove(choice)

    return 0

def solve2(data: str):
    return 0

def solve(part: int, data: str):
    dispatch = {1: solve1, 2: solve2}
    return dispatch[part](data)

def test(part: int):
    for i, (test_data, result) in enumerate(tests[part], 1):
        print(f"Test {part}:{i}", solve(part, test_data), f"expect {result}")

def main():
    data = load("data/06.txt")

    test(1)
    print("Part 1", solve1(data))

    test(2)
    print("Part 2", solve2(data))

if __name__ == '__main__':
    main()
