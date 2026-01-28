# Project Scaffolder

A GUI tool for quickly scaffolding project structures from predefined templates.

## Quick Start

If you just want to use the app, download or build the executable:

```bash
pip install -r requirements.txt
python scripts/build_exe.py
```

Then open `dist/scaffolder.exe` with a double-click. No terminal or Python installation needed at runtime.

## Templates

| Template | Description |
|----------|-------------|
| **Python CLI Tool** | CLI standard with src, tests, utils |
| **Web Backend API** | FastAPI-style with routes, models, services |
| **Data Science** | Notebooks, raw/processed data, pipeline |

## How It Works

1. Enter a project name (alphanumeric, hyphens allowed)
2. Browse or type a base directory path
3. Select a template from the predefined options
4. Preview the directory structure in real time
5. Click "Create Project" to scaffold

The engine creates directories for paths ending in `/` and empty files otherwise, nesting as needed.

## Development

### Install dev dependencies

```bash
pip install -r requirements-dev.txt
```

### Run in GUI mode

```bash
python -m src.gui
```

### Run tests

```bash
python -m pytest tests/ -v --cov=src/core --cov-report=term-missing
```

## Project Structure

```
src/
├── core/               # Pure logic (no GUI, no I/O)
│   ├── scaffold_engine.py  # Project creation engine
│   ├── templates.py        # Predefined templates (frozen dataclasses)
│   ├── validators.py       # Input validation
│   └── preview.py          # ASCII tree renderer
├── gui/                # Tkinter GUI layer
│   ├── app.py              # Main window orchestrator
│   ├── frames/             # UI section frames
│   └── widgets/            # Reusable widgets
└── utils/
    └── logger.py           # Centralized logger

tests/
├── unit/               # Unit tests for core modules
└── integration/        # Full scaffold workflow tests

scripts/
└── build_exe.py        # PyInstaller build script
```

## Notes

- The build script uses `python -m PyInstaller` (capital P). PyInstaller is case-sensitive as a module name.
- The `--onefile` flag bundles everything into a single `.exe` for easy distribution.
- Tkinter is included via `--hidden-import` flags since PyInstaller does not detect it automatically.
