#!/usr/bin/env python3
"""Build modular Pyodide HTML playgrounds (``lite`` < 600 KB + lazy ``full1d`` overlay).

Usage::

    # Default: builds compact demo/chebfun_playground.html (< 600 KB) + demo/chebfun_full1d.zip
    uv run python targets/pyodide/scripts/build_demo_html.py --profile lite

    # Standalone single-file full1d HTML (all 35 classes embedded)
    uv run python targets/pyodide/scripts/build_demo_html.py --profile full1d

    # Dedicated 2D/3D WebGL + Spin PDE playground + demo/chebfun_nd.zip overlay
    uv run python targets/pyodide/scripts/build_demo_html.py --profile nd

    # Build lite (+ full1d overlay), standalone full1d, and nd (+ nd overlay)
    uv run python targets/pyodide/scripts/build_demo_html.py --profile all
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import io
import json
import re
import tokenize
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

ProfileName = Literal["lite", "full1d"]

# Compact core1d + AAA translated subset embedded in the < 600 KB ``lite`` single-file HTML.
LITE_TRANSLATED_CLASSES: frozenset[str] = frozenset(
    {
        "onefun",
        "smoothfun",
        "chebtech",
        "chebtech2",
    }
)

LITE_TRANSLATED_ROOT_FUNCS: frozenset[str] = frozenset(
    {
        "__init__.py",
        "_lazy.py",
        "aaa.py",
        "bary.py",
        "baryWeights.py",
        "barymat.py",
        "chebpts.py",
        "cumsummat.py",
        "diffmat.py",
        "intmat.py",
        "prz.py",
        "reval.py",
        "standardChop.py",
    }
)

# Backend compiler modules not needed for live MATLAB->NumPy execution in the lite browser bundle.
LITE_EXCLUDED_FILES: frozenset[str] = frozenset(
    {
        "jax_runtime.py",
        "jax_visitor.py",
        "class_emitter.py",
        "manifest.py",
    }
)

FULL1D_EXCLUDED_FILES: frozenset[str] = frozenset({"jax_runtime.py"})


@dataclass(frozen=True, slots=True)
class BundleStats:
    """Metadata for a built Pyodide archive or HTML artifact."""

    profile: str
    output_path: Path
    file_count: int
    zip_bytes: int
    html_bytes: int = 0


def _find_antlr4_dir() -> Path:
    spec = importlib.util.find_spec("antlr4")
    if spec is None or not spec.submodule_search_locations:
        msg = "Could not locate installed antlr4 package in current Python environment"
        raise FileNotFoundError(msg)
    return Path(next(iter(spec.submodule_search_locations))).resolve()


def collect_bundle_files(repo_root: Path, profile: ProfileName) -> list[tuple[Path, str]]:
    """Collect ``(source_path, archive_relpath)`` pairs for the given bundle *profile*."""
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
    excluded = LITE_EXCLUDED_FILES if profile == "lite" else FULL1D_EXCLUDED_FILES

    collected: list[tuple[Path, str]] = []
    seen_arcs: set[str] = set()
    for scan_root, rel_base in source_roots:
        for py_file in sorted(scan_root.rglob("*.py")):
            if "__pycache__" in py_file.parts:
                continue
            if py_file.name in excluded:
                continue
            arcname = py_file.relative_to(rel_base).as_posix()
            parts = arcname.split("/")
            if (
                profile == "lite"
                and len(parts) >= 3
                and parts[0] == "chebfun_target"
                and parts[1] == "translated"
            ):
                if len(parts) == 3:
                    if parts[2] not in LITE_TRANSLATED_ROOT_FUNCS:
                        continue
                elif parts[2] not in LITE_TRANSLATED_CLASSES:
                    continue
            if arcname in seen_arcs:
                continue
            seen_arcs.add(arcname)
            collected.append((py_file, arcname))
    return collected


def _strip_python_comments(src: str) -> str:
    """Strip Python ``#`` comments and non-string blank lines without altering code or literals."""
    lines = src.splitlines(keepends=True)
    comment_cols: dict[int, int] = {}
    code_lines: set[int] = set()
    for toktype, _ttext, (slineno, scol), (elineno, _ecol), _line in tokenize.generate_tokens(
        io.StringIO(src).readline
    ):
        if toktype == tokenize.COMMENT:
            comment_cols.setdefault(slineno, scol)
        elif toktype not in (
            tokenize.NL,
            tokenize.ENCODING,
            tokenize.ENDMARKER,
            tokenize.INDENT,
            tokenize.DEDENT,
        ):
            for ln in range(slineno, elineno + 1):
                code_lines.add(ln)
    out: list[str] = []
    for idx, line in enumerate(lines, 1):
        if idx in comment_cols:
            prefix = line[: comment_cols[idx]].rstrip()
            if prefix:
                out.append(prefix + "\n")
        elif idx in code_lines:
            out.append(line)
    return "".join(out)


def _pack_zip_bytes(files: list[tuple[Path, str]]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for src_path, arcname in files:
            src_text = src_path.read_text(encoding="utf-8")
            compact = _strip_python_comments(src_text)
            info = zipfile.ZipInfo(filename=arcname, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, compact.encode("utf-8"), compresslevel=9)
    return buf.getvalue()


def build_workspace_zip_b64(
    repo_root: Path, profile: ProfileName = "lite"
) -> tuple[str, int, int]:
    """Bundle workspace packages + ``antlr4`` for *profile* into a base64-encoded zip."""
    files = collect_bundle_files(repo_root, profile)
    raw_bytes = _pack_zip_bytes(files)
    b64 = base64.b64encode(raw_bytes).decode("ascii")
    return b64, len(files), len(raw_bytes)


def build_full1d_overlay_zip(repo_root: Path, out_path: Path | None = None) -> BundleStats:
    """Build ``demo/chebfun_full1d.zip`` containing ONLY files in ``full1d`` beyond ``lite``."""
    lite_arcs = {arc for _, arc in collect_bundle_files(repo_root, "lite")}
    full_files = collect_bundle_files(repo_root, "full1d")
    delta_files = [(src, arc) for src, arc in full_files if arc not in lite_arcs]
    raw_bytes = _pack_zip_bytes(delta_files)

    dest = out_path if out_path is not None else repo_root / "demo" / "chebfun_full1d.zip"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw_bytes)
    print(
        f"Built {dest.relative_to(repo_root)} "
        f"(full1d overlay: {len(delta_files)} .py files, {len(raw_bytes) / 1024:.1f} KB zip)"
    )
    return BundleStats(
        profile="full1d_overlay",
        output_path=dest,
        file_count=len(delta_files),
        zip_bytes=len(raw_bytes),
    )


def collect_nd_files(repo_root: Path) -> list[tuple[Path, str]]:
    """Collect ``chebfun_nd`` pure-Python source files for the lazy 2D/3D/spin overlay."""
    nd_src_root = repo_root / "targets" / "chebfun-nd" / "src"
    collected: list[tuple[Path, str]] = []
    for py_file in sorted(nd_src_root.rglob("*.py")):
        if "__pycache__" in py_file.parts:
            continue
        arcname = py_file.relative_to(nd_src_root).as_posix()
        collected.append((py_file, arcname))
    return collected


def build_nd_overlay_zip(repo_root: Path, out_path: Path | None = None) -> BundleStats:
    """Build ``demo/chebfun_nd.zip`` containing ``targets/chebfun-nd/src/chebfun_nd``."""
    nd_files = collect_nd_files(repo_root)
    raw_bytes = _pack_zip_bytes(nd_files)
    dest = out_path if out_path is not None else repo_root / "demo" / "chebfun_nd.zip"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw_bytes)
    print(
        f"Built {dest.relative_to(repo_root)} "
        f"(nd overlay: {len(nd_files)} .py files, {len(raw_bytes) / 1024:.1f} KB zip)"
    )
    return BundleStats(
        profile="nd_overlay",
        output_path=dest,
        file_count=len(nd_files),
        zip_bytes=len(raw_bytes),
    )


def build_nd_demo_html(
    repo_root: Path | None = None,
    *,
    with_overlays: bool = True,
) -> Path:
    """Generate the dedicated 2D/3D WebGL playground ``demo/chebfun_nd_playground.html``."""
    root = repo_root.resolve() if repo_root is not None else Path(__file__).resolve().parents[3]
    demo_src = root / "targets" / "pyodide" / "demo"
    template_path = demo_src / "template_nd.html"
    examples_path = demo_src / "examples_nd.json"
    out_path = root / "demo" / "chebfun_nd_playground.html"

    template = _compact_template_css(template_path.read_text(encoding="utf-8"))
    examples = json.loads(examples_path.read_text(encoding="utf-8"))
    b64_zip, file_count, zip_size = build_workspace_zip_b64(root, profile="lite")

    html = (
        template.replace("__WORKSPACE_ZIP_B64__", b64_zip)
        .replace("__EXAMPLES_JSON__", json.dumps(examples))
        .replace("__FULL1D_ASSET__", "chebfun_full1d.zip")
        .replace("__ND_ASSET__", "chebfun_nd.zip")
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    html_kb = len(html.encode("utf-8")) / 1024.0
    print(
        f"Built {out_path.relative_to(root)} "
        f"[profile=nd] ({file_count} base .py files, {zip_size / 1024:.1f} KB base zip, "
        f"{html_kb:.1f} KB HTML)"
    )

    if with_overlays:
        build_full1d_overlay_zip(root)
        build_nd_overlay_zip(root)

    return out_path


def _compact_template_css(html: str) -> str:
    """Trim harmless CSS comments & indentation inside ``<style>`` to preserve lite budget."""

    def _minify_style(m: re.Match[str]) -> str:
        css = re.sub(r"/\*.*?\*/", "", m.group(1), flags=re.DOTALL)
        css = re.sub(r"\s+", " ", css)
        css = re.sub(r"\s*([{:;,}])\s*", r"\1", css).strip()
        return f"<style>{css}</style>"

    return re.sub(r"<style>(.*?)</style>", _minify_style, html, count=1, flags=re.DOTALL)


def build_demo_html(
    repo_root: Path | None = None,
    *,
    profile: ProfileName = "lite",
    with_overlay: bool = True,
    max_lite_kb: float = 600.0,
) -> Path:
    """Generate the Pyodide HTML playground for *profile* and return its path.

    - ``profile='lite'`` (default) writes ``demo/chebfun_playground.html`` (verified
      ``< max_lite_kb``) plus the lazy-loadable ``demo/chebfun_full1d.zip`` overlay.
    - ``profile='full1d'`` writes standalone ``demo/chebfun_playground_full1d.html``.
    """
    root = repo_root.resolve() if repo_root is not None else Path(__file__).resolve().parents[3]
    demo_src = root / "targets" / "pyodide" / "demo"
    template_path = demo_src / "template.html"
    examples_path = demo_src / "examples.json"
    out_path = (
        root / "demo" / "chebfun_playground.html"
        if profile == "lite"
        else root / "demo" / "chebfun_playground_full1d.html"
    )

    template = _compact_template_css(template_path.read_text(encoding="utf-8"))
    examples = json.loads(examples_path.read_text(encoding="utf-8"))
    b64_zip, file_count, zip_size = build_workspace_zip_b64(root, profile=profile)

    full1d_asset = "chebfun_full1d.zip" if profile == "lite" else ""
    html = (
        template.replace("__WORKSPACE_ZIP_B64__", b64_zip)
        .replace("__EXAMPLES_JSON__", json.dumps(examples))
        .replace("__BUNDLE_PROFILE__", profile)
        .replace("__FULL1D_ASSET__", full1d_asset)
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(html, encoding="utf-8")
    html_kb = len(html.encode("utf-8")) / 1024.0
    print(
        f"Built {out_path.relative_to(root)} "
        f"[profile={profile}] ({file_count} .py files, {zip_size / 1024:.1f} KB zip, "
        f"{html_kb:.1f} KB total HTML)"
    )

    if profile == "lite" and max_lite_kb > 0 and html_kb >= max_lite_kb:
        msg = f"Lite HTML bundle exceeded {max_lite_kb:.1f} KB budget: {html_kb:.1f} KB"
        raise ValueError(msg)

    if profile == "lite" and with_overlay:
        build_full1d_overlay_zip(root)

    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build modular Pyodide Chebfun playground bundles")
    parser.add_argument(
        "--profile",
        choices=("lite", "full1d", "nd", "all"),
        default="lite",
        help="Bundle profile to build (default: lite + chebfun_full1d.zip overlay)",
    )
    parser.add_argument(
        "--max-lite-kb",
        type=float,
        default=600.0,
        help="Maximum allowed total HTML size in KB for the lite profile (default: 600)",
    )
    args = parser.parse_args()
    if args.profile in ("lite", "all"):
        build_demo_html(profile="lite", with_overlay=True, max_lite_kb=args.max_lite_kb)
    if args.profile in ("full1d", "all"):
        build_demo_html(profile="full1d", with_overlay=False)
    if args.profile in ("nd", "all"):
        build_nd_demo_html(with_overlays=(args.profile == "nd"))
        if args.profile == "all":
            build_nd_overlay_zip(Path(__file__).resolve().parents[3])


if __name__ == "__main__":
    main()
