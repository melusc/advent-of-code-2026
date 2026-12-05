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
from enum import Enum
from pathlib import Path
from queue import Queue
from typing import assert_never

import numpy as np

input = Path(__file__).parent / "input"
input = input.read_text().strip()

buttons_raw = input.split()


@dataclass(kw_only=True, frozen=True)
class ArithButton:
    class Type(Enum):
        mult = 1
        div = 2

    type: Type
    value: np.uint64


@dataclass(kw_only=True, frozen=True)
class AddDigitButton:
    value: np.uint64


@dataclass(kw_only=True, frozen=True)
class ReplaceDigitsButton:
    search: str
    replace: str


@dataclass(kw_only=True, frozen=True)
class SpecialButton:
    class Type(Enum):
        oct = 1
        bksp = 2

    type: Type


Button = ArithButton | AddDigitButton | ReplaceDigitsButton | SpecialButton

buttons: list[Button] = []

for button in buttons_raw:
    assert button.startswith("[")
    assert button.endswith("]")

    button = button[1:-1]

    if button.startswith(("*", "/")):
        assert len(button) == 2

        type = ArithButton.Type.mult if button.startswith("*") else ArithButton.Type.div
        buttons.append(ArithButton(type=type, value=np.uint64(button[1])))
    elif "->" in button:
        assert len(button) == 4

        buttons.append(ReplaceDigitsButton(search=button[0], replace=button[3]))

    elif button in ("oct", "bksp"):
        type = SpecialButton.Type.oct if button == "oct" else SpecialButton.Type.bksp

        buttons.append(SpecialButton(type=type))
    else:
        assert button.isnumeric()

        buttons.append(AddDigitButton(value=np.uint64(button)))


def apply_button(n: np.uint64, button: Button) -> np.uint64:
    match button:
        case ArithButton():
            if button.type == ArithButton.Type.mult:
                return n * button.value

            return n // button.value

        case AddDigitButton():
            return n * 10 + button.value
        case ReplaceDigitsButton():
            search = button.search
            replace = button.replace

            return np.uint64(str(n).replace(search, replace))

        case SpecialButton():
            if button.type == SpecialButton.Type.bksp:
                return n // 10

            return np.uint64(np.base_repr(n, base=8))  # ty: ignore[invalid-argument-type]

    assert_never(button)


def buttons_bfs(buttons: list[Button]):
    seen_any: set[np.uint64] = set()

    seen_depth_3: set[np.uint64] = set()

    queue: Queue[tuple[np.uint64, int]] = Queue()
    queue.put((np.uint64(0), 0))

    while queue.qsize() > 0:
        n, depth = queue.get()

        for button in buttons:
            n_next = apply_button(n, button)

            if depth == 2:
                seen_depth_3.add(n_next)

            if (
                depth >= 3 and 0 <= n_next <= 9999 and n_next not in seen_any
            ) or depth < 3:
                queue.put((n_next, depth + 1))

            if 0 <= n_next <= 9999:
                seen_any.add(n_next)

    return seen_any, seen_depth_3


seen_any, seen_depth_3 = buttons_bfs(buttons)

print("1:", sum(seen_depth_3))

print("2:", sum(seen_any))
