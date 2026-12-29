# Milestone 10.0 — Per-Component Semantic Versioning, Manifest `extends`, and `chebfun-nd` Scaffolding

**Branch:** `milestone-10/0-semver-and-nd-scaffold`  
**Plan:** [20261229_01_implementation_plan_milestone10.md](20261229_01_implementation_plan_milestone10.md)

---

## Summary of Changes

### 1. Independent Per-Component Semantic Versioning
- Introduced Pyodide-safe `_version.py` (`__version__ = "X.Y.Z"`) constants re-exported from `__init__.py` across every workspace package and synchronized with `pyproject.toml` / `targets/pyodide/package.json`:

| Component | Version | Manifest | Python Constant |
|---|---:|---|---|
| `matlab-antlr` | `1.0.0` | `packages/matlab-antlr/pyproject.toml` | `packages/matlab-antlr/src/matlab_antlr/_version.py` |
| `matlab-ir` | `0.9.0` | `packages/matlab-ir/pyproject.toml` | `packages/matlab-ir/src/matlab_ir/_version.py` |
| `matlab-backends` | `0.10.0` | `packages/matlab-backends/pyproject.toml` | `packages/matlab-backends/src/matlab_backends/_version.py` |
| `matlab-runtime-numpy` | `0.9.0` | `packages/matlab-runtime-numpy/pyproject.toml` | `packages/matlab-runtime-numpy/src/matlab_runtime_numpy/_version.py` |
| `matlab-oracle` | `0.9.0` | `packages/matlab-oracle/pyproject.toml` | `packages/matlab-oracle/src/matlab_oracle/_version.py` |
| `chebfun-dsl` | `0.9.0` | `packages/chebfun-dsl/pyproject.toml` | `packages/chebfun-dsl/src/chebfun_dsl/_version.py` |
| `chebfun-target` | `0.9.0` | `targets/chebfun/pyproject.toml` | `targets/chebfun/src/chebfun_target/_version.py` |
| `chebfun-nd` | `0.1.0` | `targets/chebfun-nd/pyproject.toml` | `targets/chebfun-nd/src/chebfun_nd/_version.py` |
| `chebfun-pyodide-runner` | `0.9.0` | `targets/pyodide/package.json` | `targets/pyodide/src/chebfun_playground_runtime.py` |

- Added [`scripts/check_versions.py`](../../scripts/check_versions.py), [`packages/matlab-backends/tests/test_component_versions.py`](../../packages/matlab-backends/tests/test_component_versions.py), and [`doc/VERSIONING.md`](../VERSIONING.md).

### 2. Cross-Package Manifest `extends` & Version Provenance Stamps
- Extended [`packages/matlab-backends/src/matlab_backends/manifest.py`](../../packages/matlab-backends/src/matlab_backends/manifest.py) with `extends` / `parent_manifests` resolution (including circular-dependency detection) so `chebfun_m10.yaml` can inherit all 1D classes, root functions, and external symbols from `chebfun_m8.yaml` without duplicating any 1D files into `chebfun-nd`.
- Stamped `__manifest_name__`, `__compiler_version__`, and `__runtime_version__` into generated `translated/__init__.py` headers and guarded Phase 4 `chebtech2` compat test emission to manifests that include `tests/chebtech2`.
- Added [`packages/matlab-backends/tests/test_manifest_extends.py`](../../packages/matlab-backends/tests/test_manifest_extends.py).

### 3. `chebfunpref` 2D/3D Defaults & `targets/chebfun-nd` Workspace Package
- Added `cheb2Prefs` (`chebfun2eps`, `maxRank=513`, `sampleTest=1`) and `cheb3Prefs` (`constructor="chebfun3f"`, `chebfun3eps`, `maxRank=128`, `sampleTest=1`) to `chebfunpref._factory_dict()` in [`targets/chebfun/src/chebfun_target/prefs.py`](../../targets/chebfun/src/chebfun_target/prefs.py).
- Scaffolded the optional pure-Python package [`targets/chebfun-nd`](../../targets/chebfun-nd) (`chebfun_nd` `0.1.0`) and wired it into [`pyproject.toml`](../../pyproject.toml) (`uv` workspace, `mypy_path`, `ignore_missing_imports`) and `uv.lock`.

### 4. Playground Runtime Versions & Pure-Python Wheel Checks
- Added `__version__ = "0.9.0"`, `get_component_versions()`, and `get_component_versions_json()` to [`targets/pyodide/src/chebfun_playground_runtime.py`](../../targets/pyodide/src/chebfun_playground_runtime.py).
- Updated [`targets/pyodide/tests/test_pyodide.py`](../../targets/pyodide/tests/test_pyodide.py) to dynamically verify pure-Python wheel builds for `matlab-runtime-numpy`, `chebfun-target`, and `chebfun-nd`.

---

## Verification Results

- **`uv run python scripts/check_versions.py`**: 9/9 components verified with valid SemVer 2.0.0 and exact manifest/code sync.
- **`uv run ruff check packages targets scripts`**: 0 errors.
- **`uv run mypy` (strict, 41 source files incl. `targets/chebfun-nd/src` & `scripts/check_versions.py`)**: 0 errors.
- **Full workspace `pytest` + Pyodide WASM suite**: **99 / 99 passed** (`demo/chebfun_playground.html` = **505 KB < 600 KB**, `demo/chebfun_full1d.zip` = **872 KB**, all 3 pure-Python wheels verified, all 16 curated examples & 14/14 Appendix B WASM checks green).
- **Submodule hygiene**: `vendor/chebfun` untouched.
