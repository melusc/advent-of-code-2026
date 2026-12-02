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
input = input.read_text().strip()

codes = ("r", "o", "y", "g", "b", "v")


def calculate_distance(program: str):
    input = [codes.index(c) for c in program]

    distance = 0
    pos_col = 0

    for c in input:
        if c == pos_col:
            distance += len(codes)
        else:
            distance += (c - pos_col + len(codes)) % len(codes)

        pos_col = c

    return distance


print("1:", calculate_distance(input))


# sort r first then remaining in descending order
# so r<v<b<g<y<o
def sorter(x: str):
    c = codes.index(x)

    return 0 if c == 0 else len(codes) - c


print("2:", calculate_distance("".join(sorted(input, key=sorter))))
