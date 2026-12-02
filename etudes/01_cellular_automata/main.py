import random
from time import sleep
import subprocess
from typing import Literal
import shutil
import sys


def clear_terminal(clear_command: Literal["clear", "cls"]) -> None:
    subprocess.run(clear_command, shell=True)


def print_flatland(flatland: list[list[int]]) -> None:
    characters = " X"
    out = ""
    for row in flatland:
        out += "".join(characters[column] for column in row) + "\n"
    print(out.strip("\n"), end=None)


def simulate(flatland: list[list[int]]) -> list[list[int]]:
    width, height = len(flatland[0]), len(flatland)
    new_flatland = []

    for y in range(height):
        new_row = []
        for x in range(width):
            current = flatland[y][x]
            neighbours = -1 if current else 0
            for dy in (-1, 0, 1):
                ny = y + dy
                if not (0 <= ny < height):
                    continue
                for dx in (-1, 0, 1):
                    nx = x + dx
                    if not (0 <= nx < width):
                        continue
                    neighbours += flatland[ny][nx]
            if current:
                if 2 <= neighbours <= 3:
                    new_row.append(1)
                else:
                    new_row.append(0)
            else:
                new_row.append(1 * (neighbours == 3))

        new_flatland.append(new_row)

    return new_flatland


if __name__ == "__main__":
    if sys.platform in ("linux", "darwin"):
        CLEAR = "clear"
    elif sys.platform == "win32":
        CLEAR = "cls"
    else:
        print("Platfrom not supported", file=sys.stderr)
        exit(1)

    WIDTH, HEIGHT = shutil.get_terminal_size()
    FRAMERATE = 3
    flatland = [
        [1 if random.randint(0, 100) < 30 else 0 for _ in range(WIDTH)]
        for _ in range(HEIGHT)
    ]
    """
    # A clasic starting flatland
    flatland = [[0] * WIDTH for _ in range(HEIGHT)]
    flatland[HEIGHT // 2] = (
        ([0] * (WIDTH // 2))
        + [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1]
        + [0] * (WIDTH - 15 - (WIDTH // 2))
    )
    """

    for i in range(100):
        print_flatland(flatland)
        flatland = simulate(flatland)
        sleep(1 / FRAMERATE)
        clear_terminal(CLEAR)

