import pytest
from src.core.templates import (
    ProjectTemplate,
    PYTHON_CLI_TOOL,
    WEB_BACKEND_API,
    DATA_SCIENCE,
    ALL_TEMPLATES,
)


class TestProjectTemplate:
    def test_is_frozen_dataclass(self):
        with pytest.raises(AttributeError):
            PYTHON_CLI_TOOL.name = "changed"

    def test_has_required_fields(self):
        for template in ALL_TEMPLATES:
            assert isinstance(template.name, str)
            assert isinstance(template.description, str)
            assert isinstance(template.paths, tuple)
            assert len(template.name) > 0
            assert len(template.description) > 0
            assert len(template.paths) > 0


class TestPythonCliTool:
    def test_name(self):
        assert PYTHON_CLI_TOOL.name == "Python CLI Tool"

    def test_paths_include_essentials(self):
        assert "main.py" in PYTHON_CLI_TOOL.paths
        assert "README.md" in PYTHON_CLI_TOOL.paths
        assert "requirements.txt" in PYTHON_CLI_TOOL.paths

    def test_paths_include_src_package(self):
        assert "src/" in PYTHON_CLI_TOOL.paths
        assert "src/__init__.py" in PYTHON_CLI_TOOL.paths

    def test_paths_include_tests(self):
        assert "tests/" in PYTHON_CLI_TOOL.paths
        assert "tests/__init__.py" in PYTHON_CLI_TOOL.paths
        assert "tests/test_main.py" in PYTHON_CLI_TOOL.paths


class TestWebBackendApi:
    def test_name(self):
        assert WEB_BACKEND_API.name == "Web Backend API"

    def test_paths_include_app_package(self):
        assert "app/" in WEB_BACKEND_API.paths
        assert "app/__init__.py" in WEB_BACKEND_API.paths
        assert "app/main.py" in WEB_BACKEND_API.paths

    def test_paths_include_routes(self):
        assert "routes/" in WEB_BACKEND_API.paths
        assert "routes/health.py" in WEB_BACKEND_API.paths

    def test_paths_include_config(self):
        assert "config/" in WEB_BACKEND_API.paths
        assert "config/settings.py" in WEB_BACKEND_API.paths
        assert ".env.example" in WEB_BACKEND_API.paths


class TestDataScience:
    def test_name(self):
        assert DATA_SCIENCE.name == "Data Science"

    def test_paths_include_notebooks(self):
        assert "notebooks/" in DATA_SCIENCE.paths

    def test_paths_include_data_dirs(self):
        assert "data/" in DATA_SCIENCE.paths
        assert "data/raw/" in DATA_SCIENCE.paths
        assert "data/processed/" in DATA_SCIENCE.paths

    def test_paths_include_pipeline(self):
        assert "src/pipeline.py" in DATA_SCIENCE.paths


class TestAllTemplates:
    def test_contains_three_templates(self):
        assert len(ALL_TEMPLATES) == 3

    def test_is_tuple(self):
        assert isinstance(ALL_TEMPLATES, tuple)

    def test_unique_names(self):
        names = [t.name for t in ALL_TEMPLATES]
        assert len(names) == len(set(names))
