#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
import collections
import math


def main():
    # Parse and build graph
    g = Graph()
    for line in open(sys.argv[1]).read().splitlines():
        left, rights = line.split('-')
        rights = rights.split(',')

        for r in rights:
            g.add_edge(left, r)

    # # Part 1
    # while g.order() > 1:
    #     perimeter = find_perimeter(g)
    #     for v in perimeter:
    #         g.remove_vertex(v)
    # answer = g.vertex_list()[0]
    # print(answer)

    to_image(g)

def to_image(g):
    '''
    Warning: Mutates the input graph
    '''
    image = BidirectionalMap()

    corners = find_corners(g)
    corners.sort()

    first = corners[0]
    second = sorted(g.get_neighbors(first))[0]

    add_layer_to_image(image, g, first, second, (0, 0))

def add_layer_to_image(image, g, first, second, offset):
    '''
    Warning: Mutates the input graph
    '''
    image_size = sqrt(g.order())  # size = width = height
    print('Adding perimeter from', image_size)
    # assert image_size > 1  # todo If we need the image_size == 1 case, then we'll maybe need to add some special-casing so `third` handling doesn't fail
    if image_size == 1:
        image.set(first, offset)
        print(len(image._map) // 2)
        return
    perimeter = set(find_perimeter(g))
    perimeter_coordinates = list(generate_perimeter_coordinates(image_size, offset))

    vertex = first
    third = None  # The third vertex at this layer
    for pos in perimeter_coordinates:
        # print(pos)
        image.set(vertex, pos)

        is_third = pos == perimeter_coordinates[2]
        if is_third:
            third = vertex

        vertex = get_next_vertex(vertex, g, image, perimeter, second, pos == perimeter_coordinates[0], pos == perimeter_coordinates[-1])

    print(len(image._map) // 2)

    # TODO Implement add_nth_layer_to_image(image, g, corner, second)
    # Here's what we'll call it with...
    neighbors = g.get_neighbors(vertex)
    corner = sorted(w for w in neighbors if w not in perimeter)[0]
    # print(f'{corner=}')
    neighbors = g.get_neighbors(corner)
    if image_size > 3:
        seconds = [w for w in neighbors if g.has_neighbor(third, w) and w not in perimeter]
        assert len(seconds) == 1
        second = seconds[0]
        # print(f'{second=}')
    else:
        second = None

    for v in perimeter:
        g.remove_vertex(v)

    next_offset = (offset[0] + 1, offset[1] + 1)
    add_layer_to_image(image, g, corner, second, next_offset)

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

def sqrt(n):
    result = math.sqrt(n)
    result_int = int(result)
    assert abs(result - result_int) < 0.01
    return result_int

def find_corners(g):
    result = []
    for v in g.vertex_list():
        if g.degree(v) == 2:
            result.append(v)
        else:
            assert g.degree(v) in [3, 4]
    return result

def find_perimeter(g):
    # Because we know the lights are a square grid and each light is connected
    # to its orthogonal neighbors, we know there is a "perimeter" to the grid,
    # and we can find it like so:
    result = []
    for v in g.vertex_list():
        if g.degree(v) in [2, 3]:
            result.append(v)
        else:
            assert g.degree(v) == 4
    return result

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

    def set(self, a, b):
        assert a not in self._map
        assert b not in self._map
        self._map[a] = b
        self._map[b] = a

    def has(self, a):
        return a in self._map

if __name__ == '__main__':
    main()
