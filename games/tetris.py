import random
import time
import sys
import os
from utils.ui import clear_screen

if os.name == 'nt':
    import msvcrt
    def read_key_non_blocking():
        if msvcrt.kbhit():
            return msvcrt.getch().decode('utf-8', errors='ignore').lower()
        return None
else:
    import select
    import tty
    import termios
    def read_key_non_blocking():
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read(1).lower()
        return None

width = 10
height = 20
FILLED = "filled"
EMPTY = 0

I = [(0, 1), (1, 1), (2, 1), (3, 1)]
O = [(1, 0), (2, 0), (1, 1), (2, 1)]
T = [(1, 0), (0, 1), (1, 1), (2, 1)]
S = [(1, 0), (2, 0), (0, 1), (1, 1)]
Z = [(0, 0), (1, 0), (1, 1), (2, 1)]
J = [(0, 0), (0, 1), (1, 1), (2, 1)]
L = [(2, 0), (0, 1), (1, 1), (2, 1)]

blocks = [I, O, T, S, Z, J, L]
# Each block is 4 squares, hence '_tetr_is' tetr being tetra--greek for four.

def can_move(grid, piece, target_x, target_y):
    for x, y in piece:
        nx = target_x + x
        ny = target_y + y
        if nx < 0 or nx >= width or ny >= height:
            return False
        if ny >= 0 and grid[ny][nx] == FILLED:
            return False
    return True

def rotate_90(piece, direction):
    if direction == 'e':    # Clockwise: (x, y) -> (2 - y, x)
        return [(2 - y, x) for x, y in piece]
    elif direction == 'q':  # Counter-clockwise: (x, y) -> (y, 2 - x)
        return [(y, 2 - x) for x, y in piece]
    return piece

def init():
    grid = [[EMPTY for _ in range(width)] for _ in range(height)]
    active_piece = random.choice(blocks)
    piece_x = 3
    piece_y = 0
    game_over = False
    return grid, active_piece, piece_x, piece_y, game_over

def main():
    grid, active_piece, piece_x, piece_y, game_over = init()

    while not game_over:
        # 1. RENDER like Electronika 60 ASCII
        temp_grid = [row[:] for row in grid]

        for x, y in active_piece:
            if 0 <= piece_y + y < len(temp_grid) and 0 <= piece_x + x < len(temp_grid[0]):
                temp_grid[piece_y + y][piece_x + x] = FILLED

        clear_screen()
        for row in temp_grid:
            print("<!", end="")
            for cell in row:
                if cell == FILLED:
                    print("[]", end="")
                else:
                    print(" .", end="")
            print("!>")
        print("<!====================!>")
        print(r"  \/\/\/\/\/\/\/\/\/\/ ")
        print("\n[A] Left  [D] Right  [S] Soft Drop  [W] Hard Drop  [Q/E] Turn")

        # 2. HANDLE INPUT (WASD + Q/E)
        key = read_key_non_blocking()
        if key == 'a' and can_move(grid, active_piece, piece_x - 1, piece_y):
            piece_x -= 1
        elif key == 'd' and can_move(grid, active_piece, piece_x + 1, piece_y):
            piece_x += 1
        elif key in ('q', 'e'):
            rotated_piece = rotate_90(active_piece, key)
            if can_move(grid, rotated_piece, piece_x, piece_y):
                active_piece = rotated_piece
        elif key == 's' and can_move(grid, active_piece, piece_x, piece_y + 1):
            piece_y += 1
        elif key == 'w':
            while can_move(grid, active_piece, piece_x, piece_y + 1):
                piece_y += 1

        # 3. APPLY GRAVITY
        if can_move(grid, active_piece, piece_x, piece_y + 1):
            piece_y += 1
        else:
            # Lock piece into permanent grid
            for x, y in active_piece:
                if piece_y + y >= 0:
                    grid[piece_y + y][piece_x + x] = FILLED

            # Clear full rows
            for row in range(height):
                if all(cell == FILLED for cell in grid[row]):
                    del grid[row]
                    grid.insert(0, [EMPTY for _ in range(width)])

            # Spawn next piece
            active_piece = random.choice(blocks)
            piece_x = 3
            piece_y = 0
            if not can_move(grid, active_piece, piece_x, piece_y):
                game_over = True

        time.sleep(0.4)

    print("\nGAME OVER!")

if __name__ == "__main__":
    # On Unix/Mobile terminals, cbreak mode allows single keypresses without hitting Enter
    if os.name != 'nt' and sys.stdin.isatty():
        old_settings = termios.tcgetattr(sys.stdin)
        try:
            tty.setcbreak(sys.stdin.fileno())
            main()
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
    else:
        main()