import tkinter as tk
from tkinter import ttk
from typing import Callable

from src.gui.widgets.log_widget import LogWidget


class StatusFrame(ttk.Frame):
    def __init__(
        self,
        parent: tk.Widget,
        on_create: Callable[[], None],
        **kwargs,
    ):
        super().__init__(parent, **kwargs)
        self._on_create = on_create
        self._setup_ui()

    def _setup_ui(self) -> None:
        self._create_btn = ttk.Button(
            self, text="Create Project", command=self._on_create
        )
        self._create_btn.grid(row=0, column=0, pady=(4, 8))

        self.log_widget = LogWidget(self)
        self.log_widget.grid(row=1, column=0, sticky="nsew", pady=(0, 4))

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def set_button_state(self, enabled: bool) -> None:
        self._create_btn.config(state=tk.NORMAL if enabled else tk.DISABLED)

    def log_message(self, msg: str) -> None:
        self.log_widget.log_message(msg)

    def clear(self) -> None:
        self.log_widget.clear()
