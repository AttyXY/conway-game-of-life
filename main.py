import argparse
import copy

class Conway:
    def __init__(self, width: int, height: int, grid: list[list[int]]):
        self.width = width
        self.height = height
        if not grid:
            self.grid = [[1 for _ in range(width)] for _ in range(height)]
        else:
            self.grid = grid

    def count_neighbours(self, x: int, y: int) -> int:
        def is_out_of_grid(x, y):
            return not (0 <= x < self.width and 0 <= y < self.height)
        def is_alive(x, y):
            return self.grid[x][y] == 1

        left = (x - 1, y)
        right = (x + 1, y)
        down = (x, y - 1)
        up = (x, y + 1)
        up_left = (x - 1, y + 1)
        up_right = (x + 1, y + 1)
        down_left = (x - 1, y - 1)
        down_right = (x + 1, y - 1)
        alive_neighbours = 0
        for neighbour_x, neighbour_y in (left, right, down, up, up_left, up_right, down_left, down_right):
            if not is_out_of_grid(neighbour_x, neighbour_y) and is_alive(neighbour_x, neighbour_y):
                alive_neighbours += 1
        return alive_neighbours

    def __repr__(self):
        pretty_grid = ""
        for x in range(self.width):
            for y in range(self.height):
                if self.grid[x][y] == 1:
                    pretty_grid += "X"
                else:
                    pretty_grid += "."
            pretty_grid += "\n"
        return pretty_grid

    def update_grid(self):
        new_grid = copy.deepcopy(self.grid)
        for x in range(self.width):
            for y in range(self.height):
                alive_neighbours = self.count_neighbours(x, y)
                if alive_neighbours == 3 and self.grid[x][y] == 0:
                    new_grid[x][y] = 1 # birth
                elif (alive_neighbours > 3 or alive_neighbours < 2) and self.grid[x][y] == 1:
                    new_grid[x][y] = 0 # death
                # else survival
        # print(f"Old grid:\n {self}")
        # print(f"New grid:\n {self}")
        self.grid = new_grid



def get_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="")
    parser.add_argument(
        "--width",
        default=5,
    )
    parser.add_argument(
        "--height",
        default=5,
    )
    return parser

import sys
import time

CLEAR_SCREEN = "\033[H\033[2J"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"

def animate(conway: Conway, steps: int, delay: float = 0.1) -> None:
    sys.stdout.write(HIDE_CURSOR)
    try:
        for _ in range(steps):
            sys.stdout.write(CLEAR_SCREEN + str(conway))
            sys.stdout.flush()
            time.sleep(delay)
            conway.update_grid()
    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()


import curses

def edit_grid(stdscr, width: int, height: int) -> list[list[int]]:
    grid = [[0 for _ in range(height)] for _ in range(width)]
    row, col = 0, 0
    while True:
        stdscr.erase()
        for x in range(width):
            for y in range(height):
                stdscr.addch(x, y, "X" if grid[x][y] else ".")
        stdscr.move(row, col)
        key = stdscr.getch()
        if key == curses.KEY_UP:
            row = max(0, row - 1)
        elif key == curses.KEY_DOWN:
            row = min(width - 1, row + 1)
        elif key == curses.KEY_LEFT:
            col = max(0, col - 1)
        elif key == curses.KEY_RIGHT:
            col = min(height - 1, col + 1)
        elif key == ord(" "):
            grid[row][col] ^= 1
        elif key in (10, 13):
            return grid

# in main():


def main() -> None:
    parser = get_parser()
    args = parser.parse_args()
    width, height = int(args.width), int(args.height)
    grid = curses.wrapper(edit_grid, width, height)
    c = Conway(width, height, grid)
    # print("Init test")
    # c = Conway(args.width, args.height, [])
    # c.update_grid()

    # print("Birth one")
    # one_birth = [[0, 1], [1, 1]] # top left should come alive
    # c = Conway(2, 2, one_birth)
    # c.update_grid()

    # c = Conway(20, 20, [[0 for _ in range(20)] for _ in range(20)])
    # c.grid[0][1] = 1
    # c.grid[1][2] = 1
    # c.grid[2][0] = 1
    # c.grid[2][1] = 1
    # c.grid[2][2] = 1
    animate(c, 100)
    # for _ in range(20):
    #     c.update_grid()


if __name__ == "__main__":
    main()
