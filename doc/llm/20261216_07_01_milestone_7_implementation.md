# Milestone 7 Implementation Summary (2026-12-16)

Branch: `milestone-7/chebfun-1d-core`  
Plan: `IMPLEMENTATION_PLAN_DAY_02.md` (Milestone 7)  
Scoreboard: `doc/llm/parity_scoreboard.md` (`doc/llm/parity_scoreboard.json`)

## Key Deliverables

1. **Resolved All 5 Milestone 6 `tests/chebtech` `runtime_error`s (0 Runtime Errors Remaining):**
   - `test_cell2mat`: dispatched `ml.cell2mat` to `MatlabObject.cell2mat`.
   - `test_compose`: added `ml.ml_getfield` so MATLAB 0-arg method access without parentheses (e.g., `g.points`) invokes the method cleanly while respecting properties and class-valued fields.
   - `test_happinessCheck`: aligned `ml.min`/`ml.max` with MATLAB `'omitnan'` default and complex magnitude ordering, and enforced copy-on-write for `MatlabStruct` / `chebpref` in `ml_setfield`.
   - `test_scaleInvariance`: fixed `ml.ifft` (`'symmetric'`/`'nonsymmetric'`) so genuine small imaginary components (`|x| < 1e-15`) are no longer stripped.
   - `test_qr`: translated full `@chebfun` and fixed `ml.svd(A, 0)` economy rule (`m > n`), bringing `chebtech` to **52 / 55 (94.5%)** with **0 runtime errors**, **0 missing builtins**, and **0 compile errors** (`chebtech1`: 6/6, `chebtech2`: 6/6).

2. **Compiler & Runtime Semantic Upgrades (`matlab-ir`, `matlab-runtime-numpy`, `matlab-backends`):**
   - Lowered RHS/index `[..., ~expr, ...]` cleanly as `UnaryOp("~", expr)` while preserving top-level `[~, x] = ...` ignored outputs.
   - Added MATLAB by-value closure capture for anonymous functions, nested-function `nonlocal` workspace sharing, branch-scoped local variable tracking, recursive nested LHS container assignment (`doms{k}(idx) = []`, `out{k}{j} = val`), `classdef < double` numeric superclass handling, comma-separated list expansion (`c{:}`), general N-D indexing/concatenation, intra-class built-in indexing (`_caller_inside_class`), MATLAB superior-class dispatch precedence (`_SUPERIOR_PRECEDENCE`), and MATLAB object-array / quasimatrix class dispatch (`ml_object_class`).
   - Added frame-based `exist(name, 'var')`, `lastwarn`, `str2func` resolution for translated classes/methods, `eval('@func')` handle support, negative-base complex fractional `ml_power`, and negative-dimension clamping to `0`.

3. **Mechanically Translated 1D Chebfun Core & Standalone Approximation Algorithms (`manifests/chebfun_m7.yaml`):**
   - **20 translated classes:** `domain`, `mapping`, `onefun`, `smoothfun`, `chebtech`, `chebtech1`, `chebtech2`, `trigtech`, `singfun`, `fun`, `classicfun`, `bndfun`, `unbndfun`, `chebfun`, plus collocation helpers `opDiscretization`, `valsDiscretization`, `chebcolloc`, `chebcolloc1`, `chebcolloc2`, `trigcolloc`.
   - **78 translated root functions:** including `aaa`, `aaatrig`, `bary`, `baryWeights`, `barymat`, `diffmat`, `cumsummat`, `intmat`, `legpts`, `jacpts`, `hermpts`, `lagpts`, `lobpts`, `radaupts`, `ultrapts`, `padeapprox`, `minimax`, `lebesgue`, `trigpts`, `trigBary`, `cheb2leg`, `leg2cheb`, `jac2cheb`, `cheb2jac`, `quasimatrix`, `randnfun`, and helpers.
   - **Thin Pythonic Facade (`targets/chebfun/src/chebfun_target/api.py` & `__init__.py`):** wired splitting (`cb.chebfun(..., splitting=True)`), periodic Fourier (`trig=True`), quasimatrix `qr`/`svd`/`conv`, `sign`, and all Milestone 7 standalone `approx` functions with 100% backwards compatibility.

4. **Expanded 9-Suite Parity Scoreboard (375 Translated Chebfun Tests, 0 Compile Errors):**
   - Overall pure-Python: **212 / 375 (56.5%)** test files passing (**2,747 / 2,797** subtests across completed files), **0 compile errors**.
   - Per-suite pass rates: `chebtech1` **6/6 (100.0%)**, `chebtech2` **6/6 (100.0%)**, `chebtech` **52/55 (94.5%)**, `classicfun` **11/12 (91.7%)**, `trigtech` **48/53 (90.6%)**, `bndfun` **12/14 (85.7%)**, `unbndfun` **8/11 (72.7%)**, `chebfun` **53/166 (31.9%)**, `misc` **16/52 (30.8%)**.
   - Remaining failures in `chebfun`/`misc` are primarily out-of-scope plotting tests (`figure`/`plot*`/`comet*`), Milestone 8 ODE/delta/chebmatrix (`deltafun`, `chebmatrix`, `bvp4c`), 2D/3D constructors (`randnfun2`, `conformal`), and remaining quasimatrix edge cases.

## Verification
- `uv run ruff check packages targets` — All checks passed!
- `uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src packages/matlab-backends/src packages/chebfun-dsl/src targets/chebfun/src` — Success: no issues found in 30 source files.
- `uv run pytest` across `matlab-ir`, `matlab-runtime-numpy`, `matlab-backends`, `chebfun-dsl`, and `targets/chebfun` (including `test_milestone7_core1d.py` live MATLAB R2026a `rtol=1e-12, atol=1e-12` parity on splitting, periodic trig, quasimatrix SVD, AAA, `legpts`, `jacpts`) — **54 passed**.
- `uv run pytest targets/pyodide/tests` — **3 passed**: pure-Python `-py3-none-any.whl` wheels, WebAssembly vertical-slice suite, and rebuilt `demo/chebfun_playground.html` (946 `.py` files, 1014.4 KB zip / 1392.0 KB HTML) executing all 9 MATLAB + 4 YAML playground examples in Pyodide.
