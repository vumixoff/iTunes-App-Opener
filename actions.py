import os
import threading
import webbrowser

import requests
import customtkinter as ctk

from config import ACCENT, SUCCESS, DANGER, MUTED, FONT_BODY
from i18n import tr


class ActionsMixin:
    def open_itunes(self):
        app_id = self.appid.get().strip()
        if not app_id:
            self.tab1_hint.configure(text=tr("status_no_id"))
            return
        if not app_id.isdigit():
            self.tab1_hint.configure(text=tr("status_bad_id"))
            return
        self.tab1_hint.configure(text=" ")
        webbrowser.open(f"itmss://itunes.apple.com/app/id{app_id}")
        self._set_status(f"{tr('btn_itunes')}: {app_id}", ACCENT)

    def open_browser(self):
        webbrowser.open("https://apps.apple.com")
        self._set_status(tr("btn_appstore"), ACCENT)

    def start_search_thread(self):
        threading.Thread(target=self.search, daemon=True).start()

    def search(self):
        query = self.search_entry.get().strip()
        country = self.country.get()
        if not query:
            self._set_status(tr("status_empty_q"), DANGER)
            return

        self.search_btn.configure(state="disabled", text="⏳…")
        self._set_status(tr("status_searching", q=query, c=country), ACCENT)

        params = {"term": query, "country": country, "entity": "software", "limit": 20}
        try:
            r = requests.get("https://itunes.apple.com/search", params=params, timeout=8)
            data = r.json()
        except Exception:
            self.search_btn.configure(state="normal", text=tr("btn_search"))
            self._set_status(tr("status_net_err"), DANGER)
            return

        for w in self.scroll.winfo_children():
            w.destroy()

        results = data.get("results", [])
        self._state["results"] = results

        if not results:
            ctk.CTkLabel(
                self.scroll, text=tr("empty_none"),
                font=FONT_BODY, text_color=MUTED, justify="center",
            ).pack(pady=60)
            self._set_status(tr("status_not_found", q=query), DANGER)
        else:
            for app in results:
                self._make_result_card(app)
            self._set_status(tr("status_found", n=len(results)), SUCCESS)

        self.search_btn.configure(state="normal", text=tr("btn_search"))

    def _copy_with_feedback(self, text):
        self.copy(text)
        self._set_status(tr("status_copied", i=text), SUCCESS)

    def proxy_mode_on(self):
        try:
            os.startfile("Proxy.exe")
            self._state["proxy_status"] = "running"
            self.status.configure(text=tr("proxy_running"), text_color=SUCCESS)
            self.proxy_hint.configure(text=tr("hint_proxy_running"), text_color=MUTED)
            self._set_status(tr("status_proxy_on"), SUCCESS)
        except FileNotFoundError:
            self._state["proxy_status"] = "missing"
            self.status.configure(text=tr("proxy_not_found"), text_color=DANGER)
            self.proxy_hint.configure(text=tr("hint_proxy_missing"), text_color=DANGER)
            self._set_status(tr("status_proxy_missing"), DANGER)

    def proxy_mode_off(self):
        try:
            os.system("taskkill /F /IM Proxy.exe >nul 2>&1")
            self._state["proxy_status"] = "stopped"
            self.status.configure(text=tr("proxy_stopped"), text_color=DANGER)
            self.proxy_hint.configure(text=" ", text_color=MUTED)
            self._set_status(tr("status_proxy_off"), MUTED)
        except Exception as e:
            self._set_status(str(e), DANGER)

    def copy(self, text):
        self.clipboard_clear()
        self.clipboard_append(str(text))

    def paste_text(self, event):
        if event.state & 0x4:
            try:
                self.appid.insert("insert", self.clipboard_get())
            except Exception:
                pass
            return "break"
