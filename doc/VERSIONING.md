# Component Semantic Versioning Policy

This monorepo uses **independent per-component [Semantic Versioning 2.0.0](https://semver.org/)** across its workspace packages, translated targets, and browser playground bundles.

## Current Baseline (Milestone 10.0)

| Component | Version | Role |
|---|---:|---|
| `matlab-antlr` | `1.0.0` | Frozen ANTLR4 MATLAB lexer/parser (100% parse rate across 3,435 Chebfun `.m` files; 0 edits since Day 1). |
| `matlab-ir` | `0.9.0` | Typed IR, directory symbol table, and semantics tagging. |
| `matlab-backends` | `0.10.0` | Manifest-driven NumPy/SciPy & JAX code generators (with cross-package `extends` & provenance stamps). |
| `matlab-runtime-numpy` | `0.9.0` | Pure-Python NumPy/SciPy MATLAB runtime & Array API 2023.12 spectral kernels. |
| `matlab-oracle` | `0.9.0` | Live MATLAB R2026a Engine oracle harness. |
| `chebfun-dsl` | `0.9.0` | Declarative Python/YAML ODE/BVP/Eigenvalue DSL (NumPy & JAX). |
| `chebfun-target` | `0.9.0` | Mechanically translated 1D Chebfun core (35 classes, 83 root functions, 100/100 Appendix B). |
| `chebfun-nd` | `0.1.0` | Optional multidimensional Chebfun package (2D, Sphere/Disk, 3D/Ball, Spin PDEs). |
| `chebfun-pyodide-runner` | `0.9.0` | Modular Pyodide WebAssembly browser playground (`lite` + lazy `full1d` / future `nd` overlays). |

## Source of Truth & Pyodide Portability

Pyodide browser bundles extract source trees directly into `/workspace` without wheel `.dist-info` metadata, so `importlib.metadata.version(...)` is unavailable inside browser zip overlays. To keep versions accessible identically in CPython wheels and Pyodide WASM:

1. Every Python package stores its version string in `<pkg>/_version.py` (`__version__ = "X.Y.Z"`) and re-exports `__version__` from `<pkg>/__init__.py`.
2. `targets/pyodide/src/chebfun_playground_runtime.py` defines `__version__ = "X.Y.Z"` matching `targets/pyodide/package.json` and exposes `get_component_versions()`.
3. Generated `translated/__init__.py` modules stamp `__manifest_name__`, `__compiler_version__`, and `__runtime_version__` so translated outputs record the exact compiler/runtime build that generated them.
4. `uv run python scripts/check_versions.py` (and `packages/matlab-backends/tests/test_component_versions.py`) enforces strict SemVer 2.0.0 validity and exact parity between every `pyproject.toml` / `package.json` and its Python `__version__` constant.

## Version Bump Guidelines

- **Pre-`1.0.0` (`0.MINOR.PATCH`):**
  - Bump `MINOR` (`0.Y.0`) when adding a new subsystem, manifest capability, stdlib group, or playground profile (e.g., `chebfun-nd` `0.1.0` scaffold → `0.2.0` 2D → `0.3.0` Sphere/Disk → `0.4.0` 3D/Ball → `0.5.0` Spin).
  - Bump `PATCH` (`0.Y.Z`) for bug fixes, numerical edge-case hardening, or non-breaking performance improvements.
- **Post-`1.0.0` (`MAJOR.MINOR.PATCH`):**
  - Bump `MAJOR` on breaking grammar, IR schema, or public Python API changes.
  - Bump `MINOR` on backwards-compatible features/additions.
  - Bump `PATCH` on backwards-compatible bug fixes.

## Git Tagging Convention

- Component-specific release tags: `<component>/vX.Y.Z` (for example, `matlab-antlr/v1.0.0`, `chebfun-target/v0.9.0`, `chebfun-nd/v0.2.0`).
- Coordinated repository milestone tags (optional): `v0.9.0`, `v0.10.0`, etc.
