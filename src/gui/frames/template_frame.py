import tkinter as tk
from tkinter import ttk
from typing import Callable

from src.core.templates import ALL_TEMPLATES


class TemplateFrame(ttk.LabelFrame):
    def __init__(
        self,
        parent: tk.Widget,
        on_change: Callable[[], None],
        **kwargs,
    ):
        super().__init__(parent, text="Select Template", **kwargs)
        self.selection_var = tk.IntVar(value=0)
        self._on_change = on_change
        self._setup_ui()

    def _setup_ui(self) -> None:
        for idx, template in enumerate(ALL_TEMPLATES):
            label = f"{template.name}\n  {template.description}"
            ttk.Radiobutton(
                self,
                text=label,
                variable=self.selection_var,
                value=idx,
                command=self._on_change,
            ).grid(row=idx, column=0, sticky="w", padx=8, pady=2)

    def get_selected_index(self) -> int:
        return self.selection_var.get()
