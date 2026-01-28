import tkinter as tk
from tkinter import ttk


class LogWidget(ttk.LabelFrame):
    def __init__(self, parent: tk.Widget, **kwargs):
        super().__init__(parent, text="Log", **kwargs)
        self._setup_ui()

    def _setup_ui(self) -> None:
        self._text = tk.Text(
            self, height=8, state=tk.DISABLED, wrap=tk.WORD, font=("Consolas", 9)
        )
        self._text.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self._text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns", pady=4)
        self._text.config(yscrollcommand=scrollbar.set)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def log_message(self, msg: str) -> None:
        self._text.config(state=tk.NORMAL)
        self._text.insert(tk.END, msg + "\n")
        self._text.see(tk.END)
        self._text.config(state=tk.DISABLED)

    def clear(self) -> None:
        self._text.config(state=tk.NORMAL)
        self._text.delete("1.0", tk.END)
        self._text.config(state=tk.DISABLED)
