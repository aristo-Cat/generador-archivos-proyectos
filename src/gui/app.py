import tkinter as tk

from src.core.templates import ALL_TEMPLATES
from src.core.validators import validate_project_name, validate_base_path, validate_template_index
from src.core.scaffold_engine import create_project
from src.gui.frames.input_frame import InputFrame
from src.gui.frames.template_frame import TemplateFrame
from src.gui.frames.preview_frame import PreviewFrame
from src.gui.frames.status_frame import StatusFrame
from src.utils.logger import get_logger

logger = get_logger()


class ScaffoldApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Project Scaffolder")
        self.root.geometry("700x600")
        self.root.minsize(600, 500)
        self._setup_ui()
        self._update_preview()

    def _setup_ui(self) -> None:
        self.input_frame = InputFrame(self.root)
        self.input_frame.grid(row=0, column=0, sticky="ew", padx=8, pady=(8, 4))
        self.input_frame.name_var.trace_add("write", lambda *_: self._update_preview())

        self.template_frame = TemplateFrame(
            self.root, on_change=self._update_preview
        )
        self.template_frame.grid(row=1, column=0, sticky="ew", padx=8, pady=4)

        self.preview_frame = PreviewFrame(self.root)
        self.preview_frame.grid(row=2, column=0, sticky="nsew", padx=8, pady=4)

        self.status_frame = StatusFrame(self.root, on_create=self._on_create_project)
        self.status_frame.grid(row=3, column=0, sticky="nsew", padx=8, pady=(4, 8))

        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

    def _update_preview(self) -> None:
        idx = self.template_frame.get_selected_index()
        template = ALL_TEMPLATES[idx]
        name = self.input_frame.name_var.get()
        self.preview_frame.update_preview(name, template)

    def _on_create_project(self) -> None:
        self.status_frame.clear()
        self.status_frame.set_button_state(False)

        name_raw = self.input_frame.name_var.get()
        path_raw = self.input_frame.path_var.get()
        idx = self.template_frame.get_selected_index()

        try:
            project_name = validate_project_name(name_raw)
        except ValueError as e:
            self.status_frame.log_message(f"[ERROR] {e}")
            self.status_frame.set_button_state(True)
            return

        try:
            base_path = validate_base_path(path_raw)
        except ValueError as e:
            self.status_frame.log_message(f"[ERROR] {e}")
            self.status_frame.set_button_state(True)
            return

        try:
            template = validate_template_index(idx, ALL_TEMPLATES)
        except ValueError as e:
            self.status_frame.log_message(f"[ERROR] {e}")
            self.status_frame.set_button_state(True)
            return

        self.status_frame.log_message(f"Creating project '{project_name}' with template '{template.name}'...")
        logger.info("Creating project '%s' at '%s'", project_name, base_path)

        results = create_project(base_path, project_name, list(template.paths))

        created_count = sum(1 for r in results if r.created)
        failed = [r for r in results if not r.created]

        for result in results:
            status = "OK" if result.created else f"FAILED: {result.error}"
            symbol = "[+]" if result.created else "[X]"
            item_label = "DIR " if result.item_type == "directory" else "FILE"
            self.status_frame.log_message(f"  {symbol} {item_label} {result.path.name} - {status}")

        if failed:
            self.status_frame.log_message(f"\nDone with {len(failed)} error(s).")
            logger.warning("Scaffold completed with %d error(s)", len(failed))
        else:
            self.status_frame.log_message(f"\nDone! {created_count} item(s) created successfully.")
            logger.info("Scaffold completed successfully: %d items", created_count)

        self.status_frame.set_button_state(True)

    def run(self) -> None:
        self.root.mainloop()
