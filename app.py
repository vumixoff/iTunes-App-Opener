import os

import customtkinter as ctk
from PIL import Image, ImageTk

from config import (
    ACCENT, ACCENT_HOVER, SUCCESS, DANGER, MUTED, TEXT, CARD, PANEL, SEPARATOR,
    FONT_DISPLAY, FONT_BODY_B, FONT_TINY,
)
from i18n import tr, LANG
from settings import load_settings
from utils import log, set_win32_icon, get_icon_path
from tabs import TabsMixin
from actions import ActionsMixin

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class App(TabsMixin, ActionsMixin, ctk.CTk):
    def __init__(self):
        super().__init__()
        self.settings = load_settings()
        LANG["value"] = self.settings["lang"]
        ctk.set_appearance_mode(self.settings["theme"])

        self._icon_path = get_icon_path()
        self._icon_img = None
        self._set_icon()
        self.after(300, self._set_icon)
        self.after(1000, self._set_icon)

        self.geometry("1200x600")
        self.minsize(1200, 600)
        self.title(tr("title"))
        self.configure(fg_color=PANEL)

        self._state = {
            "appid": "",
            "query": "",
            "results": [],
            "proxy_status": "stopped",
        }

        self._apply_global_style()
        self._build_root()

    def _windows_set_titlebar_icon(self):
        self._set_icon()

    def _set_icon(self):
        path = self._icon_path
        if os.path.exists(path):
            try:
                self.iconbitmap(bitmap=path, default=path)
            except Exception as e:
                log("iconbitmap не сработал:", e)
                try:
                    self._icon_img = ImageTk.PhotoImage(Image.open(path))
                    self.iconphoto(True, self._icon_img)
                except Exception as e2:
                    log("iconphoto не сработал:", e2)
        else:
            log("Иконка не найдена:", path)
        try:
            set_win32_icon(self, path)
        except Exception as e:
            log("WinAPI иконка не сработала:", e)

    def _apply_global_style(self):
        t = ctk.ThemeManager.theme
        t["CTkButton"]["corner_radius"] = 12
        t["CTkButton"]["fg_color"] = ACCENT
        t["CTkButton"]["hover_color"] = ACCENT_HOVER
        t["CTkButton"]["text_color"] = ("#FFFFFF", "#FFFFFF")
        t["CTkButton"]["border_width"] = 0
        t["CTkButton"]["font"] = FONT_BODY_B

        t["CTkEntry"]["corner_radius"] = 12
        t["CTkEntry"]["border_width"] = 1
        t["CTkEntry"]["border_color"] = SEPARATOR
        t["CTkEntry"]["fg_color"] = CARD
        t["CTkEntry"]["text_color"] = TEXT

        t["CTkComboBox"]["corner_radius"] = 12
        t["CTkComboBox"]["border_width"] = 1
        t["CTkComboBox"]["border_color"] = SEPARATOR
        t["CTkComboBox"]["button_color"] = ACCENT
        t["CTkComboBox"]["button_hover_color"] = ACCENT_HOVER

        t["CTkSwitch"]["progress_color"] = ACCENT
        t["CTkSwitch"]["button_hover_color"] = ACCENT_HOVER

        t["CTkScrollbar"]["button_color"] = ACCENT
        t["CTkScrollbar"]["button_hover_color"] = ACCENT_HOVER

    def _build_root(self):
        self._header = ctk.CTkFrame(self, fg_color="transparent")
        self._header.pack(fill="x", padx=28, pady=(22, 0))

        self._tabs_frame = ctk.CTkFrame(self, fg_color="transparent")
        self._tabs_frame.pack(fill="both", expand=True, padx=0, pady=0)

        self._statusbar_frame = ctk.CTkFrame(self, fg_color="transparent")
        self._statusbar_frame.pack(fill="x", padx=0, pady=0)

        self._build_header()
        self._build_tabs()
        self._build_statusbar()
        self._restore_state()

    def _rebuild_ui(self):
        if hasattr(self, "appid"):
            self._state["appid"] = self.appid.get()
        if hasattr(self, "search_entry"):
            self._state["query"] = self.search_entry.get()

        for w in list(self.winfo_children()):
            w.destroy()

        self.title(tr("title"))
        self._build_root()

    def _restore_state(self):
        if self._state["appid"]:
            self.appid.insert(0, self._state["appid"])
        if self._state["query"]:
            self.search_entry.insert(0, self._state["query"])
        if self._state["results"]:
            for app in self._state["results"]:
                self._make_result_card(app)
        st = self._state["proxy_status"]
        if st == "running":
            self.status.configure(text=tr("proxy_running"), text_color=SUCCESS)
            self.proxy_hint.configure(text=tr("hint_proxy_running"))
        elif st == "missing":
            self.status.configure(text=tr("proxy_not_found"), text_color=DANGER)
            self.proxy_hint.configure(text=tr("hint_proxy_missing"), text_color=DANGER)

    def _build_header(self):
        ctk.CTkLabel(
            self._header, text=tr("title"),
            font=FONT_DISPLAY, text_color=TEXT, anchor="center",
        ).pack(fill="x", pady=(0, 2))

    def _build_statusbar(self):
        sep = ctk.CTkFrame(self._statusbar_frame, height=1, fg_color=SEPARATOR)
        sep.pack(fill="x", pady=(6, 0))
        self.statusbar = ctk.CTkLabel(
            self._statusbar_frame, text=tr("ready"),
            font=FONT_TINY, text_color=MUTED, anchor="center",
        )
        self.statusbar.pack(fill="x", pady=(8, 10))

    def _set_status(self, text, color=None):
        self.statusbar.configure(text=text, text_color=color or MUTED)
