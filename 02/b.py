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


COUNT_COLORS = 6
R, O, Y, G, B, V = range(COUNT_COLORS)

def main(text):
    desired_order = 'rvbgyo'
    text = ''.join(sorted(text, key = lambda ch: desired_order.index(ch)))
    return part1(text)

def part1(text):
    color = R
    answer = 0
    for instruction in text:
        target_color = parse_instruction(instruction)
        answer += distance_to_next(target_color, color)
        color = target_color
    return answer

def distance_to_next(target_color, current_color):
    if target_color > current_color:
        return target_color - current_color
    elif target_color == current_color:
        return COUNT_COLORS
    else:
        return COUNT_COLORS + target_color - current_color

def parse_instruction(instruction):
    return 'roygbv'.index(instruction)

if __name__ == '__main__':
    text = open(sys.argv[1]).read().strip()
    answer = main(text)
    print(answer)
