import os
import random
import shlex


def play(args=None):
    rows = 8
    cols = 8
    num_mines = 10

    grid_mines = [[0 for _ in range(cols)] for _ in range(rows)]
    grid_visible = [["HIDDEN" for _ in range(cols)] for _ in range(rows)]
    first_move = True
    game_over = False

    while not game_over:
        draw_board(grid_visible, grid_mines)

        if check_win(grid_visible, num_mines):
            print("\nYOU WIN! :)")
            input("Press Enter to return to PyDOS...")
            break

        raw_input = input("\nAction (r row col / f row col / q): ").strip()
        if not raw_input:
            continue

        arg = shlex.split(raw_input)
        act = arg[0].lower()

        if act == "q":
            break

        # Validate input format and 1-8 bounds
        if len(arg) < 3 or not arg[1].isdigit() or not arg[2].isdigit():
            continue

        row_in = int(arg[1])
        col_in = int(arg[2])

        if row_in < 1 or row_in > rows or col_in < 1 or col_in > cols:
            continue

        # Convert 1-8 player coordinates to 0-7 grid indexes
        row = row_in - 1
        col = col_in - 1

        if act == "f":
            if grid_visible[row][col] == "HIDDEN":
                grid_visible[row][col] = "FLAGGED"
            elif grid_visible[row][col] == "FLAGGED":
                grid_visible[row][col] = "HIDDEN"

        elif act == "r":
            if grid_visible[row][col] == "FLAGGED":
                continue

            if first_move:
                place_mines(grid_mines, num_mines, safe_row=row, safe_col=col)
                calculate_neighbor_counts(grid_mines)
                first_move = False

            if grid_mines[row][col] == "MINE":
                # Reveal all mines on loss
                for r in range(rows):
                    for c in range(cols):
                        if grid_mines[r][c] == "MINE":
                            grid_visible[r][c] = "REVEALED"
                draw_board(grid_visible, grid_mines)
                print("\nBOOM! GAME OVER.")
                input("Press Enter to return to PyDOS...")
                game_over = True
            else:
                flood_reveal(grid_visible, grid_mines, row, col)


def place_mines(grid_mines, num_mines, safe_row, safe_col):
    rows = len(grid_mines)
    cols = len(grid_mines[0])
    placed = 0

    while placed < num_mines:
        r = random.randint(0, rows - 1)
        c = random.randint(0, cols - 1)
        if (r, c) != (safe_row, safe_col) and grid_mines[r][c] != "MINE":
            grid_mines[r][c] = "MINE"
            placed += 1


def calculate_neighbor_counts(grid_mines):
    rows = len(grid_mines)
    cols = len(grid_mines[0])

    for r in range(rows):
        for c in range(cols):
            if grid_mines[r][c] == "MINE":
                continue

            count = 0
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid_mines[nr][nc] == "MINE":
                            count += 1
            grid_mines[r][c] = count


def flood_reveal(grid_visible, grid_mines, r, c):
    rows = len(grid_mines)
    cols = len(grid_mines[0])

    if r < 0 or r >= rows or c < 0 or c >= cols:
        return
    if grid_visible[r][c] != "HIDDEN":
        return

    grid_visible[r][c] = "REVEALED"

    if grid_mines[r][c] == 0:
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                flood_reveal(grid_visible, grid_mines, r + dr, c + dc)


def check_win(grid_visible, num_mines):
    rows = len(grid_visible)
    cols = len(grid_visible[0])
    total_revealed = 0

    for r in range(rows):
        for c in range(cols):
            if grid_visible[r][c] == "REVEALED":
                total_revealed += 1

    return total_revealed == (rows * cols) - num_mines


def draw_board(grid_visible, grid_mines):
    os.system("clear")
    rows = len(grid_visible)
    cols = len(grid_visible[0])

    print("=== PYDOS MINESWEEPER (10 MINES) ===\n")
    # Print 1-8 column headers
    header = "    " + " ".join(str(c + 1) for c in range(cols))
    print(header)
    print("   +" + "-" * (cols * 2))

    for r in range(rows):
        row_cells = []
        for c in range(cols):
            state = grid_visible[r][c]
            if state == "HIDDEN":
                row_cells.append(".")
            elif state == "FLAGGED":
                row_cells.append("F")
            elif state == "REVEALED":
                val = grid_mines[r][c]
                if val == "MINE":
                    row_cells.append("*")
                elif val == 0:
                    row_cells.append(" ")
                else:
                    row_cells.append(str(val))
        print(f" {r + 1} | " + " ".join(row_cells))
