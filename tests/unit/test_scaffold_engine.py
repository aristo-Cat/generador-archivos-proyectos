import pytest
from pathlib import Path
from src.core.scaffold_engine import ScaffoldResult, create_project


class TestScaffoldResult:
    def test_is_frozen(self):
        result = ScaffoldResult(
            path=Path("test"), item_type="file", created=True, error=None
        )
        with pytest.raises(AttributeError):
            result.created = False

    def test_has_all_fields(self):
        result = ScaffoldResult(
            path=Path("test/dir"), item_type="directory", created=True, error=None
        )
        assert result.path == Path("test/dir")
        assert result.item_type == "directory"
        assert result.created is True
        assert result.error is None

    def test_error_field(self):
        result = ScaffoldResult(
            path=Path("fail"), item_type="file", created=False, error="Permission denied"
        )
        assert result.created is False
        assert result.error == "Permission denied"


class TestCreateProject:
    def test_creates_project_directory(self, tmp_path):
        results = create_project(tmp_path, "myproject", ["README.md"])
        assert (tmp_path / "myproject").is_dir()

    def test_creates_single_file(self, tmp_path):
        results = create_project(tmp_path, "myproject", ["README.md"])
        assert (tmp_path / "myproject" / "README.md").is_file()

    def test_creates_directory_entry(self, tmp_path):
        results = create_project(tmp_path, "myproject", ["src/"])
        assert (tmp_path / "myproject" / "src").is_dir()

    def test_creates_nested_file(self, tmp_path):
        results = create_project(tmp_path, "myproject", ["src/__init__.py"])
        assert (tmp_path / "myproject" / "src" / "__init__.py").is_file()

    def test_returns_scaffold_results(self, tmp_path):
        file_paths = ["README.md", "src/", "src/__init__.py"]
        results = create_project(tmp_path, "myproject", file_paths)
        assert len(results) == len(file_paths)
        assert all(isinstance(r, ScaffoldResult) for r in results)

    def test_all_results_created_true(self, tmp_path):
        file_paths = ["README.md", "src/", "src/__init__.py"]
        results = create_project(tmp_path, "myproject", file_paths)
        assert all(r.created is True for r in results)
        assert all(r.error is None for r in results)

    def test_result_item_types_correct(self, tmp_path):
        file_paths = ["src/", "README.md"]
        results = create_project(tmp_path, "myproject", file_paths)
        dir_results = [r for r in results if r.item_type == "directory"]
        file_results = [r for r in results if r.item_type == "file"]
        assert len(dir_results) == 1
        assert len(file_results) == 1

    def test_empty_file_paths_creates_only_project_dir(self, tmp_path):
        results = create_project(tmp_path, "myproject", [])
        assert (tmp_path / "myproject").is_dir()
        assert len(results) == 0

    def test_existing_project_dir_no_error(self, tmp_path):
        (tmp_path / "myproject").mkdir()
        results = create_project(tmp_path, "myproject", ["README.md"])
        assert (tmp_path / "myproject" / "README.md").is_file()

    def test_backslash_directory_path(self, tmp_path):
        results = create_project(tmp_path, "myproject", ["src\\"])
        assert (tmp_path / "myproject" / "src").is_dir()

    def test_deeply_nested_structure(self, tmp_path):
        paths = ["a/b/c/d/file.py"]
        results = create_project(tmp_path, "proj", paths)
        assert (tmp_path / "proj" / "a" / "b" / "c" / "d" / "file.py").is_file()
        assert results[0].created is True
