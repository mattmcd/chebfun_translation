# Phase 5 Implementation Summary: External Mathematical DSL & Multi-Target Backends (Pyodide / JAX)

Phase 5 of [IMPLEMENTATION_PLAN.md](../../IMPLEMENTATION_PLAN.md) is complete on branch `phase-5/dsl-pyodide-jax`.

## What Was Implemented

1. **Pyodide WebAssembly Target (`targets/pyodide`)**
   - [package.json](../../targets/pyodide/package.json) & [run_pyodide_tests.mjs](../../targets/pyodide/run_pyodide_tests.mjs): Node.js Pyodide WebAssembly runner loading Pyodide's built-in `numpy`, `scipy`, and `pytest`, mounting `packages/matlab-runtime-numpy/src` and `targets/chebfun`, and executing the Phase 4 vertical-slice test suite inside WebAssembly.
   - [test_pyodide.py](../../targets/pyodide/tests/test_pyodide.py): verifies both `matlab-runtime-numpy` and `chebfun-target` wheels are pure-Python (`py3-none-any`, zero C extensions, dependencies restricted to Pyodide built-ins) and runs the Pyodide runner end-to-end.
   - Updated [conftest.py](../../targets/chebfun/tests/conftest.py) to load `matlab_oracle` only when present so `targets/chebfun/tests` runs cleanly in Pyodide and non-MATLAB environments.

2. **JAX Backend (`packages/matlab-backends`)**
   - [jax_runtime.py](../../packages/matlab-backends/src/matlab_backends/jax_runtime.py): float64-enabled, pure functional JAX MATLAB primitives (immutable `.at[...].set(...)` updates) plus differentiable fixed-degree spectral kernels (`chebpts_jax`, `quadwts_jax`, `vals2coeffs_jax`, `coeffs2vals_jax`, `clenshaw_jax` via `jax.lax.fori_loop`, and `diffmat_jax`).
   - [jax_visitor.py](../../packages/matlab-backends/src/matlab_backends/jax_visitor.py): `JaxBackendVisitor` (`emit_jax_module`, `translate_source_jax`, `translate_file_jax`) lowering `matlab-ir` numerical kernels directly to pure functional JAX.
   - [test_jax_visitor.py](../../packages/matlab-backends/tests/test_jax_visitor.py): translates `vendor/chebfun/@chebtech/clenshaw.m` and `@chebtech2/quadwts.m` via IR -> JAX and verifies NumPy parity + `jax.jit` + `jax.grad`.

3. **External Mathematical DSL (`packages/chebfun-dsl`)**
   - [ast_nodes.py](../../packages/chebfun-dsl/src/chebfun_dsl/ast_nodes.py): declarative DCP/*Exploring ODEs*-inspired primitives (`Domain`, `ChebFun`, `DiffOp`, `D`, `BoundaryCondition`, `ODEProblem`).
   - [yaml_loader.py](../../packages/chebfun-dsl/src/chebfun_dsl/yaml_loader.py): safe AST-evaluated YAML ODE loader supporting parameter overrides (including JAX tracers for `jax.grad`), demonstrated in [advection_diffusion.yaml](../../packages/chebfun-dsl/examples/advection_diffusion.yaml).
   - [solver.py](../../packages/chebfun-dsl/src/chebfun_dsl/solver.py): `SpectralSolve` lifting declarative ODE problems to either adaptive NumPy (backed by translated Chebfun kernels + `standardChop`) or pure-JAX fixed-degree spectral collocation (`SpectralSolution`).
   - [test_exploring_odes.py](../../packages/chebfun-dsl/tests/test_exploring_odes.py): end-to-end *Exploring ODEs* advection-diffusion boundary-layer BVP ($\varepsilon u'' + u' = 1$) in both Python and YAML DSL + harmonic oscillator & Neumann BVPs, verified on NumPy and JAX with exact `jax.grad` sensitivities.

## Verification Results

- `uv run pytest packages/matlab-runtime-numpy packages/matlab-backends packages/chebfun-dsl targets/chebfun/tests/test_translated_pure_python.py targets/pyodide/tests/test_pyodide.py -v` — **19 passed in 7.96s** (including live WebAssembly Pyodide execution of the Phase 4 suite, IR-to-JAX Clenshaw/quadwts tests, and *Exploring ODEs* NumPy + JAX + `jax.grad` sensitivity verification to `< 1e-10`).
- `uv run ruff check packages/ targets/` — all checks passed.
- `uv run mypy` (`--strict`) across all workspace packages and targets — 0 issues.
- `uv build` for `chebfun-dsl` and `matlab-backends` — sdist & wheels built cleanly.
