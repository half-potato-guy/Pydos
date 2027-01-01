import random
import time
import curses

width = 10
height = 20
FILLED = "filled"
EMPTY = 0

# Tetrominoes are four squares, hence '_tetr_is' as in tetra--greek for four
I = [(0, 1), (1, 1), (2, 1), (3, 1)]
O = [(1, 0), (2, 0), (1, 1), (2, 1)]
T = [(1, 0), (0, 1), (1, 1), (2, 1)]
S = [(1, 0), (2, 0), (0, 1), (1, 1)]
Z = [(0, 0), (1, 0), (1, 1), (2, 1)]
J = [(0, 0), (0, 1), (1, 1), (2, 1)]
L = [(2, 0), (0, 1), (1, 1), (2, 1)]

blocks = [I, O, T, S, Z, J, L]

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
    if direction == 'e':    # Clockwise
        return [(2 - y, x) for x, y in piece]
    elif direction == 'q':  # Counter-clockwise
        return [(y, 2 - x) for x, y in piece]
    return piece

def init():
    grid = [[EMPTY for _ in range(width)] for _ in range(height)]
    active_piece = random.choice(blocks)
    piece_x = 3
    piece_y = 0
    game_over = False
    return grid, active_piece, piece_x, piece_y, game_over

def _game_loop(stdscr):

    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(50)

    grid, active_piece, piece_x, piece_y, game_over = init()
    last_drop = time.time()

    while not game_over:
        # 1. RENDER like Electronika 60 ASCII
        temp_grid = [row[:] for row in grid]
        for x, y in active_piece:
            if 0 <= piece_y + y < height and 0 <= piece_x + x < width:
                temp_grid[piece_y + y][piece_x + x] = FILLED

        stdscr.erase()
        for r_idx, row in enumerate(temp_grid):
            line = "<!" + "".join("[]" if cell == FILLED else " ." for cell in row) + "!>"
            stdscr.addstr(r_idx, 0, line)

        stdscr.addstr(height, 0, "<!====================!>")
        stdscr.addstr(height + 1, 0, r"  \/\/\/\/\/\/\/\/\/\/ ")
        stdscr.addstr(height + 3, 0, "[A]Left [D]Right [S]Drop [W]Hard [Q/E]Turn")
        stdscr.refresh()

        key_code = stdscr.getch()
        if key_code != -1:
            key = chr(key_code).lower()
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
                last_drop = 0

        if time.time() - last_drop >= 0.4:
            last_drop = time.time()
            if can_move(grid, active_piece, piece_x, piece_y + 1):
                piece_y += 1
            else:
                for x, y in active_piece:
                    if piece_y + y >= 0:
                        grid[piece_y + y][piece_x + x] = FILLED

                for row in range(height):
                    if all(cell == FILLED for cell in grid[row]):
                        del grid[row]
                        grid.insert(0, [EMPTY for _ in range(width)])

                active_piece = random.choice(blocks)
                piece_x = 3
                piece_y = 0
                if not can_move(grid, active_piece, piece_x, piece_y):
                    game_over = True

    stdscr.nodelay(False)
    stdscr.addstr(height + 5, 0, "GAME OVER! Press any key to exit.")
    stdscr.getch()

def main():
    curses.wrapper(_game_loop)

if __name__ == "__main__":
    main()
