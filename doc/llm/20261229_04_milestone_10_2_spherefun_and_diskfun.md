# Milestone 10.2 — Spherical & Disk Geometry (`spherefun`, `spherefunv`, `diskfun`, `diskfunv`)

**Date:** 2026-12-29  
**Branch:** `milestone-10/2-spherefun-and-diskfun`  
**Component Versions:**
- `matlab-runtime-numpy`: `0.10.0 → 0.11.0`
- `chebfun-nd`: `0.2.0 → 0.3.0`

---

## Summary

Milestone 10.2 translates Chebfun's spherical and disk geometry subsystems (`@spherefun`, `@spherefunv`, `@diskfun`, `@diskfunv`) plus standalone random geometry constructors (`randnfunsphere.m`, `randnfundisk.m`) into the optional pure-Python `targets/chebfun-nd` package (`chebfun_nd`), adding spherical/polar coordinate transforms, vectorized associated Legendre polynomials, and several general MATLAB OOP/runtime improvements discovered during triage.

### Native Geometry Parity Scoreboard (`chebfun_m10.yaml`, 4 geometry suites)

| Suite | Passing | Pass Rate | Non-Plotting Pass Rate | Compile Errors | Runtime Errors |
|---|---:|---:|---:|---:|---:|
| `diskfun` | 44 / 47 | 93.6% | 44 / 45 (97.8%) | 0 | 0 |
| `diskfunv` | 22 / 24 | 91.7% | 22 / 23 (95.7%) | 0 | 0 |
| `spherefun` | 38 / 41 | 92.7% | 38 / 39 (97.4%) | 0 | 1 (60s timeout in `test_rotate`) |
| `spherefunv` | 19 / 23 | 82.6% | 19 / 22 (86.4%; 2 awaiting M10.3 `chebfun3`) | 0 | 1 (60s timeout in `test_helmholtzdecomp`) |
| **Total** | **123 / 135** | **91.1%** | **123 / 129 (95.3%)** | **0** | **2 (timeouts only)** |

- **Subtests passing (across completed files):** **952 / 958 (99.4%)**
- **Target:** `>= 85%` non-plotting pass rate, 0 compile errors — **exceeded at 95.3% non-plotting (91.1% overall)**.

---

## Key Runtime & Compiler Changes

1. **Spherical/Polar & Associated Legendre Stdlib (`matlab-runtime-numpy 0.11.0`):**
   - Added `sph2cart(azimuth, elevation, r)` and `cart2sph(x, y, z)` with MATLAB `(az, elev, r)` conventions and OOP dispatch; relaxed trailing arguments on `pol2cart`, `cart2pol`, `sph2cart`, and `cart2sph` so 1-argument OOP methods (such as `@diskfun/cart2pol`) dispatch cleanly.
   - Added `legendre(n, X, normalize)` supporting `'unnorm'`, `'sch'`, and `'norm'` with MATLAB output-shape rules (vector/scalar `(n+1, numel(X))`, 2D/ND `(n+1, *X.shape)`), using an $O(n)$-step vectorized normalized recurrence to avoid factorial overflow at high degree (`n >= 100`) and keep `randnfunsphere` fast in pure NumPy.
   - Added `builtin(func_name, *args)` in `context.py` (fixing `builtin('subsasgn', ...)` in `@chebfun/subsasgn`, which unblocked 129 geometry tests in a single change).
   - Added `ver([toolbox])` stub in `stdlib.py` (unblocking `spherefun/test_optimization`).
   - Added recursive `MatlabObject` field comparison in `isequal` (placed before the `callable` branch since `MatlabObject` subclasses implement `__call__`).
   - Added MATLAB trailing-unused-argument padding in `feval` and callable `ml_get` (`_call_with_matlab_arity`), matching MATLAB's behavior for `@(x, y, z) expr_without_z` called with 2 arguments.
   - Fast-pathed `bsxfun` for matrix-operator handles (`ml_mtimes`, `ml_mrdivide`, `ml_mldivide`, `ml_mpower`) to broadcast element-wise instead of falling back to Python `np.nditer`, giving >1000x speedup in `randnfunsphere`.

2. **Compiler (`matlab-backends`):**
   - Registered `builtin`, `cart2sph`, `legendre`, `sph2cart`, and `ver` in `_RUNTIME_BUILTINS`.
   - Generalized `_format_call_args` in `numpy_visitor.py` to unpack any cell-slice `ColonExpr` (`varargin{2:end}`, not only `varargin{:}`) via `*ml.ml_as_csl(...)`, fixing `@diskfun/median` and `@diskfun/roots`.

3. **Manifest & Verification (`chebfun-nd 0.3.0`):**
   - Updated `packages/matlab-backends/manifests/chebfun_m10.yaml` with `spherefun`, `spherefunv`, `diskfun`, `diskfunv`, `randnfunsphere.m`, `randnfundisk.m`, and the 4 native test suites.
   - Added `targets/chebfun-nd/tests/test_geometry_parity.py` covering pure-Python spherical harmonics, Poisson/Helmholtz PDEs on the sphere and unit disk, vector calculus identities, pole/center/out-of-disk adversarial tests, high-degree `legendre` stability, and live MATLAB R2026a parity checks.
