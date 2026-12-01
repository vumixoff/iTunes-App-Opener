import os
import sys
import ctypes


def resource_path(name):
    dirs = [
        getattr(sys, "_MEIPASS", None),
        os.path.dirname(os.path.abspath(sys.executable)) if getattr(sys, "frozen", False) else None,
        os.path.dirname(os.path.abspath(sys.argv[0])) if sys.argv and sys.argv[0] else None,
        os.path.dirname(os.path.abspath(__file__)),
        os.getcwd(),
    ]
    for d in dirs:
        if d:
            p = os.path.join(d, name)
            if os.path.exists(p):
                return p
    return os.path.join(dirs[3], name)


def get_icon_path():
    from config import SETTINGS_DIR
    try:
        import base64
        from icon_data import ICON_B64
        data = base64.b64decode(ICON_B64)
        out = os.path.join(SETTINGS_DIR, "icon.ico")
        old = None
        if os.path.exists(out):
            with open(out, "rb") as f:
                old = f.read()
        if old != data:
            with open(out, "wb") as f:
                f.write(data)
        return out
    except ImportError:
        log("icon_data.py нет, ищу icon.ico рядом с программой")
    except Exception as e:
        log("Встроенная иконка не сработала:", e)
    path = resource_path("icon.ico")
    if not os.path.exists(path):
        alt = resource_path("icon.ico.ico")
        if os.path.exists(alt):
            path = alt
    if os.path.exists(path):
        return fix_ico(path)
    log("Иконка не найдена:", path)
    return path


def fix_ico(path):
    from config import SETTINGS_DIR
    try:
        with open(path, "rb") as f:
            head = f.read(4)
    except Exception as e:
        log("Не удалось прочитать иконку:", path, e)
        return path
    log("Иконка:", path, "заголовок:", head.hex())
    if head == b"\x00\x00\x01\x00":
        return path
    log("Это не настоящий .ico, конвертирую через Pillow")
    try:
        from PIL import Image
        out = os.path.join(SETTINGS_DIR, "icon_fixed.ico")
        Image.open(path).convert("RGBA").save(
            out, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
        log("Готово:", out)
        return out
    except Exception as e:
        log("Pillow не смог открыть файл:", e)
        return path


def log(*args):
    from config import SETTINGS_DIR
    print("[icon]", *args)
    try:
        with open(os.path.join(SETTINGS_DIR, "log.txt"), "a", encoding="utf-8") as f:
            f.write(" ".join(str(a) for a in args) + "\n")
    except Exception:
        pass


_ICON_HANDLES = []


def set_win32_icon(window, ico_path):
    if sys.platform != "win32":
        return False
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    shell32 = ctypes.windll.shell32
    user32.GetParent.restype = wintypes.HWND
    user32.GetParent.argtypes = [wintypes.HWND]
    user32.LoadImageW.restype = wintypes.HANDLE
    user32.LoadImageW.argtypes = [wintypes.HINSTANCE, wintypes.LPCWSTR, wintypes.UINT,
                                  ctypes.c_int, ctypes.c_int, wintypes.UINT]
    user32.SendMessageW.restype = ctypes.c_ssize_t
    user32.SendMessageW.argtypes = [wintypes.HWND, wintypes.UINT, ctypes.c_size_t, ctypes.c_ssize_t]
    shell32.ExtractIconW.restype = wintypes.HICON
    shell32.ExtractIconW.argtypes = [wintypes.HINSTANCE, wintypes.LPCWSTR, wintypes.UINT]

    window.update_idletasks()
    hwnd = user32.GetParent(window.winfo_id()) or window.winfo_id()

    big = small = None
    if ico_path and os.path.exists(ico_path):
        big = user32.LoadImageW(None, ico_path, 1, 32, 32, 0x10)
        small = user32.LoadImageW(None, ico_path, 1, 16, 16, 0x10)
        if not big:
            log("LoadImageW не открыл файл:", ico_path)
    if not big and getattr(sys, "frozen", False):
        big = shell32.ExtractIconW(None, sys.executable, 0)
        small = small or big
        if big:
            log("Иконка взята из самого exe")
    if not big:
        log("Иконку не удалось получить ни из файла, ни из exe")
        return False

    _ICON_HANDLES.extend([big, small])
    user32.SendMessageW(hwnd, 0x80, 1, big)
    user32.SendMessageW(hwnd, 0x80, 0, small or big)
    return True


def set_app_user_model_id(app_id):
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
    except Exception:
        pass
