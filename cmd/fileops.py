from utils.ui import clear_screen
import os
import shutil
from datetime import datetime

def clear():
    clear_screen()

def _format_time(timestamp):
    dt = datetime.fromtimestamp(timestamp)
    date_str = dt.strftime("%m-%d-%y")
    hour = dt.strftime("%I").lstrip("0") or "12"
    minute = dt.strftime("%M")
    ampm = "a" if dt.hour < 12 else "p"
    return f"{date_str}  {hour:>2}:{minute}{ampm}"

def _format_name(name):
    upper = name.upper()
    if name in (".", ".."):
        return f"{name:<8}    "
    if "." in upper and not upper.startswith("."):
        base, ext = upper.rsplit(".", 1)
        return f"{base[:8]:<8} {ext[:3]:<3}"
    return f"{upper[:8]:<8}    "

def list_dir(args):
    target = args[0] if args else os.getcwd()

    if not os.path.isdir(target):
        print("File or folder not found\n")
        return

    path_display = os.path.abspath(target).replace("/", "\\").upper()

    items = [".", ".."] + sorted(os.listdir(target))
    count = 0

    for item in items:
        full_path = os.path.join(target, item)
        try:
            stat = os.stat(full_path)
            name_col = _format_name(item)
            time_col = _format_time(stat.st_mtime)
            size_col = "  <DIR>  " if os.path.isdir(full_path) else f"{stat.st_size:>9}"
            print(f"{name_col} {size_col}  {time_col}")
            count += 1
        except OSError:
            continue

    free_bytes = shutil.disk_usage(target).free
    print(f"       {count:>2} File(s)  {free_bytes:>9} bytes free\n")