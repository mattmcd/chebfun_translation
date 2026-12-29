# Milestone 10.1 — 2D Core (`@separableApprox`, `@chebfun2`, `@chebfun2v`, `@adchebfun2`, `@chebop2`)

**Date:** 2026-12-29  
**Branch:** `milestone-10/1-chebfun2-and-chebop2`  
**Versions bumped:** `matlab-runtime-numpy` `0.9.0` -> `0.10.0`, `chebfun-nd` `0.1.0` -> `0.2.0`

## Summary

Milestone 10.1 translates and verifies Chebfun's complete 2D core into the optional `chebfun-nd` package (`targets/chebfun-nd/src/chebfun_nd/translated/`) with **0 compile errors**, **85.7% non-plotting native test pass rate** (`120 / 140` non-plotting; `120 / 145 = 82.8%` overall; `766 / 771 = 99.4%` subtests), and direct numerical parity against live MATLAB R2026a (`< 1e-11`–`1e-12`).

## Deliverables Implemented

### 1. 2D Runtime Stdlib & Performance Shims (`matlab-runtime-numpy` `0.10.0`)
- **Spectral / Linear Algebra / Matrix Equations (`builtins.py`, `stdlib.py`):**
  - `fft2`, `ifft2`, `qz` (verified against live MATLAB R2026a: default `'complex'`, `Q * A * Z = AA`, `Q * B * Z = BB`), `ordqz` (LAPACK `dtgsen`/`ztgsen`), `ordschur` (LAPACK `dtrsen`/`ztrsen`), `rsf2csf`, `lyap`, `dlyap`.
- **Coordinates, Replication, Interpolation, Optimization, Quadrature, Contouring (`stdlib.py`):**
  - `pol2cart`, `cart2pol`, `repelem` (Pyodide WASM32 `int32`-safe), `interp1` (complex-safe), `interp2`, `optimset`, `fzero`, `fminbnd`, `fminsearch`, `integral`, `integral2`, `spalloc`, and a **100% pure-NumPy Marching Squares `contourc`** (exact edge-key chaining, zero `matplotlib` dependency).
  - OOP dispatch added to `set`, `chol`, `squeeze`, `median`, `cross`, `det`, `trace`, `ode45`, `ode23`, `ode113`, `ode15s`, `integral`, `integral2`.
- **MATLAB OOP & Array Semantics (`array.py`, `context.py`, `builtins.py`):**
  - `ml_setfield` external dot-assignment dispatch to `cls.subsasgn` (enabling `N.bc = ...`, `N.lbc = ...`, `N.rbc = ...` on `chebop2`), guarded by `_caller_inside_class` and `_ACTIVE_PROP_SETTERS`.
  - `_caller_inside_class` filters out `tests` / `test_*` modules so translated test suites are never treated as internal class methods.
  - `ml_set_cow`: refcount-guarded Copy-on-Write (`sys.getrefcount(arr) <= 3` and `arr.base is None`) with O(1) 1D/2D scalar writes and O(1) `ml_get` scalar fast paths, plus numeric fast paths in `ml_add`, `ml_sub`, `ml_times`, `ml_mtimes`, `ml_neg`, `ml_bool` bypassing ABC `scipy.sparse.issparse` overhead in tight loops (`chebfun2/test_poisson` dropped from `>30s` timeout to `18.5s`, 9/9 passing).
  - C99 Annex G / MATLAB complex infinity division fixup in `ml_rdivide` / `ml_ldivide` / `ml_mrdivide` (`inf ./ 1j == 0 - infj`, `1 ./ (0 - infj) == 0 + 0j`, preventing NaN propagation in complex zero `chebfun2` SVD/norm and `chebop2.separableFormat`).
  - N-D single-axis slice deletion (`A(:, :, k) = []`), string character deletion (`s(1:k) = []`), 2D char-array row extraction + `strtrim` unwrapping, `LazySymbol` unwrapping in `isequal`, `nargout_context(1)` isolation in `isempty` / `norm`, and `scipy.sparse` support in `isnumeric`.

### 2. Compiler Fixes & Manifests (`matlab-ir`, `matlab-backends`)
- `packages/matlab-ir/src/matlab_ir/symbol_table.py` & `packages/matlab-backends/src/matlab_backends/numpy_visitor.py`:
  - Registered all new M10.1 builtins; added `"warning"`, `"lastwarn"`, `"odeset"` to `_ZERO_ARG_CALLABLE_BUILTINS`.
  - Fixed `_expr_with_nargout` to wrap bare zero-arg `_ZERO_ARG_CALLABLE_BUILTINS` identifiers (fixing `[msg, id] = lastwarn` in `chebfun2v/roots.m`).
  - Fixed `_format_number` to strip leading zeros on decimal integer literals (`01` -> `1`).
  - Hoisted `mutated_containers` in `_emit_constructor` (preventing per-iteration container reset in `chebfun2v` constructor).
  - Replaced emitted `max(1, ml.ml_int(ml.numel(_cell_idx)))` with `ml.ml_nargout_count(_cell_idx)` to prevent recursive shadowing inside `@chebfun2/max.m`.
  - Emitted `ml.ml_set_cow` for direct target-overwriting indexed assignments.
- `packages/matlab-backends/manifests/chebfun_m8.yaml`: added lazy `chebfun2` external symbol (`chebfun_nd.translated.chebfun2._class`) so 1D `chebfun * chebfun.'` outer products construct `chebfun2` without coupling `chebfun-target` to `chebfun-nd`.
- `packages/matlab-backends/manifests/chebfun_m10.yaml`: Stage 1 manifest extending `chebfun_m8.yaml` with 5 classes (`separableApprox`, `chebfun2`, `chebfun2v`, `adchebfun2`, `chebop2`), 4 root functions (`chebfun2eps`, `chebpts2`, `paduapts`, `randnfun2`), and 3 native test suites (`chebfun2`, `chebfun2v`, `chebop2` — 145 tests, 452 files written, 0 compile errors).

## Parity Scoreboard Results (`doc/llm/parity_scoreboard_m10_1.md`)

| Suite | Passing | Pass Rate | Non-Plotting Pass Rate | Compile Errors |
|---|---:|---:|---:|---:|
| `chebfun2` | 61 / 75 | 81.3% | 61 / 71 (85.9%) | 0 |
| `chebfun2v` | 35 / 40 | 87.5% | 35 / 39 (89.7%) | 0 |
| `chebop2` | 24 / 30 | 80.0% | 24 / 30 (80.0%) | 0 |
| **Total** | **120 / 145** | **82.8%** | **120 / 140 (85.7%)** | **0** |

**Subtests passing across completed files:** **766 / 771 (99.4%)**.

### Remaining Failures Classification
- **Plotting (5 tests — out of scope for headless numeric runtime):** `chebfun2/test_contour`, `test_contour3`, `test_surf`, `test_plotting`, `chebfun2v/test_plotting`.
- **Deferred to M10.3 (`chebfun3`/`chebfun3v`, 3 tests):** `chebfun2/test_subsref`, `chebfun2v/test_compose`, `chebfun2v/test_subsref`.
- **Deferred 1D PDE/legacy helpers (5 tests):** `chebop2/test_advectionDiffusion1`, `test_advectionDiffusion2`, `test_heatequation` (`chebdouble` in 1D `pde15s` reference comparison; `chebop2` solve itself succeeds), `chebfun2/test_eig` (`cheb` gallery), `chebfun2/test_integralEqns` (deprecated `@domain/fred` legacy v4 `< double` subclass).
- **Numerical tolerance edge (1 test — verified against live MATLAB R2026a):** `chebop2/test_squarewaveequation` subtest 1 achieves `4.33e-12` error vs MATLAB R2026a's `3.24e-12` against the `3.33e-12` threshold (12-digit OpenBLAS vs MKL rounding parity; subtests 2 and 3 pass).
- **Per-file 30s timeout under parallel workers (9 heavy stress tests) + 2 minor edge cases:** `test_gradys_function1/2`, `test_guide`, `test_optimization`, `test_roots`, `test_roots_syntax`, `chebfun2v/test_roots_slow`, `chebop2/test_battery`, `chebop2/test_domain`; plus `chebfun2/test_constructor2` (string-formula arithmetic) and `chebfun2v/test_roots_syntax` (marching-squares fallback indexing).

## Verification & Quality Gate

- `uv run python scripts/check_versions.py`: **OK** — all 9 workspace components consistent (`matlab-runtime-numpy == 0.10.0`, `chebfun-nd == 0.2.0`, `chebfun-target == 0.9.0`).
- `uv run ruff check packages targets scripts`: **All checks passed!**
- `uv run mypy ...`: **Success: no issues found in 40 source files.**
- Full workspace `pytest` (including `packages/matlab-runtime-numpy/tests/test_runtime_m10_1_stdlib.py` and `targets/chebfun-nd/tests/test_2d_parity.py` with live MATLAB R2026a oracle parity): **115 passed, 0 failed.**
- `demo/chebfun_playground.html`: **519 KB** (`< 600 KB` budget).
- `vendor/chebfun`: verified completely clean (`git status --short vendor/chebfun`).
