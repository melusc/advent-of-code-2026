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

counts = {}


with input.open("r") as f:
    for line in f:
        line = int(line.strip())
        if line in counts:
            counts[line] += 1
        else:
            counts[line] = 1

counts_top = sorted(counts.items(), key=lambda item: item[1], reverse=True)
res = 1
for i in range(3):
    res *= counts_top[i][0]

print("1:", res)

res = 1
for i in range(-3, 0):
    res *= counts_top[i][0]
print("2:", res)
