import os
import time

def clear_screen():
    os.system("clear")

def print_boot_screen():
    for _ in range(5):
        clear_screen()
        print("========================================")
        print("  Starting PyDOS...                     ")
        print("  Type 'HELP' for a list of commands.   ")
        print("========================================\n")
        time.sleep(0.1)
        clear_screen()
        print("========================================")
        print("  Starting PyDOS....                    ")
        print("  Type 'HELP' for a list of commands.   ")
        print("========================================\n")
        time.sleep(0.1)
        clear_screen()
        print("========================================")
        print("  Starting PyDOS...                     ")
        print("  Type 'HELP' for a list of commands.   ")
        print("========================================\n")
        time.sleep(0.1)
        clear_screen()
        print("========================================")
        print("  Starting PyDOS..                      ")
        print("  Type 'HELP' for a list of commands.   ")
        print("========================================\n")
        time.sleep(0.1)
    print("(c) 2027 Half-Potato-Guy & Jcleo2")
    time.sleep(1.5)
    clear_screen() 