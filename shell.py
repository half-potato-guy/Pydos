import os
import shlex
import subprocess
import sys

from cmd import fileops, sysinfo
from games import launcher
# from games import 

COMMANDS = {
    "help": sysinfo.show_help,
    "ver": sysinfo.show_version,
    "cls": fileops.clear,
    "dir": fileops.list_dir,
    "games": launcher.open_menu,
}

def start_shell():
    while True:
        try:
            # DOS-style prompt
            cwd = os.getcwd().replace("/", "\\")
            raw_input = input(f"C:{cwd}> ").strip()

            if not raw_input:
                continue

            args = shlex.split(raw_input)
            cmd = args[0].lower()
            cmd_args = args[1:]

            if cmd == "exit":
                print("Shutting down PyDOS...")
                break
            elif cmd == "quit":
                print("Shutting down PyDOS...")
                break
            elif cmd in ("reboot", "restart", "reset"):
                print("Rebooting PyDOS...")
                os.execv(sys.executable, [sys.executable] + sys.argv)
            elif cmd == "cd":
                target = cmd_args[0] if cmd_args else os.path.expanduser("~")
                os.chdir(target)

            elif cmd in COMMANDS:
                COMMANDS[cmd](cmd_args)

            else:
                subprocess.run(args)

        except FileNotFoundError:
            print(f"Bad command or file name: '{cmd}' :(")
        except Exception as e:
            print(f"System error: {e} :P")
        except KeyboardInterrupt:
            print()
