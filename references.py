"""Names, shared lists and copies."""
import copy


def aliasing():
    a = [10, 20]
    b = a
    b.append(30)
    return a, b, a is b


def rebinding():
    a = [10, 20]
    b = a
    b = [99]
    return a, b


def shallow_vs_deep():
    grid = [[1, 2], [3, 4]]
    shallow = grid.copy()
    deep = copy.deepcopy(grid)
    grid[0][0] = 100
    return shallow, deep


def shared_rows():
    bad = [[0] * 2] * 2
    good = [[0] * 2 for _ in range(2)]
    bad[0][0] = 7
    good[0][0] = 7
    return bad, good


if __name__ == "__main__":
    print("Aliasing       :", aliasing())
    print("Rebinding      :", rebinding())
    print("Shallow, deep  :", shallow_vs_deep())
    print("Shared rows    :", shared_rows())
