#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
# from util import *
# from vector import Vector
# import collections, collections as cl, itertools, itertools as it, math, random, sys, re, string, functools
import collections
import math


def main():
    ids = [int(line) for line in open(sys.argv[1]).read().splitlines()]
    counts = collections.Counter(ids)
    least_common = [each for each, _ in counts.most_common()][-3:]
    print(math.prod(least_common))


if __name__ == '__main__':
    main()
