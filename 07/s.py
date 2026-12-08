#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
import collections

from sscanf import sscanf
from util import addvec


Equation = collections.namedtuple('Equation', 'inputs output eval')

SHOVEL = 'SHOVEL'


def main():
    equations = [parse_line(line) for line in open(sys.argv[1]).read().splitlines()]
    values = {}

    while SHOVEL not in values:
        solve_one_equation(equations, values)

    answer = values[SHOVEL]
    print(*answer, sep=',')


def solve_one_equation(equations, values):
    '''
    Find the first equation that can be evaluated. Remove it from EQUATIONS and add it to
    VALUES.
    '''
    for i, e in enumerate(equations):
        if all(x in values for x in e.inputs):
            break
    else:
        raise ValueError

    inputs = [values[name] for name in e.inputs]
    values[e.output] = e.eval(*inputs)
    del equations[i]


def parse_line(line):
    if match := sscanf(line, '%s is at %d,%d'):
        output, x, y = match
        return Equation([], output, lambda: (x, y))
    elif match := sscanf(line, '%s is %d,%d from %s'):
        output, dx, dy, input1 = match
        return Equation([input1], output, lambda a: addvec(a, (dx, dy)))
    elif match := sscanf(line, '%s is between %s and %s'):
        output, input1, input2 = match
        return Equation([input1, input2], output, midpoint)
    else:
        1/0


def midpoint(a, b):
    def midpoint_1d(x1, x2):
        result = (x1 + x2) / 2
        assert result == int(result)
        return int(result)

    return tuple(midpoint_1d(xa, xb) for (xa, xb) in zip(a, b))


if __name__ == '__main__':
    main()
