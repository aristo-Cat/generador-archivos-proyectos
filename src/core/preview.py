def render_tree(paths: tuple[str, ...], root_name: str) -> str:
    tree = _build_tree_structure(paths)
    lines = [f"{root_name}/"]
    _render_node(tree, lines, prefix="")
    return "\n".join(lines)


def _build_tree_structure(paths: tuple[str, ...]) -> dict:
    root: dict = {}
    for path in paths:
        is_dir = path.endswith("/") or path.endswith("\\")
        cleaned = path.rstrip("/\\")
        parts = cleaned.split("/")

        current = root
        for i, part in enumerate(parts):
            is_last_part = i == len(parts) - 1
            if part not in current:
                current[part] = {"__is_dir__": True, "__children__": {}}
            if is_last_part and not is_dir:
                current[part]["__is_dir__"] = False
            current = current[part]["__children__"]
    return root


def _render_node(node: dict, lines: list[str], prefix: str) -> None:
    entries = sorted(
        node.items(),
        key=lambda item: (not item[1]["__is_dir__"], item[0]),
    )

    for idx, (name, info) in enumerate(entries):
        is_last = idx == len(entries) - 1
        connector = "└── " if is_last else "├── "
        display_name = f"{name}/" if info["__is_dir__"] else name
        lines.append(f"{prefix}{connector}{display_name}")

        if info["__children__"]:
            extension = "    " if is_last else "│   "
            _render_node(info["__children__"], lines, prefix + extension)
