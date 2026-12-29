"""Pyodide target verification: wheel purity, modular lite/full1d bundles & Appendix B WASM."""

from __future__ import annotations

import shutil
import subprocess
import zipfile
from pathlib import Path

import pytest

_PYODIDE_ALLOWED_DEPS = {"numpy", "scipy", "matlab-runtime-numpy", "chebfun-target"}


def _find_repo_root() -> Path:
    origin = Path(__file__).resolve()
    for candidate in (origin, *origin.parents):
        if (candidate / "pyproject.toml").is_file() and (
            candidate / "targets" / "pyodide"
        ).is_dir():
            return candidate
    msg = f"Could not locate repository root from {origin}"
    raise FileNotFoundError(msg)


def _assert_pure_python_wheel(wheel_path: Path) -> None:
    assert wheel_path.name.endswith("-py3-none-any.whl"), f"Not a pure-Python wheel: {wheel_path}"
    with zipfile.ZipFile(wheel_path) as zf:
        names = zf.namelist()
        native = [n for n in names if n.endswith((".so", ".pyd", ".dll", ".dylib"))]
        assert not native, f"Wheel {wheel_path.name} contains native extensions: {native}"

        meta_files = [n for n in names if n.endswith("/METADATA")]
        assert len(meta_files) == 1
        meta = zf.read(meta_files[0]).decode("utf-8")
        for line in meta.splitlines():
            if line.startswith("Requires-Dist:"):
                dep_spec = line.split(":", 1)[1].strip()
                dep_name = dep_spec.split()[0].split(">=")[0].split("==")[0].split("<")[0].strip()
                assert dep_name in _PYODIDE_ALLOWED_DEPS, (
                    f"Dependency {dep_name!r} in {wheel_path.name} is outside Pyodide built-ins"
                )


def _require_node_and_pyodide(repo_root: Path) -> tuple[str, Path]:
    pyodide_dir = repo_root / "targets" / "pyodide"
    node_bin = shutil.which("node")
    if node_bin is None:
        pytest.skip("Node.js not found on PATH; cannot run Pyodide runner.")
    if not (pyodide_dir / "node_modules" / "pyodide").is_dir():
        pytest.skip("Pyodide npm package not installed; run `npm install` in targets/pyodide.")
    return node_bin, pyodide_dir


def test_playground_runtime_exposes_component_versions() -> None:
    import sys

    repo_root = _find_repo_root()
    pyodide_src = str(repo_root / "targets" / "pyodide" / "src")
    if pyodide_src not in sys.path:
        sys.path.insert(0, pyodide_src)
    import chebfun_nd
    import chebfun_playground_runtime as rt
    import chebfun_target
    import matlab_antlr
    import matlab_backends
    import matlab_runtime_numpy

    versions = rt.get_component_versions()
    assert versions["chebfun-pyodide-runner"] == rt.__version__
    assert versions["matlab-antlr"] == matlab_antlr.__version__
    assert versions["matlab-backends"] == matlab_backends.__version__
    assert versions["matlab-runtime-numpy"] == matlab_runtime_numpy.__version__
    assert versions["chebfun-target"] == chebfun_target.__version__
    assert versions["chebfun-nd"] == chebfun_nd.__version__


def test_runtime_and_chebfun_target_are_pyodide_compatible_pure_python() -> None:
    import chebfun_nd
    import chebfun_target
    import matlab_runtime_numpy

    repo_root = _find_repo_root()
    out_dir = repo_root / "dist"
    for pkg_name in ("matlab-runtime-numpy", "chebfun-target", "chebfun-nd"):
        subprocess.run(
            ["uv", "build", "--package", pkg_name, "--wheel", "--out-dir", str(out_dir)],
            cwd=repo_root,
            check=True,
        )
    _assert_pure_python_wheel(
        out_dir / f"matlab_runtime_numpy-{matlab_runtime_numpy.__version__}-py3-none-any.whl"
    )
    _assert_pure_python_wheel(
        out_dir / f"chebfun_target-{chebfun_target.__version__}-py3-none-any.whl"
    )
    _assert_pure_python_wheel(
        out_dir / f"chebfun_nd-{chebfun_nd.__version__}-py3-none-any.whl"
    )


def test_phase4_vertical_slice_executes_in_pyodide() -> None:
    repo_root = _find_repo_root()
    node_bin, pyodide_dir = _require_node_and_pyodide(repo_root)

    proc = subprocess.run(
        [node_bin, str(pyodide_dir / "run_pyodide_tests.mjs")],
        cwd=pyodide_dir,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, (
        f"Pyodide execution failed (rc={proc.returncode}):\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )
    assert "Pyodide Phase 4 vertical-slice test suite PASSED." in proc.stdout


def test_build_and_verify_modular_demo_html_in_pyodide() -> None:
    """Build compact lite HTML (<600 KB) + full1d overlay and verify all 16 curated examples."""
    repo_root = _find_repo_root()
    node_bin, pyodide_dir = _require_node_and_pyodide(repo_root)
    builder = pyodide_dir / "scripts" / "build_demo_html.py"
    subprocess.run(
        ["uv", "run", "python", str(builder), "--profile", "lite", "--max-lite-kb", "600"],
        cwd=repo_root,
        check=True,
    )

    html_path = repo_root / "demo" / "chebfun_playground.html"
    overlay_path = repo_root / "demo" / "chebfun_full1d.zip"
    assert html_path.is_file()
    assert overlay_path.is_file()
    assert html_path.stat().st_size < 600 * 1024, (
        f"Lite HTML exceeded 600 KB: {html_path.stat().st_size / 1024:.1f} KB"
    )

    html_text = html_path.read_text(encoding="utf-8")
    for placeholder in (
        "__WORKSPACE_ZIP_B64__",
        "__EXAMPLES_JSON__",
        "__BUNDLE_PROFILE__",
        "__FULL1D_ASSET__",
    ):
        assert placeholder not in html_text
    assert 'id="about-area"' in html_text
    assert 'data-mobile-view="about"' in html_text
    assert 'id="about-open-plot"' in html_text
    assert 'id="about-open-python"' in html_text
    assert 'id="about-try-yaml"' in html_text
    assert 'id="pipeline-cue"' in html_text
    assert "Intermediate DSL" in html_text
    assert "The MathWorks, Inc." in html_text
    assert "University of Oxford" in html_text

    proc = subprocess.run(
        [node_bin, str(pyodide_dir / "run_demo_examples_pyodide.mjs")],
        cwd=pyodide_dir,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, (
        f"Pyodide playground demo verification failed (rc={proc.returncode}):\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )
    assert "Pyodide playground verification PASSED" in proc.stdout


def test_full1d_appendix_b_subset_in_pyodide() -> None:
    """Verify 14 Appendix B examples across all 7 categories execute in Pyodide full1d WASM."""
    repo_root = _find_repo_root()
    node_bin, pyodide_dir = _require_node_and_pyodide(repo_root)

    proc = subprocess.run(
        [node_bin, str(pyodide_dir / "run_appendix_b_pyodide.mjs")],
        cwd=pyodide_dir,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, (
        f"Pyodide Appendix B verification failed (rc={proc.returncode}):\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )
    assert "Pyodide Appendix B full1d verification PASSED (14/14 across all 7 categories)." in (
        proc.stdout
    )


def test_build_and_verify_nd_demo_html_in_pyodide() -> None:
    """Build dedicated 2D/3D WebGL playground + nd overlay and verify all curated ND examples."""
    repo_root = _find_repo_root()
    node_bin, pyodide_dir = _require_node_and_pyodide(repo_root)
    builder = pyodide_dir / "scripts" / "build_demo_html.py"
    subprocess.run(
        ["uv", "run", "python", str(builder), "--profile", "nd"],
        cwd=repo_root,
        check=True,
    )

    nd_html = repo_root / "demo" / "chebfun_nd_playground.html"
    nd_zip = repo_root / "demo" / "chebfun_nd.zip"
    assert nd_html.is_file()
    assert nd_zip.is_file()
    nd_text = nd_html.read_text(encoding="utf-8")
    for placeholder in (
        "__WORKSPACE_ZIP_B64__",
        "__EXAMPLES_JSON__",
        "__FULL1D_ASSET__",
        "__ND_ASSET__",
    ):
        assert placeholder not in nd_text
    assert "plotly.min.js" in nd_text
    assert 'href="chebfun_playground.html"' in nd_text
    assert 'id="versions-table"' in nd_text

    proc = subprocess.run(
        [node_bin, str(pyodide_dir / "run_nd_examples_pyodide.mjs")],
        cwd=pyodide_dir,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, (
        f"Pyodide ND playground verification failed (rc={proc.returncode}):\n"
        f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    )
    assert "ND Pyodide WASM examples PASSED." in proc.stdout
