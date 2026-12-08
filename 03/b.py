#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
from util import enumerate2d, addvec, subvec
import itertools


grid = [line for line in open(sys.argv[1]).read().splitlines()]
size = len(grid)
assert size == len(grid[0])


def main():
    trees = sorted(pos for pos, ch in enumerate2d(grid) if ch == '#')
    squares = set()
    for pos1, pos2 in itertools.combinations(trees, 2):
        candidate = make_square(pos1, pos2)
        if is_square(candidate):
            squares.add(normalize(candidate))
    print(len(squares))


def make_square(pos1, pos2):
    delta1to2 = subvec(pos2, pos1)
    delta2to3 = rotate90(delta1to2)
    delta3to4 = rotate90(delta2to3)

    pos3 = addvec(pos2, delta2to3)
    pos4 = addvec(pos3, delta3to4)

    return pos1, pos2, pos3, pos4


def is_square(corners):
    pos1, pos2, pos3, pos4 = corners

    assert '#' == getitem2(pos1) == getitem2(pos2)
    return (
        '#'
        == getitem2(pos3)
        == getitem2(pos4)
    )


def normalize(corners):
    return corners
    return tuple(sorted(corners))


def rotate90(vec):
    r, c = vec
    return -c, r


def getitem2(pos):
    if not in_bounds(pos):
        return None
    r, c = pos
    return grid[r][c]


def in_bounds(pos):
    r, c = pos
    return (
        0 <= r < size and
        0 <= c < size
    )


if __name__ == '__main__':
    main()
