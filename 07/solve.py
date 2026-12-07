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


@dataclass(kw_only=True, frozen=True)
class AbsolutePosition:
    name: str
    x: int
    y: int


@dataclass(kw_only=True, frozen=True)
class RelativePosition:
    name: str
    to: str
    x: int
    y: int


@dataclass(kw_only=True, frozen=True)
class BetweenPosition:
    name: str
    to: tuple[str, str]


@dataclass(kw_only=True, frozen=True)
class ReverseBetweenPosition:
    name: str
    other_outside: str
    middle: str


Position = (
    AbsolutePosition | RelativePosition | BetweenPosition | ReverseBetweenPosition
)

graph = dict[str, list[Position]]()


def parse_coords(coords: str):
    x, y = coords.split(",")
    return int(x.lstrip("+")), int(y.lstrip("+"))


with input.open() as f:
    for line in f:
        line = line.strip()
        tokens = line.split()
        name = tokens[0]
        graph.setdefault(name, [])

        if "is between" in line:
            name, _, _, to1, _, to2 = tokens

            graph[name].append(BetweenPosition(name=name, to=(to1, to2)))
            graph.setdefault(to1, []).append(
                ReverseBetweenPosition(name=to1, other_outside=to2, middle=name)
            )
            graph.setdefault(to2, []).append(
                ReverseBetweenPosition(name=to2, other_outside=to1, middle=name)
            )
        elif "from" in tokens:
            name, _, coords, _, to = tokens

            x, y = parse_coords(coords)
            graph[name].append(RelativePosition(name=name, to=to, x=x, y=y))
            graph.setdefault(to, []).append(
                RelativePosition(name=to, to=name, x=-x, y=-y)
            )
        else:
            assert "is at" in line

            name, _, _, coords = tokens
            x, y = parse_coords(coords)
            graph[name].append(AbsolutePosition(name=name, x=x, y=y))

positions = dict[str, tuple[int, int]]()


def resolve_position(name: str) -> tuple[int, int]:
    queue = Queue[Position]()
    queued = set[Position]()
    waiting_on: dict[str, set[Position]] = {}

    for item in graph[name]:
        queue.put(item)
        queued.add(item)

    def depend(p: Position, depends: str):
        waiting_on.setdefault(depends, set()).add(p)

        for item in graph[depends]:
            if item not in queued:
                queue.put(item)
                queued.add(item)

    while queue.qsize() > 0 and name not in positions:
        n = queue.get()
        queued.remove(n)

        if n.name in positions:
            continue

        match n:
            case AbsolutePosition():
                positions[n.name] = n.x, n.y

            case RelativePosition():
                if n.to in positions:
                    positions[n.name] = (
                        positions[n.to][0] + n.x,
                        positions[n.to][1] + n.y,
                    )
                else:
                    depend(n, n.to)
            case BetweenPosition():
                if n.to[0] in positions and n.to[1] in positions:
                    p0 = positions[n.to[0]]
                    p1 = positions[n.to[1]]
                    positions[n.name] = (p0[0] + p1[0]) // 2, (p0[1] + p1[1]) // 2
                else:
                    if n.to[0] not in positions:
                        depend(n, n.to[0])
                    if n.to[1] not in positions:
                        depend(n, n.to[1])
            case ReverseBetweenPosition():
                if n.middle in positions and n.other_outside in positions:
                    pm = positions[n.middle]
                    po = positions[n.other_outside]
                    positions[n.name] = 2 * pm[0] - po[0], 2 * pm[1] - po[1]
                else:
                    if n.middle not in positions:
                        depend(n, n.middle)
                    if n.other_outside not in positions:
                        depend(n, n.other_outside)

        if n.name in positions:
            for item in waiting_on[n.name]:
                if item not in queued:
                    queue.put(item)
                    queued.add(item)

            waiting_on[n.name].clear()

    return positions[name]


shovel_pos = resolve_position("SHOVEL")
print(f"1: {shovel_pos[0]},{shovel_pos[1]}")

x_pos = resolve_position("X")
print(f"2: {x_pos[0]},{x_pos[1]}")
