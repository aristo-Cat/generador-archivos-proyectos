import pytest
from pathlib import Path
from src.core.validators import (
    validate_project_name,
    validate_base_path,
    validate_template_index,
)
from src.core.templates import ALL_TEMPLATES


class TestValidateProjectName:
    def test_valid_name_stripped(self):
        assert validate_project_name("  my_project  ") == "my_project"

    def test_simple_name(self):
        assert validate_project_name("myproject") == "myproject"

    def test_name_with_hyphens(self):
        assert validate_project_name("my-project") == "my-project"

    def test_name_with_underscores(self):
        assert validate_project_name("my_project_v2") == "my_project_v2"

    def test_name_with_numbers(self):
        assert validate_project_name("project123") == "project123"

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_project_name("")

    def test_whitespace_only_raises(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_project_name("   ")

    def test_name_with_spaces_raises(self):
        with pytest.raises(ValueError, match="invalid characters"):
            validate_project_name("my project")

    def test_name_with_slash_raises(self):
        with pytest.raises(ValueError, match="invalid characters"):
            validate_project_name("my/project")

    def test_name_with_backslash_raises(self):
        with pytest.raises(ValueError, match="invalid characters"):
            validate_project_name("my\\project")

    def test_name_with_colon_raises(self):
        with pytest.raises(ValueError, match="invalid characters"):
            validate_project_name("my:project")

    def test_name_with_dot_raises(self):
        with pytest.raises(ValueError, match="invalid characters"):
            validate_project_name("my.project")

    def test_name_starting_with_hyphen_raises(self):
        with pytest.raises(ValueError, match="cannot start with"):
            validate_project_name("-myproject")

    def test_name_starting_with_underscore_raises(self):
        with pytest.raises(ValueError, match="cannot start with"):
            validate_project_name("_myproject")


class TestValidateBasePath:
    def test_valid_directory(self, tmp_path):
        result = validate_base_path(str(tmp_path))
        assert result == tmp_path

    def test_nonexistent_path_raises(self):
        with pytest.raises(ValueError, match="does not exist"):
            validate_base_path("/nonexistent/path/xyz")

    def test_file_path_raises(self, tmp_path):
        file_path = tmp_path / "file.txt"
        file_path.touch()
        with pytest.raises(ValueError, match="not a directory"):
            validate_base_path(str(file_path))

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            validate_base_path("")


class TestValidateTemplateIndex:
    def test_valid_index_zero(self):
        result = validate_template_index(0, ALL_TEMPLATES)
        assert result == ALL_TEMPLATES[0]

    def test_valid_index_last(self):
        last_idx = len(ALL_TEMPLATES) - 1
        result = validate_template_index(last_idx, ALL_TEMPLATES)
        assert result == ALL_TEMPLATES[last_idx]

    def test_negative_index_raises(self):
        with pytest.raises(ValueError, match="out of range"):
            validate_template_index(-1, ALL_TEMPLATES)

    def test_index_too_large_raises(self):
        with pytest.raises(ValueError, match="out of range"):
            validate_template_index(len(ALL_TEMPLATES), ALL_TEMPLATES)
