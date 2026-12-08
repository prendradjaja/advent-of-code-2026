#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
from sscanf import sscanf


def main():
    lines = open(sys.argv[1])
    seed = next(lines).strip().split(': ')[1]
    password_start = int(next(lines).strip().split(': ')[1])
    password_length = int(next(lines).strip().split(': ')[1])

    letters = list(seed)
    step = 1
    desired_length = password_start + password_length - 1
    while len(letters) < desired_length:
        index = step - 1  # Because Python is zero-indexed
        letters.extend(reversed(letters[index : index + step]))
        step += 1

    start_index = password_start - 1
    password = ''.join(letters[start_index : start_index + password_length])

    assert len(password) == password_length
    print(password)


if __name__ == '__main__':
    main()
