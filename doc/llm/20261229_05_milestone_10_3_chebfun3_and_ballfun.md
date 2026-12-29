# Milestone 10.3 — 3D Cuboids & Unit Ball (`chebfun3`, `chebfun3t`, `chebfun3v`, `ballfun`, `ballfunv`)

**Date:** 2026-12-29  
**Branch:** `milestone-10/3-chebfun3-and-ballfun`  
**Component Versions:**
- `matlab-runtime-numpy`: `0.11.0 → 0.12.0`
- `chebfun-nd`: `0.3.0 → 0.4.0`

---

## Summary

Milestone 10.3 translates Chebfun's 3D cuboid and unit-ball subsystems (`@chebfun3`, `@chebfun3t`, `@chebfun3v`, `@ballfun`, `@ballfunv`), root helpers (`chebfun3eps.m`, `chebpts3.m`, `outerProd.m`), and the `+cheb` namespace shim (`cheb.xyz`, `cheb.gallery3`, etc.) into the optional pure-Python `targets/chebfun-nd` package (`chebfun_nd`). All 14 N-D classes, 9 root functions, and 472 native N-D test files compile with 0 errors (`files_written=1390`).

### Native 3D & Ballfun Parity Scoreboard (`doc/llm/parity_scoreboard_m10_3.{md,json}`, 5 suites)

| Suite | Passing | Pass Rate | Non-Plotting Pass Rate | Compile Errors | Runtime Errors |
|---|---:|---:|---:|---:|---:|
| `ballfun` | 48 / 49 | 98.0% | 48 / 49 (98.0%) | 0 | 1 (60s timeout in `test_diskfun`) |
| `ballfunv` | 25 / 25 | 100.0% | 25 / 25 (100.0%) | 0 | 0 |
| `chebfun3` | 77 / 82 | 93.9% | 77 / 81 (95.1%) | 0 | 4 (60s timeouts in `test_battery`, `test_compose`, `test_repeatedArithmetic`, `test_techs`) |
| `chebfun3t` | 6 / 7 | 85.7% | 6 / 7 (85.7%) | 0 | 1 (60s timeout in `test_constructor`) |
| `chebfun3v` | 28 / 29 | 96.6% | 28 / 28 (100.0%) | 0 | 0 |
| **Total** | **184 / 192** | **95.8%** | **184 / 190 (96.8%)** | **0** | **6 (timeouts only)** |

- **Subtests passing (across completed files):** **892 / 893 (99.9%)**
- **Non-plotting failures:** 0 compile errors, 0 numerical mismatches, 0 missing builtins, 0 non-timeout runtime errors. (The 2 excluded/plotting tests are `chebfun3/test_plotting` and `chebfun3v/test_quiver3`.)
- **Target:** `>= 80%` pass rate, 0 compile errors — **exceeded at 95.8% overall (96.8% non-plotting)**.

---

## Key Runtime, Compiler & Manifest Changes

1. **N-D Array Semantics & 3D Stdlib (`matlab-runtime-numpy 0.12.0`):**
   - **MATLAB left-aligned N-D implicit expansion & tiling:** Added `_align_nd(a, b)` in `array.py` across element-wise binary ops and `bsxfun`, and updated `repmat` in `builtins.py` to left-align tiling shapes before padding (fixing right-aligned NumPy `np.tile` broadcasting mismatches across >140 3D tests).
   - **N-D indexing, slicing & auto-growth:** Added O(1) 3D scalar fast paths in `ml_get`/`ml_set_cow` and hardened N-D (`>= 3`) slice assignment, deletion, and auto-growth in `_ml_set_impl` with trailing-singleton stripping.
   - **Vector-dimension & `'all'` reductions:** Added `_reduce_axes` supporting scalar `dim`, vector `vecdim` (e.g. `max(A, [], [2, 3])`), `'all'`, and out-of-range `dim` guards across `sum`, `prod`, `max`, `min`, `any`, `all`, and `mean`.
   - **3D spectral, batched tensor & interpolation builtins:** Added `fftn`, `ifftn`, `pagemtimes`, `pagetranspose`, `pagectranspose` (`builtins.py`) and `interp3` (`stdlib.py`, `scipy.interpolate.RegularGridInterpolator` with MATLAB meshgrid `(Y, X, Z)` ordering and complex support).
   - **N-D shape & OOP fixes:** Fixed `squeeze((1, 1, N)) -> (N, 1)`, `shiftdim` edge cases, multi-output `size` trailing-dimension folding & vector `dim`, `length` OOP multi-output return (fixing `[m, n, p] = length(f)`), `permute`/`ipermute`/`cat` OOP dispatch, 1-input 3-output `ndgrid`/`meshgrid`, WASM32-safe `sub2ind`/`ind2sub`, out-of-range axis guards in `fft`/`ifft`/`flip`/`fftshift`/`ifftshift`/`circshift`, and MATLAB-compatible singular-matrix warning + NaN fallback in `ml_mldivide` (required by `@chebfun3/minandmax3.m`).

2. **Compiler (`matlab-backends`):**
   - Registered `fftn`, `ifftn`, `interp3`, `pagectranspose`, `pagemtimes`, and `pagetranspose` in `_RUNTIME_BUILTINS`.
   - Fixed `_emit_call_expr` and `_resolve_callee` in `numpy_visitor.py` to recognize `_class_aliases` before self-dispatch, resolving cross-class conversion methods such as `@ballfun/diskfun.m` calling `_cls_diskfun(...)`.

3. **Manifest, `+cheb` Shim & Verification (`chebfun-nd 0.4.0`):**
   - Updated `packages/matlab-backends/manifests/chebfun_m10.yaml` with `chebfun3`, `chebfun3t`, `chebfun3v`, `ballfun`, `ballfunv`, root functions `chebfun3eps.m`, `chebpts3.m`, `outerProd.m`, plotting exclusions (`slice*`, `isosurface*`, `scan*`, `coreplot*`), `external_symbols.cheb`, and the 5 native test suites.
   - Added pure-Python `+cheb` shim `targets/chebfun-nd/src/chebfun_nd/cheb.py` (`cheb.x`, `cheb.xy`, `cheb.xyz`, `cheb.xydisk`, `cheb.xyzsphere`, `cheb.gallery3`).
   - Added `targets/chebfun-nd/tests/test_3d_parity.py` covering N-D runtime semantics, `chebfun3` (`chebfun3f` vs `classic`), `chebfun3t`, `chebfun3v` vector calculus identities, `ballfun` solid harmonics (`solharm`), exact unit-ball Poisson/Helmholtz PDE solves, `ballfunv` vector calculus & cross-class `diskfun`/`spherefun` slicing, adversarial empty/zero/singular-Hessian/out-of-ball checks, and live MATLAB R2026a numerical parity.
   - Updated `targets/chebfun-nd/tests/test_nd_scaffold.py` for `0.4.0` and Stage 3 exports.

---

## Verification

- `uv run python scripts/check_versions.py` — **PASSED** (`OK: 9 components verified with consistent SemVer 2.0.0 metadata.`)
- `uv run ruff check packages targets scripts` — **PASSED** (`All checks passed!`)
- `uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src packages/matlab-backends/src packages/chebfun-dsl/src targets/chebfun/src targets/chebfun-nd/src targets/pyodide/src targets/pyodide/scripts/build_demo_html.py` — **PASSED** (`Success: no issues found in 41 source files`)
- Full workspace `pytest` (including `packages/matlab-ir`, `packages/matlab-backends`, `packages/matlab-runtime-numpy`, `packages/chebfun-dsl`, `targets/chebfun`, `targets/chebfun-nd` with live MATLAB R2026a 2D/geometry/3D parity tests, and `targets/pyodide`) — **127 passed** (`0 failed`).
- `doc/llm/parity_scoreboard.{md,json}` left untouched; M10.3 scoreboard saved exclusively to `doc/llm/parity_scoreboard_m10_3.{md,json}`.
