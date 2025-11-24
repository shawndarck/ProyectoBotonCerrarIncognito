import win32gui
import time

def enum_windows():
    print("\n--- VENTANAS ACTIVAS DETECTADAS ---")
    def callback(hwnd, _):
        if win32gui.IsWindowVisible(hwnd):
            title = win32gui.GetWindowText(hwnd)
            if title.strip():
                print(f"HWND: {hwnd} | TITULO: {title}")

    win32gui.EnumWindows(callback, None)

while True:
    enum_windows()
    time.sleep(3)
