from heapq import heappop, heappush
from itertools import count
from math import inf
import re
import sys


def dijkstra(G, u):
    cnt, dist = count(), {u: 0}
    heap = [(0, next(cnt), u)]
    while heap:
        d, _, t = heappop(heap)
        if d != dist[t]:
            continue
        for v, w in G[t].items():
            if d + w < dist.get(v, inf):
                dist[v] = d + w
                heappush(heap, (d + w, next(cnt), v))
    return dist


def compress(G, size):
    res, seen, bound = {}, set(), (0, size - 1)
    for v in G:
        if v in seen:
            continue
        seen.add(v)
        st, ports = [v], []
        while st:
            u = st.pop()
            if u.real in bound or u.imag in bound:
                ports.append(u)
            for t in G[u]:
                if t not in seen:
                    seen.add(t)
                    st.append(t)
        if len(ports) == 1:
            u = ports[0]
            if u.real in bound and u.imag in bound:
                res[u] = {}
        if len(ports) < 2:
            continue
        for u in ports:
            dist = dijkstra(G, u)
            res[u] = {
                v: dist[v]
                for v in ports
                if v != u
            }
    return res


parts = re.split(r'Room "(.)":\s*', sys.stdin.read().strip())
tpls, rooms = {}, {}
for name, body in zip(parts[1::2], parts[2::2]):
    a, b = re.split(r"\n\s*\n", body.strip())
    tpls[name] = a.split()
    rooms[name] = b.split()
size = len(rooms['T'])
graphs = {}
for name, grid in rooms.items():
    G = {
        complex(x, y): {}
        for y, row in enumerate(grid)
        for x, c in enumerate(row)
        if c == '.'
    }
    for v in G:
        for dv in {1, -1, 1j, -1j}:
            if v + dv in G:
                G[v][v + dv] = 1

    graphs[name] = compress(G, size)
for _ in range(9):
    nxt = {}
    for name, grid in tpls.items():
        G = {}
        for y, row in enumerate(grid):
            for x, c in enumerate(row):
                off = size * complex(x, y)
                for u, adj in graphs[c].items():
                    G[u + off] = {
                        v + off: w
                        for v, w in adj.items()
                    }
        for u in G:
            if u.real % size == size - 1 and u + 1 in G:
                G[u][u + 1] = G[u + 1][u] = 1
            if u.imag % size == size - 1 and u + 1j in G:
                G[u][u + 1j] = G[u + 1j][u] = 1
        nxt[name] = compress(G, size * len(grid))
    graphs = nxt
    size *= len(tpls['T'])

print(min(
    w
    for u, adj in graphs['T'].items()
    if u.real == 0
    for v, w in adj.items()
    if v.real == size - 1
))
