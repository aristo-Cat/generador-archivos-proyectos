import tkinter as tk
from tkinter import ttk

from src.core.preview import render_tree
from src.core.templates import ProjectTemplate


class PreviewFrame(ttk.LabelFrame):
    def __init__(self, parent: tk.Widget, **kwargs):
        super().__init__(parent, text="Structure Preview", **kwargs)
        self._setup_ui()

    def _setup_ui(self) -> None:
        self._text = tk.Text(
            self,
            height=12,
            state=tk.DISABLED,
            wrap=tk.NONE,
            font=("Consolas", 9),
        )
        self._text.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self._text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns", pady=4)
        self._text.config(yscrollcommand=scrollbar.set)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def update_preview(self, project_name: str, template: ProjectTemplate) -> None:
        name = project_name.strip() if project_name.strip() else "project"
        tree_str = render_tree(template.paths, name)

        self._text.config(state=tk.NORMAL)
        self._text.delete("1.0", tk.END)
        self._text.insert("1.0", tree_str)
        self._text.config(state=tk.DISABLED)
