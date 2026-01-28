"""Build script for packaging the scaffolder GUI as a standalone executable."""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENTRY_POINT = str(PROJECT_ROOT / "src" / "gui" / "__main__.py")
OUTPUT_NAME = "scaffolder"


def build() -> None:
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        ENTRY_POINT,
        "--onefile",
        "--windowed",
        "--name",
        OUTPUT_NAME,
        "--hidden-import",
        "tkinter",
        "--hidden-import",
        "tkinter.ttk",
        "--hidden-import",
        "tkinter.filedialog",
        "--add-data",
        f"{PROJECT_ROOT / 'src'}:src",
    ]

    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT), check=False)

    if result.returncode != 0:
        print("Build failed. Check PyInstaller output above.")
        sys.exit(1)

    exe_path = PROJECT_ROOT / "dist" / f"{OUTPUT_NAME}.exe"
    if exe_path.exists():
        print(f"\nBuild successful: {exe_path}")
    else:
        print(f"\nBuild completed but executable not found at expected path: {exe_path}")


if __name__ == "__main__":
    build()
