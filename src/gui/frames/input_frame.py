import tkinter as tk
from tkinter import ttk, filedialog


class InputFrame(ttk.LabelFrame):
    def __init__(self, parent: tk.Widget, **kwargs):
        super().__init__(parent, text="Project Details", **kwargs)
        self.name_var = tk.StringVar()
        self.path_var = tk.StringVar()
        self._setup_ui()

    def _setup_ui(self) -> None:
        ttk.Label(self, text="Project Name:").grid(
            row=0, column=0, sticky="w", padx=(8, 4), pady=4
        )
        ttk.Entry(self, textvariable=self.name_var, width=30).grid(
            row=0, column=1, sticky="ew", padx=(0, 4), pady=4
        )

        ttk.Label(self, text="Base Path:").grid(
            row=1, column=0, sticky="w", padx=(8, 4), pady=4
        )
        ttk.Entry(
            self, textvariable=self.path_var, width=30, state=tk.DISABLED
        ).grid(row=1, column=1, sticky="ew", padx=(0, 4), pady=4)

        ttk.Button(self, text="Browse...", command=self._browse).grid(
            row=1, column=2, padx=(4, 8), pady=4
        )

        self.grid_columnconfigure(1, weight=1)

    def _browse(self) -> None:
        selected = filedialog.askdirectory(title="Select Base Directory")
        if selected:
            self.path_var.set(selected)
