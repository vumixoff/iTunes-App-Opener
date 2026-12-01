import io
import webbrowser

import requests
import customtkinter as ctk
from PIL import Image

from config import (
    ACCENT, ACCENT_HOVER, ACCENT_SOFT, SUCCESS, DANGER, MUTED, TEXT, CARD, PANEL,
    SEPARATOR, FONT_TITLE, FONT_BODY, FONT_BODY_B, FONT_SMALL, FONT_TINY, FONT_INPUT,
    ALL_REGIONS, ALL_LANGUAGES,
)
from i18n import tr, LANG, TRANSLATED_LANGS
from settings import save_settings


class TabsMixin:
    def _build_tabs(self):
        self.tabs = ctk.CTkTabview(
            self._tabs_frame, corner_radius=16,
            fg_color="transparent",
            segmented_button_fg_color=PANEL,
            segmented_button_selected_color=ACCENT,
            segmented_button_selected_hover_color=ACCENT_HOVER,
            segmented_button_unselected_hover_color=ACCENT_SOFT,
            border_width=0,
        )
        try:
            self.tabs._segmented_button.configure(corner_radius=10)
        except Exception:
            pass

        self.tabs.pack(fill="both", expand=True, padx=20, pady=(10, 6))

        self.tab1 = self.tabs.add(tr("tab1"))
        self.tab2 = self.tabs.add(tr("tab2"))
        self.tab3 = self.tabs.add(tr("tab3"))
        self.tab4 = self.tabs.add(tr("tab4"))

        self._build_tab1()
        self._build_tab2()
        self._build_tab3()
        self._build_tab4()

    def _build_tab1(self):
        card = ctk.CTkFrame(self.tab1, corner_radius=20, fg_color=CARD,
                            border_width=1, border_color=SEPARATOR)
        card.pack(pady=20, padx=60, fill="x")

        ctk.CTkLabel(card, text=tr("open_by_id"),
                     font=FONT_TITLE, text_color=TEXT).pack(pady=(22, 4))
        ctk.CTkLabel(card, text=tr("id_hint"),
                     font=FONT_SMALL, text_color=MUTED, justify="center").pack(pady=(0, 14))

        self.appid = ctk.CTkEntry(
            card, width=380, height=48,
            placeholder_text=tr("id_placeholder"),
            font=FONT_INPUT, justify="center",
            corner_radius=12, border_width=1, border_color=SEPARATOR,
            fg_color=PANEL,
        )
        self.appid.pack(pady=6)
        self.appid.bind("<KeyPress>", self.paste_text)

        self.tab1_hint = ctk.CTkLabel(card, text=" ", font=FONT_SMALL,
                                      text_color=DANGER, height=18)
        self.tab1_hint.pack()

        btns = ctk.CTkFrame(card, fg_color="transparent")
        btns.pack(pady=(4, 22))

        ctk.CTkButton(
            btns, text=tr("btn_itunes"),
            font=FONT_BODY_B, height=44, width=220,
            corner_radius=12, command=self.open_itunes,
        ).pack(side="left", padx=6)

        ctk.CTkButton(
            btns, text=tr("btn_appstore"),
            font=FONT_BODY_B, height=44, width=220,
            corner_radius=12,
            fg_color="transparent", border_width=1, border_color=SEPARATOR,
            text_color=ACCENT, hover_color=ACCENT_SOFT,
            command=self.open_browser,
        ).pack(side="left", padx=6)

    def _build_tab2(self):
        center = ctk.CTkFrame(self.tab2, fg_color="transparent")
        center.pack(fill="x", padx=24, pady=(10, 6))

        bar = ctk.CTkFrame(center, fg_color="transparent")
        bar.pack(anchor="center")

        self.search_entry = ctk.CTkEntry(
            bar, placeholder_text=tr("search_placeholder"),
            font=FONT_BODY, height=44, width=480, corner_radius=12,
            border_width=1, border_color=SEPARATOR, fg_color=CARD,
        )
        self.search_entry.pack(side="left", padx=(0, 8))
        self.search_entry.bind("<Return>", lambda e: self.start_search_thread())

        self.country = ctk.CTkComboBox(
            bar, values=ALL_REGIONS,
            width=110, height=44, corner_radius=12, border_width=1,
            border_color=SEPARATOR, fg_color=CARD,
            dropdown_fg_color=PANEL,
            dropdown_hover_color=ACCENT_SOFT,
            dropdown_text_color=TEXT,
            font=FONT_SMALL,
        )
        self.country.set(self.settings.get("region", "ru"))
        self.country.pack(side="left", padx=4)
        self.country.bind("<<ComboboxSelected>>", self._on_region_change)

        self.search_btn = ctk.CTkButton(
            bar, text=tr("btn_search"), width=120, height=44, corner_radius=12,
            font=FONT_BODY_B, command=self.start_search_thread,
        )
        self.search_btn.pack(side="left", padx=(4, 0))

        ctk.CTkLabel(self.tab2, text=tr("region_hint"),
                     font=FONT_TINY, text_color=MUTED).pack(anchor="center", pady=(0, 6))

        self.scroll = ctk.CTkScrollableFrame(self.tab2, corner_radius=16, fg_color=PANEL)
        self.scroll.pack(fill="both", expand=True, padx=24, pady=(0, 10))

        if not self._state["results"]:
            ctk.CTkLabel(
                self.scroll, text=tr("empty_search"),
                font=FONT_BODY, text_color=MUTED, justify="center",
            ).pack(pady=60)

    def _build_tab3(self):
        card = ctk.CTkFrame(self.tab3, corner_radius=20, fg_color=CARD,
                            border_width=1, border_color=SEPARATOR)
        card.pack(pady=20, padx=60, fill="x")

        ctk.CTkLabel(card, text=tr("proxy_title"),
                     font=FONT_TITLE, text_color=TEXT).pack(pady=(22, 4))
        ctk.CTkLabel(card, text=tr("proxy_hint"),
                     font=FONT_SMALL, text_color=MUTED, justify="center").pack(pady=(0, 16))

        btns = ctk.CTkFrame(card, fg_color="transparent")
        btns.pack(pady=4)

        ctk.CTkButton(
            btns, text=tr("btn_proxy_on"),
            font=FONT_BODY_B, height=44, width=200, corner_radius=12,
            fg_color=SUCCESS, hover_color=("#1E8E3E", "#2FB350"),
            command=self.proxy_mode_on,
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            btns, text=tr("btn_proxy_off"),
            font=FONT_BODY_B, height=44, width=200, corner_radius=12,
            fg_color=DANGER, hover_color=("#B00010", "#E0352B"),
            command=self.proxy_mode_off,
        ).pack(side="left", padx=8)

        self.status = ctk.CTkLabel(
            card, text=tr("proxy_stopped"), font=("SF Pro Text", 15, "bold"),
            text_color=DANGER,
        )
        self.status.pack(pady=(14, 2))

        self.proxy_hint = ctk.CTkLabel(card, text=" ", font=FONT_TINY,
                                       text_color=MUTED)
        self.proxy_hint.pack(pady=(0, 20))

    def _build_tab4(self):
        card = ctk.CTkFrame(self.tab4, corner_radius=20, fg_color=CARD,
                            border_width=1, border_color=SEPARATOR)
        card.pack(pady=20, padx=40, fill="x")

        ctk.CTkLabel(card, text=tr("settings_title"),
                     font=FONT_TITLE, text_color=TEXT).pack(pady=(22, 20))

        grid = ctk.CTkFrame(card, fg_color="transparent")
        grid.pack(padx=30, pady=(0, 20), fill="x")
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=0)
        grid.columnconfigure(2, weight=0)

        ctk.CTkLabel(grid, text=tr("settings_lang"), font=FONT_BODY, anchor="w", text_color=TEXT).grid(
            row=0, column=0, sticky="w", pady=(0, 10))

        lang_values = [f"{name} ({code})" for code, name in
                       sorted(ALL_LANGUAGES.items(),
                              key=lambda kv: (kv[0] not in TRANSLATED_LANGS, kv[1]))]

        self.lang_combo = ctk.CTkComboBox(
            grid, values=lang_values, width=260, height=42, corner_radius=10,
            border_width=1, border_color=SEPARATOR, fg_color=PANEL,
            dropdown_fg_color=PANEL, dropdown_hover_color=ACCENT_SOFT,
            dropdown_text_color=TEXT, font=("Segoe UI", 13),
        )
        cur_code = self.settings["lang"]
        cur_name = ALL_LANGUAGES.get(cur_code, cur_code)
        self.lang_combo.set(f"{cur_name} ({cur_code})")
        self.lang_combo.grid(row=0, column=1, padx=(20, 10), pady=(0, 10), sticky="e")

        self.btn_apply = ctk.CTkButton(
            grid, text=tr("settings_apply_lang"), height=42, width=165,
            corner_radius=10, font=("Segoe UI", 12, "bold"),
            fg_color=ACCENT, text_color="#FFFFFF", command=self._apply_language_now,
        )
        self.btn_apply.grid(row=0, column=2, pady=(0, 10), sticky="e")

        ctk.CTkLabel(grid, text=tr("settings_region"), font=FONT_BODY, anchor="w", text_color=TEXT).grid(
            row=2, column=0, sticky="w", pady=10)

        self.region_combo = ctk.CTkComboBox(
            grid, values=ALL_REGIONS, width=260, height=42, corner_radius=10,
            border_width=1, border_color=SEPARATOR, fg_color=PANEL,
            dropdown_fg_color=PANEL, dropdown_hover_color=ACCENT_SOFT,
            dropdown_text_color=TEXT, font=("Segoe UI", 13),
        )
        self.region_combo.set(self.settings["region"])
        self.region_combo.grid(row=2, column=1, padx=(20, 10), pady=10, sticky="e")
        self.region_combo.bind("<<ComboboxSelected>>", self._on_default_region_change)

        ctk.CTkLabel(grid, text=tr("settings_theme"), font=FONT_BODY, anchor="w", text_color=TEXT).grid(
            row=3, column=0, sticky="w", pady=10)

        switch_holder = ctk.CTkFrame(grid, fg_color="transparent")
        switch_holder.grid(row=3, column=1, columnspan=2, sticky="w", padx=(20, 0), pady=10)

        self.settings_theme_switch = ctk.CTkSwitch(
            switch_holder, text="", width=50, progress_color=ACCENT,
            command=self._on_theme_switch_change,
        )
        if self.settings["theme"] == "Dark":
            self.settings_theme_switch.select()
        self.settings_theme_switch.pack(side="left")

    def _make_result_card(self, app):
        frame = ctk.CTkFrame(
            self.scroll, corner_radius=14, fg_color=CARD,
            border_width=1, border_color=SEPARATOR,
        )
        frame.pack(fill="x", pady=5, padx=4)

        icon_url = app.get("artworkUrl100")
        img_label = ctk.CTkLabel(frame, text="")
        img_label.pack(side="left", padx=(12, 10), pady=10)
        try:
            img_data = requests.get(icon_url, timeout=3).content
            img = Image.open(io.BytesIO(img_data))
            photo = ctk.CTkImage(light_image=img, dark_image=img, size=(56, 56))
            img_label.configure(image=photo)
            img_label.image = photo
        except Exception:
            img_label.configure(text="🖼", font=FONT_TITLE)

        text_frame = ctk.CTkFrame(frame, fg_color="transparent")
        text_frame.pack(side="left", padx=4, pady=10, fill="x", expand=True)

        ctk.CTkLabel(
            text_frame, text=app.get("trackName", "Unknown"),
            font=("SF Pro Text", 15, "bold"), text_color=TEXT, anchor="w",
        ).pack(anchor="w", fill="x")
        ctk.CTkLabel(
            text_frame,
            text=f"{app.get('sellerName','')}   ·   ID: {app.get('trackId','')}",
            font=FONT_SMALL, text_color=MUTED, anchor="w",
        ).pack(anchor="w", fill="x")

        ctk.CTkButton(
            frame, text=tr("open"), width=96, height=34, corner_radius=10,
            font=("SF Pro Text", 13, "bold"),
            command=lambda i=app.get("trackId"): webbrowser.open(
                f"itmss://itunes.apple.com/app/id{i}"),
        ).pack(side="right", padx=(0, 10), pady=10)

        ctk.CTkButton(
            frame, text=tr("copy_id"), width=120, height=34, corner_radius=10,
            fg_color="transparent", border_width=1, border_color=SEPARATOR,
            text_color=ACCENT, hover_color=ACCENT_SOFT,
            font=FONT_SMALL,
            command=lambda i=app.get("trackId"): self._copy_with_feedback(i),
        ).pack(side="right", padx=4, pady=10)

    def _on_region_change(self, event=None):
        self.settings["region"] = self.country.get()
        save_settings(self.settings)

    def _apply_language_now(self):
        chosen = self.lang_combo.get()
        code = chosen.rsplit("(", 1)[-1].rstrip(")").strip()
        if code in ALL_LANGUAGES:
            self.settings["lang"] = code
            LANG["value"] = code
            save_settings(self.settings)
            self._rebuild_ui()
            self._set_status(tr("settings_saved"), SUCCESS)

    def _on_default_region_change(self, event=None):
        self.settings["region"] = self.region_combo.get()
        save_settings(self.settings)
        self.country.set(self.settings["region"])
        self._set_status(tr("settings_saved"), SUCCESS)

    def _on_theme_switch_change(self):
        mode = "Dark" if self.settings_theme_switch.get() else "Light"
        ctk.set_appearance_mode(mode)
        self.settings["theme"] = mode
        save_settings(self.settings)
