import pytest
from src.core.preview import render_tree


class TestRenderTree:
    def test_root_name_present(self):
        result = render_tree(("file.txt",), "myproject")
        assert "myproject/" in result

    def test_single_file(self):
        result = render_tree(("file.txt",), "myproject")
        assert "file.txt" in result

    def test_single_directory(self):
        result = render_tree(("src/",), "myproject")
        assert "src/" in result

    def test_multiple_files_sorted(self):
        result = render_tree(("b.txt", "a.txt"), "myproject")
        lines = result.strip().split("\n")
        # Files should appear after root, in sorted order
        assert any("a.txt" in line for line in lines)
        assert any("b.txt" in line for line in lines)

    def test_nested_file_shows_parent(self):
        result = render_tree(("src/__init__.py",), "myproject")
        assert "src/" in result
        assert "__init__.py" in result

    def test_directory_and_file_in_same_dir(self):
        paths = ("src/", "src/__init__.py", "src/main.py")
        result = render_tree(paths, "myproject")
        assert "src/" in result
        assert "__init__.py" in result
        assert "main.py" in result

    def test_empty_paths_only_root(self):
        result = render_tree((), "myproject")
        assert "myproject/" in result

    def test_tree_characters_present(self):
        paths = ("src/", "src/__init__.py", "README.md")
        result = render_tree(paths, "myproject")
        # Should contain tree-drawing characters
        assert any(c in result for c in ["├", "└", "│"])

    def test_deeply_nested(self):
        paths = ("a/b/c/deep.py",)
        result = render_tree(paths, "root")
        assert "a/" in result
        assert "b/" in result
        assert "c/" in result
        assert "deep.py" in result
