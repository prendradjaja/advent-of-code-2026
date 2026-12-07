#!/usr/bin/env python3
'''
Usage:
    ./a.py PATH_TO_INPUT_FILE
    ./b.py PATH_TO_INPUT_FILE
'''

import sys
import collections


def main():
    # Parse and build graph
    g = Graph()
    for line in open(sys.argv[1]).read().splitlines():
        left, rights = line.split('-')
        rights = rights.split(',')

        for r in rights:
            g.add_edge(left, r)

    # Solve
    while g.order() > 1:
        perimeter = find_perimeter(g)
        for v in perimeter:
            g.remove_vertex(v)

    answer = g.vertex_list()[0]
    print(answer)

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


if __name__ == '__main__':
    main()
