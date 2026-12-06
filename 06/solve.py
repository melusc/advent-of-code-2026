# This file is part of advent-of-code-2026. It contains solutions
# to adventofcode.com's 2026 problems.
# Copyright (C) 2026, Luca Schnellmann <oss@lusc.ch>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

from dataclasses import dataclass
from pathlib import Path
from queue import Queue

input = Path(__file__).parent / "input"

graph: dict[int, set[int]] = {}
distances: dict[int, list[int]] = {}

with input.open() as f:
    for line in f:
        line = line.strip()

        left, right = line.split("-")
        left = int(left.strip())
        right = right.strip()

        graph.setdefault(left, set())
        for light in right.split(","):
            light = int(light.strip())

            graph[left].add(light)
            graph.setdefault(light, set()).add(left)


@dataclass(kw_only=True, frozen=True)
class DistancesQueueItem:
    v: int
    d: int


def add_distances(i: int, v: int):
    queue = Queue[DistancesQueueItem]()
    queued = set[int]()

    queue.put(DistancesQueueItem(v=v, d=0))
    queued.add(v)

    while queue.qsize() > 0:
        next = queue.get()

        d = distances.setdefault(next.v, [-1] * 4)
        assert d[i] == -1
        d[i] = next.d

        for n in graph[next.v]:
            if n in queued:
                continue

            if n not in distances or distances[n][i] == -1:
                queue.put(DistancesQueueItem(v=n, d=next.d + 1))
                queued.add(n)


i = 0

corners: list[int] = []

for v, n in graph.items():
    if len(n) == 2:
        add_distances(i, v)

        i += 1

        corners.append(v)

assert i == 4

for v, d in distances.items():
    assert -1 not in distances

    if d[0] == d[1] == d[2] == d[3]:
        print("1:", v)

POINTS = ((47, 30), (29, 59), (56, 35))

for corner in corners:
    for flip in (False, True):
        grid = dict[int, tuple[int, int]]()
        grid[corner] = (0, 0)

        u, v = graph[corner]
        if flip:
            u, v = v, u

        i = 1
        while u not in corners:
            grid[u] = (i, 0)
            i += 1
            neighbours = graph[u]

            for neighbour in neighbours:
                if len(graph[neighbour]) <= 3 and neighbour not in grid:
                    u = neighbour
                    break

        i = 1
        while v not in corners:
            grid[v] = (0, i)
            i += 1
            neighbours = graph[v]

            for neighbour in neighbours:
                if len(graph[neighbour]) <= 3 and neighbour not in grid:
                    v = neighbour
                    break

        queue = Queue[int]()
        queued = set[int]()

        u, v = graph[corner]
        for n in graph[u].union(graph[v]):
            if n not in grid:
                queue.put(n)
                queued.add(n)

        while queue.qsize() > 0:
            n = queue.get()
            neighbours = graph[n]
            inside = {v for v in neighbours if v in grid}
            outside = {v for v in neighbours if v not in grid}

            min_x = min(grid[v][0] for v in inside)
            min_y = min(grid[v][1] for v in inside)
            grid[n] = (min_x + 1, min_y + 1)

            for neighbour in outside:
                if neighbour not in queued:
                    queue.put(neighbour)
                    queued.add(neighbour)

        offset1 = (47 - grid[1][0], 30 - grid[1][1])
        offset2 = (29 - grid[2][0], 59 - grid[2][1])
        offset3 = (56 - grid[3][0], 35 - grid[3][1])

        if offset1 == offset2 == offset3:
            print(f"2: {grid[2026][0] + offset1[0]},{grid[2026][1] + offset1[1]}")
