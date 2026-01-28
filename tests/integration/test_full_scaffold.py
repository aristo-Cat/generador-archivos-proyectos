import pytest
from pathlib import Path
from src.core.templates import ALL_TEMPLATES
from src.core.scaffold_engine import create_project
from src.core.validators import validate_project_name, validate_base_path


class TestFullScaffold:
    @pytest.mark.parametrize("template", ALL_TEMPLATES, ids=lambda t: t.name)
    def test_template_scaffold_creates_all_paths(self, tmp_path, template):
        project_name = "test_project"
        results = create_project(tmp_path, project_name, list(template.paths))
        project_dir = tmp_path / project_name

        assert project_dir.is_dir()
        assert len(results) == len(template.paths)
        assert all(r.created is True for r in results)

        for result in results:
            if result.item_type == "directory":
                assert result.path.is_dir(), f"Directory not created: {result.path}"
            else:
                assert result.path.is_file(), f"File not created: {result.path}"

    @pytest.mark.parametrize("template", ALL_TEMPLATES, ids=lambda t: t.name)
    def test_template_paths_match_disk(self, tmp_path, template):
        project_name = "verify_project"
        results = create_project(tmp_path, project_name, list(template.paths))
        project_dir = tmp_path / project_name

        for path_str in template.paths:
            is_dir = path_str.endswith("/") or path_str.endswith("\\")
            cleaned = path_str.rstrip("/\\")
            target = project_dir / cleaned
            if is_dir:
                assert target.is_dir(), f"Expected directory: {cleaned}"
            else:
                assert target.is_file(), f"Expected file: {cleaned}"

    def test_full_workflow_with_validation(self, tmp_path):
        name = validate_project_name("  my-valid-project  ")
        base = validate_base_path(str(tmp_path))
        template = ALL_TEMPLATES[0]

        results = create_project(base, name, list(template.paths))

        assert (tmp_path / "my-valid-project").is_dir()
        assert all(r.created is True for r in results)
        assert all(r.error is None for r in results)
