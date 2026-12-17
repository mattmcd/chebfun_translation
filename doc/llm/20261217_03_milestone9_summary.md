# Milestone 9 Summary — Modular Pyodide Bundles & Array-API / JAX Portability

**Date:** 2026-12-17  
**Branch:** `milestone-9/modular-pyodide-and-array-api`  
**Status:** Complete (all verification checks passing; `vendor/chebfun` untouched)

---

## 1. Objectives Completed

Per [IMPLEMENTATION_PLAN_DAY_02.md](../../IMPLEMENTATION_PLAN_DAY_02.md), Milestone 9 delivered both modular browser packaging and Array-API / JAX framework portability:

1. **Modular Pyodide Packaging (`lite` < 600 KB + lazy `full1d` overlay):**
   - Split [`targets/pyodide/scripts/build_demo_html.py`](../../targets/pyodide/scripts/build_demo_html.py) into profile-based builds (`--profile lite|full1d|all`) with an enforced `--max-lite-kb 600` size gate.
   - Reduced single-file [`demo/chebfun_playground.html`](../../demo/chebfun_playground.html) from **1,762 KB -> 583.8 KB** (**3.02x smaller**, strictly under the 600 KB budget) by embedding the MATLAB compiler + `core1d` (`onefun`, `smoothfun`, `chebtech`, `chebtech2`) + `aaa`/`bary`/`diffmat` + compact linear/nonlinear/`eigs` `chebop` fallback.
   - Emitted [`demo/chebfun_full1d.zip`](../../demo/chebfun_full1d.zip) (**876.6 KB**, 983 `.py` files) as a zero-duplication delta overlay that [`targets/pyodide/demo/template.html`](../../targets/pyodide/demo/template.html) lazy-loads over HTTP on demand when a `full1d` example is selected, hot-upgrading `Chebop` and `chebfun_target.translated` seamlessly in place.
   - Expanded [`targets/pyodide/demo/examples.json`](../../targets/pyodide/demo/examples.json) from 9 -> **16 curated examples** (12 `lite` + 4 `full1d`, plus 6 YAML DSL specs covering linear BVPs, nonlinear Bratu BVP, and Quantum Harmonic Oscillator `eigs`) spanning *Chebfun Guide* Ch. 1–11 (including `aaa`, piecewise `'splitting'`, and periodic `'trig'`) and *Exploring ODEs* Appendix B highlights (`@ultraS`, nonlinear BVPs, `eigs`, periodic BVPs).

2. **Python Array API Portability Audit & Shared Spectral Kernels:**
   - Implemented pure-functional, SciPy-free, Python Array API 2023.12-compliant hot-path kernels in [`packages/matlab-runtime-numpy/src/matlab_runtime_numpy/array_api_compat.py`](../../packages/matlab-runtime-numpy/src/matlab_runtime_numpy/array_api_compat.py):
     - `chebpts_xp`, `quadwts_xp`, `vals2coeffs_xp`, `coeffs2vals_xp`, `clenshaw_xp`, `diffmat_xp`
     - Olver & Townsend ultraspherical (`ultraS`) spectral operators and BVP solver: `ultraspherical_diff_xp`, `ultraspherical_convert_xp`, `ultraspherical_mult_xp`, `ultraspherical_bvp_solve_xp`
   - Delegated [`packages/matlab-backends/src/matlab_backends/jax_runtime.py`](../../packages/matlab-backends/src/matlab_backends/jax_runtime.py) directly onto these shared kernels (removing duplicated NumPy/JAX kernel definitions) and used `int32` index arrays for 32-bit WebAssembly (Pyodide) + 64-bit CPython/JAX/MLX compatibility.
   - Verified numerical identity across **NumPy**, **JAX (`jax.jit` + `jax.grad`)**, and a strict minimal Python Array API namespace (`_make_strict_array_api_ns()`, verifying zero NumPy-only or SciPy-only escapes for future MLX readiness) in [`packages/matlab-runtime-numpy/tests/test_array_api_kernels.py`](../../packages/matlab-runtime-numpy/tests/test_array_api_kernels.py).

3. **Nonlinear BVP & Differential Eigenvalue Lifting in `chebfun-dsl` (NumPy + JAX `jax.grad`):**
   - Added `NonlinearODEProblem` and `EigenvalueProblem` AST nodes in [`packages/chebfun-dsl/src/chebfun_dsl/ast_nodes.py`](../../packages/chebfun-dsl/src/chebfun_dsl/ast_nodes.py) and extended [`packages/chebfun-dsl/src/chebfun_dsl/yaml_loader.py`](../../packages/chebfun-dsl/src/chebfun_dsl/yaml_loader.py) with `kind: nonlinear_bvp` and `kind: eigenvalue`.
   - Extended [`packages/chebfun-dsl/src/chebfun_dsl/solver.py`](../../packages/chebfun-dsl/src/chebfun_dsl/solver.py) (`SpectralSolve`) with:
     - **Nonlinear BVPs:** adaptive damped Newton on NumPy (`standardChop`), and pure-JAX `jax.jacfwd` + `jax.lax.scan` Newton supporting end-to-end `jax.jit` + `jax.grad` sensitivity w.r.t. ODE parameters (Bratu equation verified against translated `@chebop` and central finite differences).
     - **Differential Eigenvalues:** boundary-eliminated spectral eigenproblem on NumPy & JAX, with an exact **biorthogonal Hellmann-Feynman `@jax.custom_vjp`** for non-symmetric Chebyshev differentiation matrices (Quantum Harmonic Oscillator eigenvalues and $\partial \lambda_k / \partial \alpha$ verified analytically to $10^{-8}+$).
     - **Ultraspherical linear solver option:** `SpectralSolve(..., method="ultraspherical")` on both NumPy and JAX (`jax.grad` verified to $10^{-10}$).

4. **Pyodide WebAssembly Verification Suite (`lite`, `full1d`, and Appendix B):**
   - Updated [`targets/pyodide/run_demo_examples_pyodide.mjs`](../../targets/pyodide/run_demo_examples_pyodide.mjs) to enforce `< 600 KB`, verify all 12 `lite` MATLAB + 6 YAML examples on the embedded `lite` zip alone, lazy-load `demo/chebfun_full1d.zip`, and verify all 4 `full1d` examples plus hot-upgraded v5 nonlinear/`eigs` examples.
   - Added [`targets/pyodide/run_appendix_b_pyodide.mjs`](../../targets/pyodide/run_appendix_b_pyodide.mjs) executing 14 representative *Exploring ODEs* Appendix B MATLAB snippets across all 7 categories inside Pyodide WASM (with zero access to `vendor/chebfun`), verified directly against the live MATLAB R2026a reference values in [`doc/llm/appendix_b_scoreboard.json`](./appendix_b_scoreboard.json).

---

## 2. Pyodide WASM Appendix B Benchmark Subset (14 / 14 Passing)

| ID | Category | Example | Max Err vs MATLAB R2026a | Pyodide Time |
|---|---|---|---|---|
| `ex001` | 1. Linear BVPs & Boundary Layers | Constant-coeff Helmholtz BVP: `u'' - u = 0` | `3.89e-15` | `0.24s` |
| `ex003` | 1. Linear BVPs & Boundary Layers | Steep boundary layer via `@ultraS` (`eps=0.002`) | `4.44e-16` | `0.39s` |
| `ex020` | 2. Piecewise, Jumps & Impulses | Discontinuous reaction coefficient on `[-1, 0, 1]` | `2.63e-14` | `0.24s` |
| `ex021` | 2. Piecewise, Jumps & Impulses | Absolute-value forcing via `'splitting', 'on'` | `1.06e-14` | `0.27s` |
| `ex031` | 3. Periodic BVPs & Mathieu | Periodic Helmholtz BVP: `u'' - u = cos(3x)` | `1.11e-16` | `0.38s` |
| `ex034` | 3. Periodic BVPs & Mathieu | Periodic BVP via `@trigspec` Fourier spectral method | `4.44e-16` | `0.46s` |
| `ex041` | 4. Nonlinear BVPs | Bratu / Frank-Kamenetskii BVP (`lambda=1`) | `2.08e-16` | `0.46s` |
| `ex043` | 4. Nonlinear BVPs | Bratu upper branch via non-zero initial guess | `8.88e-16` | `0.82s` |
| `ex062` | 5. IVPs & FVPs (`@treeVar`) | Harmonic oscillator 2nd-order IVP: `u'' + 4u = 0` | `3.08e-11` | `0.11s` |
| `ex064` | 5. IVPs & FVPs (`@treeVar`) | Nonlinear logistic growth IVP: `u' - u*(1-u) = 0` | `3.21e-11` | `0.09s` |
| `ex077` | 6. Eigenvalues & ODE Systems | Sturm-Liouville eigenvalues: `-u'' = lam*u` on `[0, pi]` | `1.60e-11` | `0.59s` |
| `ex078` | 6. Eigenvalues & ODE Systems | Quantum harmonic oscillator eigenvalues on `[-5, 5]` | `2.77e-13` | `0.82s` |
| `ex091` | 7. Singularities, Constraints & Unbounded | Integral constraint BVP: `u'' - u = 0, u(0)=1, sum(u)=2` | `2.84e-14` | `0.12s` |
| `ex094` | 7. Singularities, Constraints & Unbounded | Volterra integro-differential equation: `u' + cumsum(u) = 1` | `1.22e-15` | `0.12s` |

---

## 3. Array-API Kernel Portability Audit

| Kernel | Array-API Ops Used | SciPy-Free | `jax.jit` + `jax.grad` | Strict Array API / MLX Ready |
|---|---|---|---|---|
| `chebpts_xp` | `arange`, `sin`, `reshape`, `asarray` | Yes | Yes | Yes |
| `quadwts_xp` | `arange`, `concat`, `take`, `fft.ifft`, `real`, `reshape` | Yes | Yes | Yes |
| `vals2coeffs_xp` | `arange`, `take`, `concat`, `fft.ifft`, `real`, `where`, `reshape` | Yes | Yes | Yes |
| `coeffs2vals_xp` | `arange`, `take`, `concat`, `fft.fft`, `real`, `where`, `reshape` | Yes | Yes | Yes |
| `clenshaw_xp` | `zeros`, `broadcast_to`, `result_type`, `reshape` (`jax.lax.fori_loop` on JAX) | Yes | Yes | Yes |
| `diffmat_xp` | `eye`, `arange`, `where`, `reshape`, `sum`, `matmul` | Yes | Yes | Yes |
| `ultraspherical_bvp_solve_xp` | `eye`, `zeros`, `ones`, `full`, `arange`, `where`, `concat`, `matmul`, `linalg.solve` | Yes | Yes | Yes |

---

## 4. Verification Summary

- `uv run ruff check packages targets scripts` -> **0 issues** (`All checks passed!`)
- `uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src packages/matlab-backends/src packages/chebfun-dsl/src targets/chebfun/src targets/pyodide/src targets/pyodide/scripts/build_demo_html.py` -> **0 issues** (32 files checked, strict mode)
- `uv run pytest packages/matlab-ir packages/matlab-backends packages/matlab-runtime-numpy packages/chebfun-dsl targets/chebfun/tests/test_translated_pure_python.py targets/chebfun/tests/test_oop_and_adversarial.py targets/chebfun/tests/exploring_odes/test_appendix_b.py targets/pyodide/tests -q` -> **82 passed, 0 failed** (including Pyodide WASM `lite`, lazy `full1d`, and 14/14 Appendix B WASM)
- `uv run pytest targets/chebfun/tests/test_matlab_parity.py -v` (live MATLAB R2026a) -> **3 passed, 0 failed**
- Bundle sizes: `demo/chebfun_playground.html` = **583.8 KB** (< 600 KB), `demo/chebfun_full1d.zip` = **876.6 KB**
