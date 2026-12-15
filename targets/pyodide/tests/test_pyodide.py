"""Pyodide target verification: pure-Python wheel purity & WebAssembly test execution."""

from __future__ import annotations

import shutil
import subprocess
import zipfile
from pathlib import Path

import pytest

_PYODIDE_ALLOWED_DEPS = {"numpy", "scipy", "matlab-runtime-numpy"}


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
        # No native C extensions (.so, .pyd, .dll, .dylib)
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


def test_runtime_and_chebfun_target_are_pyodide_compatible_pure_python() -> None:
    repo_root = _find_repo_root()
    out_dir = repo_root / "dist"
    subprocess.run(
        ["uv", "build", "--package", "matlab-runtime-numpy", "--wheel", "--out-dir", str(out_dir)],
        cwd=repo_root,
        check=True,
    )
    subprocess.run(
        ["uv", "build", "--package", "chebfun-target", "--wheel", "--out-dir", str(out_dir)],
        cwd=repo_root,
        check=True,
    )
    _assert_pure_python_wheel(out_dir / "matlab_runtime_numpy-0.1.0-py3-none-any.whl")
    _assert_pure_python_wheel(out_dir / "chebfun_target-0.1.0-py3-none-any.whl")


def test_phase4_vertical_slice_executes_in_pyodide() -> None:
    repo_root = _find_repo_root()
    pyodide_dir = repo_root / "targets" / "pyodide"
    node_bin = shutil.which("node")
    if node_bin is None:
        pytest.skip("Node.js not found on PATH; cannot run Pyodide runner.")
    if not (pyodide_dir / "node_modules" / "pyodide").is_dir():
        pytest.skip("Pyodide npm package not installed; run `npm install` in targets/pyodide.")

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


def test_build_and_verify_demo_html_in_pyodide() -> None:
    """Build ``demo/chebfun_playground.html`` and run all 9 MATLAB + 4 YAML examples in Pyodide."""
    repo_root = _find_repo_root()
    pyodide_dir = repo_root / "targets" / "pyodide"
    builder = pyodide_dir / "scripts" / "build_demo_html.py"
    subprocess.run(["uv", "run", "python", str(builder)], cwd=repo_root, check=True)

    html_path = repo_root / "demo" / "chebfun_playground.html"
    assert html_path.is_file()
    html_text = html_path.read_text(encoding="utf-8")
    assert "__WORKSPACE_ZIP_B64__" not in html_text
    assert "__EXAMPLES_JSON__" not in html_text

    node_bin = shutil.which("node")
    if node_bin is None:
        pytest.skip("Node.js not found on PATH; cannot run Pyodide demo runner.")
    if not (pyodide_dir / "node_modules" / "pyodide").is_dir():
        pytest.skip("Pyodide npm package not installed; run `npm install` in targets/pyodide.")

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
    assert "Pyodide playground verification PASSED (9 MATLAB + 4 YAML examples)." in proc.stdout
