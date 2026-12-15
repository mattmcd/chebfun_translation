# Phase 4 Implementation Summary: NumPy Runtime & First Vertical Slice

Phase 4 of [IMPLEMENTATION_PLAN.md](../../IMPLEMENTATION_PLAN.md) is complete on branch `phase-4/numpy-vertical-slice`.

## What Was Implemented

1. **NumPy/SciPy Runtime (`packages/matlab-runtime-numpy`)**
   - [pyproject.toml](../../packages/matlab-runtime-numpy/pyproject.toml): pure Python + NumPy/SciPy only (Pyodide-compatible for Phase 5).
   - [array.py](../../packages/matlab-runtime-numpy/src/matlab_runtime_numpy/array.py): 2D-minimum `ml_array`, `ml_empty`, `ml_colon`, `ml_horzcat`/`ml_vertcat`, `ml_end`, 1-based column-major `ml_get` / auto-growing `ml_set`, Copy-on-Write `ml_copy`, cell helpers, and MATLAB matrix/elementwise operators.
   - [context.py](../../packages/matlab-runtime-numpy/src/matlab_runtime_numpy/context.py): `ContextVar`-backed `nargout` / `nargout_context` / `ml_call_nargout` / `ml_return`, `MatlabStruct`, and `MatlabObject`.
   - [builtins.py](../../packages/matlab-runtime-numpy/src/matlab_runtime_numpy/builtins.py): NumPy/SciPy shims with MATLAB first-non-singleton-axis semantics (`fft`, `ifft`, `linsolve`, `qr`, `svd`, `eps`, `norm`, `cumsum`, `diff`, `sum`, `find`, `sort`, `kron`, `bsxfun`, etc.).

2. **NumPy Codegen Backend (`packages/matlab-backends`)**
   - [numpy_visitor.py](../../packages/matlab-backends/src/matlab_backends/numpy_visitor.py): `NumpyBackendVisitor` (`emit_module`, `translate_source`, `translate_file`) lowering `matlab-ir` to readable Python using `matlab-runtime-numpy` — including CoW guards from `mutated_params`, `nargout`-aware calls/returns, dimension-aware `ml_end`, `_nargin` calculation, and Python keyword escaping (e.g., `pass` -> `pass_`).
   - Fixed ternary colon (`start:step:stop`) normalization in [lowering.py](../../packages/matlab-ir/src/matlab_ir/lowering.py) discovered during execution testing.
   - [translate_chebfun_slice.py](../../packages/matlab-backends/scripts/translate_chebfun_slice.py): reproducible script translating 17 Chebfun vertical-slice `.m` source files and 3 Chebfun `.m` test files from `vendor/chebfun` into `targets/chebfun/`.

3. **Translated 1D Chebyshev Vertical Slice (`targets/chebfun`)**
   - Machine-translated kernels under `targets/chebfun/src/chebfun_target/translated/`: `@chebtech2/{chebpts,quadwts,barywts,angles,vals2coeffs,coeffs2vals,alias,bary}`, `@chebtech/{clenshaw,prolong,diff,sum,plus,minus,times}`, `bary`, and `standardChop`.
   - [chebtech2.py](../../targets/chebfun/src/chebfun_target/chebtech2.py) & [chebfun.py](../../targets/chebfun/src/chebfun_target/chebfun.py): 1D adaptive Chebyshev construction on `[a, b]` with `+`, `-`, `*`, `diff`, `sum`, and `feval`.
   - Machine-translated Chebfun tests under `targets/chebfun/tests/translated/` (`test_chebpts.py`, `test_vals2coeffs.py`, `test_alias.py`) verified by [test_translated_pure_python.py](../../targets/chebfun/tests/test_translated_pure_python.py) (zero MATLAB) and [test_matlab_parity.py](../../targets/chebfun/tests/test_matlab_parity.py) (live MATLAB R2026a numerical parity at `rtol=1e-12, atol=1e-12`).

## Verification Results

- `uv run pytest packages/matlab-runtime-numpy packages/matlab-backends packages/matlab-ir targets/chebfun -v` — **27 passed, 0 warnings in 21.13s** (all 30 translated Chebfun test subtests + 1D `Chebfun` calculus pass in pure Python, and all kernels + 1D `Chebfun` operations match MATLAB R2026a within `rtol=1e-12, atol=1e-12`).
- `uv run ruff check packages/ targets/` — all checks passed.
- `uv run mypy` (`--strict`) across all 6 workspace packages — 0 issues.
- `uv build` for `matlab-runtime-numpy`, `matlab-backends`, and `chebfun-target` — all sdist & wheel builds succeeded cleanly.
