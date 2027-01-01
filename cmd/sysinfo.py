import os
import platform
from datetime import datetime


def show_version(args):
    """PyDOS VERSION command."""
    print("\nPyDOS v1.00?,?\n")
            

def show_date(args):
    """PyDOS DATE command."""
    now = datetime.now()
    # Formats like: Current date is Thu 12-31-2026
    print(f"Current date is {now.strftime('%a %m-%d-%Y')}")


def show_time(args):
    """PyDOS TIME command."""
    now = datetime.now()
    # Formats like: Current time is 12:55:00.00
    centiseconds = now.microsecond // 10000
    print(f"Current time is {now.strftime('%H:%M:%S')}.{centiseconds:02d}")


def show_help(args):
    """Lists all available PyDOS commands and games."""
    print("\nFor more information on a specific command, type HELP command-name")
    print("CLS        Clears the screen.")
    print("DATE       Displays the date.")
    print("DIR        Displays a list of files and subdirectories in a directory.")
    print("EXIT       Quits the PyDOS command interpreter.")
    print("QUIT       Quits the PyDOS command interpreter.")
    print("HELP       Provides Help information for PyDOS commands.")
    print("TIME       Displays the system time.")
    print("TYPE       Displays the contents of a text file.")
    print("VER        Displays the PyDOS version.")
    print("\n--- BUILT-IN GAMES ---")
    print("SNAKE      Launch classic terminal Snake.")
    print("GUESS      Launch Number Guessing game.\n")
