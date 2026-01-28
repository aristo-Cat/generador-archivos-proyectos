from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ScaffoldResult:
    path: Path
    item_type: str  # "file" or "directory"
    created: bool
    error: str | None


def create_project(
    base_path: Path, project_name: str, file_paths: list[str]
) -> list[ScaffoldResult]:
    project_dir = base_path / project_name
    project_dir.mkdir(parents=True, exist_ok=True)

    results: list[ScaffoldResult] = []
    for file_path in file_paths:
        result = _create_item(project_dir, file_path)
        results.append(result)
    return results


def _create_item(project_dir: Path, item_path: str) -> ScaffoldResult:
    cleaned = item_path.rstrip("/\\")
    is_directory = item_path.endswith("/") or item_path.endswith("\\")
    target = project_dir / cleaned

    try:
        if is_directory:
            target.mkdir(parents=True, exist_ok=True)
            return ScaffoldResult(
                path=target, item_type="directory", created=True, error=None
            )
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.touch(exist_ok=True)
            return ScaffoldResult(
                path=target, item_type="file", created=True, error=None
            )
    except OSError as e:
        return ScaffoldResult(
            path=target,
            item_type="directory" if is_directory else "file",
            created=False,
            error=str(e),
        )
