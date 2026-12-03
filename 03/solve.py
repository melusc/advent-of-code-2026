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

from pathlib import Path

input = Path(__file__).parent / "input"

map: list[list[bool]] = [
    [c == "#" for c in line if c in ("#", ".")]
    for line in input.read_text().splitlines()
]

squares = 0

for y, row in enumerate(map):
    for x in range(len(row)):
        if not row[x]:
            continue

        for x2 in range(x + 1, len(row)):
            if not row[x2]:
                continue

            w = x2 - x
            y2 = y + w
            if y2 >= len(map):
                continue

            if map[y2][x] and map[y2][x2]:
                squares += 1


print("1:", squares)

squares = 0

for y, row in enumerate(map):
    for x in range(len(row)):
        if not row[x]:
            continue

        for y2 in range(y, len(map)):
            row2 = map[y2]

            for x2 in range(x + 1, len(row2)):
                if not row2[x2]:
                    continue

                dx = x2 - x
                dy = y2 - y

                y3, x3 = y + dx, x - dy
                y4, x4 = y2 + dx, x2 - dy

                if x3 < 0 or y4 >= len(map):
                    continue

                if map[y3][x3] and map[y4][x4]:
                    squares += 1

print("2:", squares)
