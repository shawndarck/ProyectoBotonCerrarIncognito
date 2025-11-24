import keyboard
import win32gui
import win32con
import threading
import pystray
from PIL import Image, ImageDraw

# Títulos encontrados en tu PC (Brave)
TARGET_TITLES = [
    "nueva ventana de incógnito",
    "nueva pestaña de incógnito"
]

# ---------- LOGICA DE CIERRE ----------

def is_incognito_window(hwnd):
    if not win32gui.IsWindowVisible(hwnd):
        return False
    title = win32gui.GetWindowText(hwnd).lower()
    return any(text in title for text in TARGET_TITLES)

def close_incognito_windows():
    def enum_handler(hwnd, _):
        if is_incognito_window(hwnd):
            try:
                win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)
            except:
                pass
    win32gui.EnumWindows(enum_handler, None)

# ---------- LISTENER DE TECLA ----------

def start_listener():
    keyboard.add_hotkey("|", close_incognito_windows)
    keyboard.wait()

# ---------- ICONO FLOTANTE ----------

def create_icon():
    img = Image.new("RGB", (64,64), "black")
    draw = ImageDraw.Draw(img)
    draw.ellipse((16, 16, 48, 48), fill="white")
    return img

def tray_icon():
    icon = pystray.Icon(
        "Incognito Killer",
        create_icon(),
        menu=pystray.Menu(
            pystray.MenuItem("Salir", exit_app)
        )
    )
    icon.run()

def exit_app(icon, item):
    icon.stop()
    exit(0)

# ---------- MAIN ----------

if __name__ == "__main__":
    t = threading.Thread(target=start_listener)
    t.daemon = True
    t.start()

    tray_icon()
