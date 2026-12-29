#!/usr/bin/env python3
"""Validate per-component Semantic Versioning consistency across the workspace.

Checks that every Python workspace package (`packages/*`, `targets/*`) and
`targets/pyodide/package.json` declares a valid SemVer string matching its
corresponding pure-Python ``__version__`` constant (Pyodide-safe, no ``.dist-info``
dependency).

Usage::

    uv run python scripts/check_versions.py
    uv run python scripts/check_versions.py --print-table
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

SEMVER_RE: re.Pattern[str] = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


@dataclass(frozen=True, slots=True)
class ComponentVersion:
    """Resolved version metadata for a single workspace component."""

    name: str
    manifest_relpath: str
    manifest_version: str
    code_relpath: str
    code_version: str | None
    import_name: str | None


def is_valid_semver(version: str) -> bool:
    """Return True iff *version* conforms to Semantic Versioning 2.0.0."""
    return bool(SEMVER_RE.match(version))


def _extract_version_from_py(py_path: Path) -> str | None:
    """Parse ``__version__ = "..."`` from *py_path* via AST without executing it."""
    if not py_path.is_file():
        return None
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    for node in tree.body:
        if isinstance(node, ast.AnnAssign):
            if (
                isinstance(node.target, ast.Name)
                and node.target.id == "__version__"
                and isinstance(node.value, ast.Constant)
                and isinstance(node.value.value, str)
            ):
                return node.value.value
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if (
                    isinstance(target, ast.Name)
                    and target.id == "__version__"
                    and isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)
                ):
                    return node.value.value
    return None


def _discover_python_package_version_file(pkg_dir: Path) -> tuple[Path, str]:
    src_dir = pkg_dir / "src"
    candidates = sorted(
        p for p in src_dir.iterdir() if p.is_dir() and (p / "__init__.py").is_file()
    )
    if len(candidates) != 1:
        msg = f"Expected exactly 1 Python package under {src_dir}, found {len(candidates)}"
        raise ValueError(msg)
    pkg_mod_dir = candidates[0]
    ver_file = pkg_mod_dir / "_version.py"
    return (ver_file if ver_file.is_file() else pkg_mod_dir / "__init__.py"), pkg_mod_dir.name


def collect_component_versions(repo_root: Path) -> list[ComponentVersion]:
    """Discover all versioned workspace components and their declared versions."""
    root = repo_root.resolve()
    root_pyproject = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    workspace_cfg = root_pyproject.get("tool", {}).get("uv", {}).get("workspace", {})
    members: list[str] = list(workspace_cfg.get("members", []))

    pkg_dirs: list[Path] = []
    for pattern in members:
        for match in sorted(root.glob(pattern)):
            if match.is_dir() and (match / "pyproject.toml").is_file():
                pkg_dirs.append(match)

    components: list[ComponentVersion] = []
    for pkg_dir in pkg_dirs:
        pyproject_path = pkg_dir / "pyproject.toml"
        data = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
        proj = data["project"]
        name = str(proj["name"])
        manifest_ver = str(proj["version"])
        code_path, import_name = _discover_python_package_version_file(pkg_dir)
        code_ver = _extract_version_from_py(code_path)
        components.append(
            ComponentVersion(
                name=name,
                manifest_relpath=pyproject_path.relative_to(root).as_posix(),
                manifest_version=manifest_ver,
                code_relpath=code_path.relative_to(root).as_posix(),
                code_version=code_ver,
                import_name=import_name,
            )
        )

    # Also validate targets/pyodide/package.json <-> chebfun_playground_runtime.py
    pyodide_pkg_json = root / "targets" / "pyodide" / "package.json"
    if pyodide_pkg_json.is_file():
        pj = json.loads(pyodide_pkg_json.read_text(encoding="utf-8"))
        rt_py = root / "targets" / "pyodide" / "src" / "chebfun_playground_runtime.py"
        components.append(
            ComponentVersion(
                name=str(pj["name"]),
                manifest_relpath=pyodide_pkg_json.relative_to(root).as_posix(),
                manifest_version=str(pj["version"]),
                code_relpath=rt_py.relative_to(root).as_posix(),
                code_version=_extract_version_from_py(rt_py),
                import_name=None,
            )
        )

    return components


def validate_component_versions(repo_root: Path) -> tuple[list[ComponentVersion], list[str]]:
    """Validate all workspace component versions and return ``(components, errors)``."""
    components = collect_component_versions(repo_root)
    errors: list[str] = []
    for comp in components:
        if not is_valid_semver(comp.manifest_version):
            errors.append(
                f"{comp.name}: manifest version {comp.manifest_version!r} in "
                f"{comp.manifest_relpath} is not valid SemVer 2.0.0"
            )
        if comp.code_version is None:
            errors.append(
                f"{comp.name}: missing __version__ string constant in {comp.code_relpath}"
            )
        elif comp.code_version != comp.manifest_version:
            errors.append(
                f"{comp.name}: version mismatch — {comp.manifest_relpath} has "
                f"{comp.manifest_version!r} but {comp.code_relpath} has {comp.code_version!r}"
            )
    return components, errors


def format_version_table(components: list[ComponentVersion]) -> str:
    """Format component versions as a Markdown table."""
    lines = [
        "| Component | Version | Manifest | Python Constant |",
        "|---|---:|---|---|",
    ]
    for comp in components:
        lines.append(
            f"| `{comp.name}` | `{comp.manifest_version}` | "
            f"`{comp.manifest_relpath}` | `{comp.code_relpath}` |"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate workspace per-component SemVer metadata")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Repository root directory",
    )
    parser.add_argument(
        "--print-table",
        action="store_true",
        help="Print a Markdown table of component versions",
    )
    args = parser.parse_args()
    components, errors = validate_component_versions(args.repo_root)
    if args.print_table:
        print(format_version_table(components))
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    if not args.print_table:
        print(f"OK: {len(components)} components verified with consistent SemVer 2.0.0 metadata.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
