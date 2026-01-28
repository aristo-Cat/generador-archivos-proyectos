import re
from pathlib import Path

from src.core.templates import ProjectTemplate

INVALID_CHARS_PATTERN = re.compile(r'[/\\:.*?"<>| ]')
INVALID_START_CHARS = {"-", "_"}


def validate_project_name(name: str) -> str:
    stripped = name.strip()
    if not stripped:
        raise ValueError("Project name cannot be empty")
    if stripped[0] in INVALID_START_CHARS:
        raise ValueError("Project name cannot start with '-' or '_'")
    if INVALID_CHARS_PATTERN.search(stripped):
        raise ValueError("Project name contains invalid characters")
    return stripped


def validate_base_path(path_str: str) -> Path:
    if not path_str.strip():
        raise ValueError("Base path cannot be empty")
    path = Path(path_str)
    if not path.exists():
        raise ValueError(f"Path '{path_str}' does not exist")
    if not path.is_dir():
        raise ValueError(f"Path '{path_str}' is not a directory")
    return path


def validate_template_index(index: int, templates: tuple[ProjectTemplate, ...]) -> ProjectTemplate:
    if index < 0 or index >= len(templates):
        raise ValueError(
            f"Template index {index} out of range (0-{len(templates) - 1})"
        )
    return templates[index]
