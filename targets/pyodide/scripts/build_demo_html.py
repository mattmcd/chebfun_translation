#!/usr/bin/env python3
"""Build the single self-contained Pyodide HTML demo at ``demo/chebfun_playground.html``."""

from __future__ import annotations

import base64
import importlib.util
import io
import json
import zipfile
from pathlib import Path


def _find_antlr4_dir() -> Path:
    spec = importlib.util.find_spec("antlr4")
    if spec is None or not spec.submodule_search_locations:
        msg = "Could not locate installed antlr4 package in current Python environment"
        raise FileNotFoundError(msg)
    return Path(next(iter(spec.submodule_search_locations))).resolve()


def build_workspace_zip_b64(repo_root: Path) -> tuple[str, int, int]:
    """Bundle all pure-Python workspace packages + ``antlr4`` into a base64-encoded zip."""
    antlr4_dir = _find_antlr4_dir()
    pkg_dirs = [
        repo_root / "packages" / "matlab-antlr" / "src",
        repo_root / "packages" / "matlab-ir" / "src",
        repo_root / "packages" / "matlab-backends" / "src",
        repo_root / "packages" / "matlab-runtime-numpy" / "src",
        repo_root / "packages" / "chebfun-dsl" / "src",
        repo_root / "targets" / "chebfun" / "src",
        repo_root / "targets" / "pyodide" / "src",
    ]
    source_roots: list[tuple[Path, Path]] = [(d, d) for d in pkg_dirs] + [
        (antlr4_dir, antlr4_dir.parent),
    ]

    buf = io.BytesIO()
    file_count = 0
    seen_arcs: set[str] = set()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for scan_root, rel_base in source_roots:
            for py_file in sorted(scan_root.rglob("*.py")):
                if "__pycache__" in py_file.parts:
                    continue
                # Omit JAX-only runtime from browser Pyodide bundle (JAX isn't in Pyodide)
                if py_file.name == "jax_runtime.py":
                    continue
                arcname = py_file.relative_to(rel_base).as_posix()
                if arcname in seen_arcs:
                    continue
                seen_arcs.add(arcname)
                zf.write(py_file, arcname)
                file_count += 1

    raw_bytes = buf.getvalue()
    b64 = base64.b64encode(raw_bytes).decode("ascii")
    return b64, file_count, len(raw_bytes)


def build_demo_html(repo_root: Path | None = None) -> Path:
    """Generate ``demo/chebfun_playground.html`` and return its path."""
    root = repo_root.resolve() if repo_root is not None else Path(__file__).resolve().parents[3]
    demo_src = root / "targets" / "pyodide" / "demo"
    template_path = demo_src / "template.html"
    examples_path = demo_src / "examples.json"
    out_path = root / "demo" / "chebfun_playground.html"

    template = template_path.read_text(encoding="utf-8")
    examples = json.loads(examples_path.read_text(encoding="utf-8"))
    b64_zip, file_count, zip_size = build_workspace_zip_b64(root)

    html = template.replace("__WORKSPACE_ZIP_B64__", b64_zip).replace(
        "__EXAMPLES_JSON__", json.dumps(examples)
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    print(
        f"Built {out_path.relative_to(root)} "
        f"({file_count} .py files, {zip_size / 1024:.1f} KB zip, "
        f"{len(html) / 1024:.1f} KB total HTML)"
    )
    return out_path


if __name__ == "__main__":
    build_demo_html()
