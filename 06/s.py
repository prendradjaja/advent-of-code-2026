#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
import collections
import math
from util import subvec


TARGETS = {
    'ex': {
        '1': (11, 20),
        '2': (10, 22),
        '3': (12, 20),
        'answer': '7',
    },
    'in': {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35),
        'answer': '2026',
    },
}

SHOW_DEBUG_LOGS = False
# SHOW_DEBUG_LOGS = True


INPUT_PATH = sys.argv[1]


def main():
    # Parse and build graph
    g = Graph()
    for line in open(INPUT_PATH).read().splitlines():
        left, rights = line.split('-')
        rights = rights.split(',')

        for r in rights:
            g.add_edge(left, r)

    # Solve
    image = to_image(g)
    oriented = orient_image(image)

    answer = oriented[TARGETS[INPUT_PATH]['answer']]
    print(*answer, sep=',')


## to_image() and helpers --------------------------------------------------------------------------

def to_image(g):
    '''
    Warning: Mutates the input graph
    '''
    image = BidirectionalMap()

    corners = find_corners(g)
    corners.sort()

    first = corners[0]
    second = sorted(g.get_neighbors(first))[0]

    to_image_helper(image, g, first, second, (0, 0))
    return image

def to_image_helper(image, g, first, second, offset):
    '''
    (Warning: Mutates the input graph)

    Adds the perimeter of the graph to the image, removes the perimeter from the graph, then calls
    to_image_helper() to do it again. (Will recurse until the rest of the image is drawn.)
    '''
    image_size = sqrt(g.order())  # image size = width = height
    if image_size == 1:
        image[first] = offset
        return
    perimeter = set(find_perimeter(g))
    perimeter_coordinates = list(generate_perimeter_coordinates(image_size, offset))

    vertex = first
    third = None  # The third vertex at this layer
    for pos in perimeter_coordinates:
        image[vertex] = pos

        is_third = pos == perimeter_coordinates[2]
        if is_third:
            third = vertex

        vertex = get_next_vertex(vertex, g, image, perimeter, second, pos == perimeter_coordinates[0], pos == perimeter_coordinates[-1])

    neighbors = g.get_neighbors(vertex)
    corner = sorted(w for w in neighbors if w not in perimeter)[0]
    neighbors = g.get_neighbors(corner)
    if image_size > 3:
        seconds = [w for w in neighbors if g.has_neighbor(third, w) and w not in perimeter]
        assert len(seconds) == 1
        second = seconds[0]
    else:
        second = None

    for v in perimeter:
        g.remove_vertex(v)

    next_offset = (offset[0] + 1, offset[1] + 1)
    to_image_helper(image, g, corner, second, next_offset)

def get_next_vertex(curr, g, image, perimeter, second, is_first, is_last):
    if is_first:
        return second
    if not is_last:
        neighbors = g.get_neighbors(curr)
        return sorted(w for w in neighbors if w in perimeter and not image.has(w))[0]
    else:
        assert is_last
        return curr

def generate_perimeter_coordinates(image_size, offset):
    R, C = offset
    for c in range(image_size):
        yield (R + 0, C + c)
    for r in range(1, image_size):
        yield (R + r, C + c)
    for c in range(c - 1, -1, -1):
        yield (R + r, C + c)
    for r in range(r - 1, 0, -1):
        yield (R + r, C + c)

def find_corners(g):
    result = []
    for v in g.vertex_list():
        if g.degree(v) == 2:
            result.append(v)
        else:
            assert g.degree(v) in [3, 4]
    return result

def find_perimeter(g):
    result = []
    for v in g.vertex_list():
        if g.degree(v) in [2, 3]:
            result.append(v)
        else:
            assert g.degree(v) == 4
    return result


## orient_image() and helpers ----------------------------------------------------------------------

def orient_image(image):
    dprint('Original image:')
    for light_id in ['1', '2', '3']:
        dprint(f'  Light {light_id} is at {image[light_id]}')
    dprint(f'  Offset 1 to 2 is: {subvec(image['2'], image['1'])}')

    dprint('Target:')
    target = TARGETS[INPUT_PATH]
    for light_id in ['1', '2', '3']:
        dprint(f'  Light {light_id} is at {target[light_id]}')
    dprint(f'  Offset 1 to 2 is: {subvec(target['2'], target['1'])}')

    if INPUT_PATH == 'ex':
        _ = image
        _ = transpose(_)
        _ = mirror_c(_)
        _ = translate_r(_, target['1'][0] - _['1'][0])
        _ = translate_c(_, target['1'][1] - _['1'][1])
        actual = _
    elif INPUT_PATH == 'in':
        _ = image
        _ = translate_r(_, target['1'][0] - _['1'][0])
        _ = translate_c(_, target['1'][1] - _['1'][1])
        actual = _
    else:
        1/0

    dprint('Actual')
    for light_id in ['1', '2', '3']:
        dprint(f'  Light {light_id} is at {actual[light_id]}')
        assert actual[light_id] == target[light_id]
    dprint(f'  Offset 1 to 2 is: {subvec(actual['2'], actual['1'])}')

    return actual

def transformation(coords_transformer):
    def transform(image, *args):
        result = BidirectionalMap()
        for k in image.keys():
            v = image[k]
            if isinstance(k, tuple):
                r, c = k
                new_coords = coords_transformer(r, c, *args)
                result[v] = new_coords
        return result
    return transform

mirror_r    = transformation(lambda r, c:         (-r, c))
mirror_c    = transformation(lambda r, c:         (r, -c))
transpose   = transformation(lambda r, c:         (c, r))
translate_r = transformation(lambda r, c, offset: (r + offset, c))
translate_c = transformation(lambda r, c, offset: (r, c + offset))

# Equivalent to e.g.

# def mirror_r(image):
#     result = BidirectionalMap()
#     for k in image.keys():
#         v = image[k]
#         if isinstance(k, tuple):
#             r, c = k
#             result[v] = (-r, c)
#     return result

# def translate_r(image, offset):
#     result = BidirectionalMap()
#     for k in image.keys():
#         v = image[k]
#         if isinstance(k, tuple):
#             r, c = k
#             result[v] = (r, c + offset)
#     return result


## Generic utilities -------------------------------------------------------------------------------

def sqrt(n):
    result = math.sqrt(n)
    result_int = int(result)
    assert abs(result - result_int) < 0.01
    return result_int

class Graph:
    def __init__(self):
        self.neighbors = collections.defaultdict(set)

    def add_edge(self, v, w):
        self.neighbors[v].add(w)
        self.neighbors[w].add(v)

    def vertex_list(self):
        return list(self.neighbors)

    def order(self):
        return len(self.neighbors)

    def degree(self, v):
        return len(self.neighbors[v])

    def remove_vertex(self, v):
        neighbors = self.neighbors[v]
        del self.neighbors[v]
        for w in neighbors:
            self.neighbors[w].remove(v)

    def get_neighbors(self, v):
        return list(self.neighbors[v])

    def has_neighbor(self, v, w):
        return v in self.neighbors[w]

class BidirectionalMap:
    def __init__(self):
        self._map = {}

    def __getitem__(self, a):
        return self._map[a]

    def __setitem__(self, a, b):
        assert a not in self._map
        assert b not in self._map
        self._map[a] = b
        self._map[b] = a

    def has(self, a):
        return a in self._map

    def keys(self):
        yield from self._map

def dprint(*args, **kwargs):
    if SHOW_DEBUG_LOGS:
        print(*args, **kwargs)

if __name__ == '__main__':
    main()
