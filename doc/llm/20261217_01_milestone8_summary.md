# Milestone 8 Summary: Full ODE / BVP / EVP / IVP & Singularity Engine (2026-12-17)

**Branch:** `milestone-8/chebop-and-singularities`

## 1. Key Deliverables

1. **Parallelized Parity Scoreboard (`targets/chebfun/scripts/run_parity_scoreboard.py`):**
   - Added `--workers` (`ProcessPoolExecutor`), `--filter`, dynamic manifest titles, lazy imports (preventing stale `sys.modules` after re-translation), and automatic `cheboppref.setDefaults("factory")` resets.
2. **Full 35-Class 1D + ODE + Singularity Translation (`packages/matlab-backends/manifests/chebfun_m8.yaml`):**
   - Extended M7 (20 classes, 78 root functions, 9 suites / 375 tests) to **35 classes, 83 root functions, 19 suites / 595 tests (1,703 generated `.py` files, 0 syntax/compile errors)**:
     - **Singularities & impulses:** `@deltafun` (joining M7's `@singfun` and `@unbndfun`).
     - **Block operators & spectral discretizations:** `@linBlock`, `@operatorBlock`, `@functionalBlock`, `@blockFunction`, `@blockCoeff`, `@chebmatrix`, `@linopConstraint`, `@linop`, `@coeffsDiscretization`, `@ultraS`, `@trigspec`.
     - **Automatic differentiation, IVP trees & solvers:** `@adchebfun`, `@treeVar`, `@chebop` (+ full Chebfun v5 factory defaults & parsers in `cheboppref`, un-excluded `quantumstates`, plus `pdeset`, `ultracoeffs`, `sing`, `fov`, `chebpolyvalm`).
3. **Compiler & Runtime Hardening (`matlab-ir`, `matlab-backends`, `matlab-runtime-numpy`):**
   - **Compiler:** Dotted `FuncHandle` imports (`@chebop.displayInfo`), `@class` handle mapping, inline `classdef` method resolution (`updateDomain`, `vectorizeOp`, `mult`), unqualified workspace-function precedence (`trigpts`/`chebpts`), `[varargout{1:nargout}]` multi-output cell capture, multi-output binary ops (`[u, v] = N \ rhs`), `@(varargin)` anonymous functions, `nargin` local reassignment, `DynamicFieldAccess` via `ml_getfield`, and `ml_getfield_or_empty` for nested cell/field assignment (`f.blocks{k, 1} = ...`).
   - **Runtime:** MATLAB property accessors (`set_<prop>`/`get_<prop>` with re-entrancy guards), builtin `subsref`/`subsasgn` (receiver-only dispatch for cells/arrays/structs/objects), `lu(A, 'vector')` 1-based permutation vector, sparse row/column deletion (`P(v, :) = []`), cell-array preservation in `reshape`/`fliplr`/`flipud`/`flip`, callable-safe `flip*`, `_CellList` flattening in `ml_get`/`feval`, multi-output `cellfun` + `'uniform*'` prefix matching, `strncmp`/`strncmpi` cell broadcasting, `inputParser` + `validateattributes`, `nargin(fh)`/`nargout(fh)`, `functions`/`func2str`, `regexp`/`regexprep`/`str2double`, `assignin` + enhanced `eval_`/`inline` (`[a; b]`, `c{i}`, assignments, operator aliases), `deval`/`ode78`/`ode89`/complete `odeset`, `rref`, `svds`, `gmres`, `pcg`, `minres`, `nchoosek`, `ellipj`, `ellipke`, `join`, `tic`/`toc`, and object dispatches for `eye`/`zeros`/`ones`/`linsolve`/`deal`/`dot`/`eig`/`expm`/`cellfun`.
4. **Pythonic `cb.chebop` Facade (`targets/chebfun/src/chebfun_target/{chebop,api,__init__}.py`):**
   - Replaced the Phase 5 linear-only tracer with a thin facade over the mechanically translated `@chebop`/`@linop`/`@ultraS`/`@adchebfun`/`@treeVar` stack, exposing `cb.eigs`, `cb.expm`, `cb.ultraS`, `cb.adchebfun`, `cb.treeVar`, `cb.deltafun`, `cb.linop`, `cb.chebmatrix`, etc., with 100% backwards compatibility across `chebfun-dsl`, live MATLAB parity tests, and Pyodide WebAssembly.
5. ***Exploring ODEs* Appendix B ("100 More Examples") Benchmark (`targets/chebfun/tests/exploring_odes/`):**
   - Authored 100 self-contained MATLAB/Chebfun ODE snippets spanning all 7 Appendix B categories, compiled end-to-end through `matlab-antlr -> matlab-ir -> matlab-backends` and verified numerically against live **MATLAB R2026a**: **100 / 100 (100.0%)** passing (exceeding the $\ge 80\%$ exit criterion).

## 2. Verification Snapshot

- **`doc/llm/appendix_b_scoreboard.md`:** **100 / 100 (100.0%)** live MATLAB R2026a parity across all 7 categories (0 compile errors, 0 Python errors, 0 MATLAB errors).
- **`doc/llm/parity_scoreboard.md`:** **455 / 595 (76.5%)** native Chebfun tests passing across 19 suites (**0 compile errors**), including:
  - `chebtech1`: 6/6 (100%), `chebtech2`: 6/6 (100%), `chebtech`: 53/55 (96.4%), `trigtech`: 49/53 (92.5%), `adchebfun`: 24/26 (92.3%), `classicfun`: 11/12 (91.7%), `unbndfun`: 10/11 (90.9%), `deltafun`: 17/19 (89.5%), `bndfun`: 12/14 (85.7%), `treeVar`: 6/7 (85.7% — 100% non-plotting), `linop`: 22/27 (81.5%), `singfun`: 19/24 (79.2%), `chebfun`: 111/166 (66.9%), `chebmatrix`: 10/15 (66.7% — 83.3% non-plotting), `chebop`: 65/99 (65.7%), `misc`: 31/52 (59.6%), `functionalBlock`/`operatorBlock`/`trigspec`: 100%.
- **Code quality & workspace tests:**
  - `uv run ruff check packages targets` — 0 issues
  - `uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src packages/matlab-backends/src packages/chebfun-dsl/src targets/chebfun/src` — 0 issues (30 source files)
  - Workspace pure-Python + Appendix B curated + `chebfun-dsl` + Pyodide WASM (`pytest`) — **76 passed**
  - Live MATLAB R2026a parity (`targets/chebfun/tests/test_matlab_parity.py`) — **3 passed**
  - `demo/chebfun_playground.html` rebuilt cleanly (1.7 MB) and verified in Pyodide WebAssembly (all 9 MATLAB + 4 YAML examples passing).

## 3. Next Milestone (Milestone 9)

- Split `targets/pyodide/scripts/build_demo_html.py` into `lite` (< 600 KB) vs. `full1d` modular browser bundles and expand `targets/pyodide/demo/examples.json` with nonlinear BVP, `eigs`, periodic, and IVP highlights.
- Audit hot-path kernels against Python Array API and extend `chebfun-dsl` to lift nonlinear BVPs and eigenvalue problems onto JAX (`jax.grad`).
