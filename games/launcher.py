from games import minesweeper
from games import tetris
GAME_MENU = {
    "mines" : ("Minesweeper", "Classic 8x8 grid stragy-luck game", minesweeper.play),
    "tetris" : ("Tetris", "made to look similar to on Electronika 60", tetris.main),
    # add more games like:
    # "key" : ("display name", "description", command)
}

def open_menu(args=None):
    if args:
        choice = args[0].lower()
        if choice in GAME_MENU:
            GAME_MENU[choice][2](args[1:])
            return
        print(f"Game '{choice}' not found.\n")

    while True:
        print("\n========================================")
        print("           PYDOS       ARCADE           ")
        print("========================================")
        for key, (title, desc, _) in GAME_MENU.items():
            print(f"  {key:<10} - {title}: {desc}")
        print("  q          - Return to PyDOS prompt")
        print("========================================")

        selection = input("Select a game to play: ").strip().lower()

        if selection in ("q", "quit", "exit"):
            print()
            break
        elif selection in GAME_MENU:
            # Launch the selected game's play() function
            GAME_MENU[selection][2]()
        else:
            print("Invalid selection. Type a game name from the list or 'q' to exit.")
