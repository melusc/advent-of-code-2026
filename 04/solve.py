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

from itertools import count
from pathlib import Path

input = Path(__file__).parent / "input"


with input.open() as f:
    barcodes = [line.strip() for line in f]

colours = "roybgv"


def min_print(barcode: str):
    for length in count(start=1):
        slots = ["?" for _ in range(length)]
        is_match = True

        for i, c in enumerate(barcode):
            if c == "?":
                continue

            if slots[i % length] == "?":
                slots[i % length] = c
            elif slots[i % length] != c:
                is_match = False
                break

        if is_match:
            return "".join(slots)


min_sum = sum(len(min_print(barcode)) for barcode in barcodes)
print("1:", min_sum)

min_one = min_print("".join(barcodes))
print("2:", len(min_one))
