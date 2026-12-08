#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
from util import getitem, enumerate2d, addvec


grid = [line for line in open(sys.argv[1]).read().splitlines()]
size = len(grid)
assert size == len(grid[0])


def main():
    answer = 0
    for pos, ch in enumerate2d(grid):
        if ch == '#':
            for candidate in possible_squares_from(pos):
                if is_square(*candidate):
                    answer += 1
    print(answer)


def possible_squares_from(top_left):
    bottom_right = addvec(top_left, (1, 1))
    while in_bounds(bottom_right):
        yield (top_left, bottom_right)
        bottom_right = addvec(bottom_right, (1, 1))


def is_square(top_left, bottom_right):
    r1, c1 = top_left
    r2, c2 = bottom_right
    return (
        '#'
        == getitem(grid, (r1, c1))
        == getitem(grid, (r1, c2))
        == getitem(grid, (r2, c1))
        == getitem(grid, (r2, c2))
    )


def in_bounds(pos):
    r, c = pos
    return (
        0 <= r < size and
        0 <= c < size
    )


if __name__ == '__main__':
    main()
