from dataclasses import dataclass


@dataclass(frozen=True)
class ProjectTemplate:
    name: str
    description: str
    paths: tuple[str, ...]


PYTHON_CLI_TOOL = ProjectTemplate(
    name="Python CLI Tool",
    description="CLI estándar con src, tests y utils",
    paths=(
        "main.py",
        "src/",
        "src/__init__.py",
        "tests/",
        "tests/__init__.py",
        "tests/test_main.py",
        "utils/",
        "utils/__init__.py",
        "README.md",
        "requirements.txt",
    ),
)

WEB_BACKEND_API = ProjectTemplate(
    name="Web Backend API",
    description="FastAPI-style con routes, models y services",
    paths=(
        "app/",
        "app/__init__.py",
        "app/main.py",
        "routes/",
        "routes/__init__.py",
        "routes/health.py",
        "models/",
        "models/__init__.py",
        "services/",
        "services/__init__.py",
        "tests/",
        "tests/__init__.py",
        "config/",
        "config/settings.py",
        ".env.example",
        "requirements.txt",
    ),
)

DATA_SCIENCE = ProjectTemplate(
    name="Data Science",
    description="Notebooks, datos raw/processed y pipeline",
    paths=(
        "notebooks/",
        "src/",
        "src/__init__.py",
        "src/pipeline.py",
        "data/",
        "data/raw/",
        "data/processed/",
        "output/",
        "output/figures/",
        "requirements.txt",
        ".env.example",
    ),
)

ALL_TEMPLATES: tuple[ProjectTemplate, ...] = (
    PYTHON_CLI_TOOL,
    WEB_BACKEND_API,
    DATA_SCIENCE,
)
