# Milestone 7.5 — 1D Chebfun & Misc Runtime Hardening

**Branch:** `milestone-7.5/chebfun-runtime-hardening`  
**Base:** `main` (`4c10fb9`, post-Milestone 7 PR #7)

## Goal
Before beginning Milestone 8 (`@chebop`, `@linop`, `@chebmatrix`, `@adchebfun`, `@treeVar`, `@ultraS`), eliminate the high-leverage compiler and runtime failure clusters across `tests/chebfun`, `tests/misc`, `tests/trigtech`, and `tests/unbndfun`—especially quasimatrix/object-array dispatch, `subsref`/`subsasgn` indexing, and MATLAB array semantics that Milestone 8's block operator stack depends on.

## Parity Scoreboard Improvement

| Suite | Milestone 7 | Milestone 7.5 | Delta | Runtime Errors (M7 → M7.5) |
|---|---:|---:|---:|---:|
| `chebtech1` | 6 / 6 (100.0%) | **6 / 6 (100.0%)** | — | 0 → **0** |
| `chebtech2` | 6 / 6 (100.0%) | **6 / 6 (100.0%)** | — | 0 → **0** |
| `chebtech` | 52 / 55 (94.5%) | **52 / 55 (94.5%)** | — | 0 → **0** |
| `trigtech` | 48 / 53 (90.6%) | **49 / 53 (92.5%)** | +1 | 1 → **0** |
| `classicfun` | 11 / 12 (91.7%) | **11 / 12 (91.7%)** | — | 0 → **0** |
| `unbndfun` | 8 / 11 (72.7%) | **10 / 11 (90.9%)** | +2 | 2 → **0** |
| `bndfun` | 12 / 14 (85.7%) | **12 / 14 (85.7%)** | — | 0 → **0** |
| `chebfun` | 53 / 166 (31.9%) | **106 / 166 (63.9%)** | **+53** | 88 → **25** |
| `misc` | 16 / 52 (30.8%) | **28 / 52 (53.8%)** | **+12** | 20 → **3** |
| **Total** | **212 / 375 (56.5%)** | **280 / 375 (74.7%)** | **+68** | **111 → 28 (-83)** |

- **Subtests passing (across completed files):** **3,766 / 3,830 (98.3%)** (up from 2,747 / 2,797, **+1,019 subtests**).
- **Compile errors:** **0 / 375**.
- **Runtime errors in the 7 lower suites:** **0**.
- **Remaining 28 `runtime_error`s:** 9 per-file 25s timeouts (`compose_unary`, `max`, `nextpow2`, `polyfitL1`, `range`, `rdivide`, `roots`, `sign`, `times`), 14 Milestone 8 / 2D / niche MATLAB builtins (`chebpoly`→`ultraS`, `pdeset`, `quantumstates`, `ellipj`, `ellipke`, `interp1`, `pchip`, `spline`, `residue`, `quadgk`, `cheb2Prefs`), and 5 minor edge cases (`atan2`, `cf`, `chebpoly`, `minandmax`, `norm`).

## Key Fixes Implemented

### 1. Runtime Object-Array / Quasimatrix & Dispatch (`packages/matlab-runtime-numpy`)
- **MATLAB `InferiorClasses` precedence (`context.py`):** Replaced ad-hoc total-order precedence with the exact `InferiorClasses` table extracted from `vendor/chebfun/@*/*.m` (leftmost object wins unless a later argument explicitly declares it inferior).
- **Object-array `ml_getfield` & `ml_setfield` (`context.py`):** Added 1x1 unwrapping, external `subsref('.', field)` dispatch, internal method/comma-separated-list (`_CellList`) handling, and `invoke_methods=False` when resolving call/index targets (preserving `chebtech2.alias(c, n)` in live playground code).
- **`subsref` / `subsasgn` colon & `{}` indexing (`context.py`, `array.py`):** Normalized `ML_COLON` (`slice(None)`) to `':'` and flattened `_CellList` arguments; added `ml_subsref_cell` / `ml_subsasgn_cell` dispatch in `ml_cell_get` / `ml_cell_set` (enabling `f{a, b}` domain restriction).
- **Quasimatrix operators, `end`, & stdlib dispatch (`array.py`, `builtins.py`, `stdlib.py`):** Updated `_is_matlab_obj` and `ml_end` for `ndarray(dtype=object)` quasimatrices; fixed `isscalar` on `MatlabObject`s via `size(x)`; added object dispatch across `num2cell`, `qr`, `svd`, `rank`, `null`, `orth`, `inv`, `kron`, `diag`, `find`, `logical`, `permute`, `polyfit`, `polyval`, `repmat`, `flipud`, `fliplr`, `cumprod`, `xor`, `double`, and `*extra` forwarding on `ml_mrdivide`/`ml_mldivide`.

### 2. MATLAB Array, Cell & Math Semantics (`packages/matlab-runtime-numpy`)
- **Array indexing & shape rules (`array.py`, `builtins.py`, `stdlib.py`):** Automatically strip trailing singleton dims beyond 2D in `ml_array` (MATLAB semantics); collapse trailing dims on 2-index access to >2D arrays; add N-D empty deletion in `ml_set`; support shorter logical masks (`flat[np.flatnonzero(mask)]`), `':'` string indices, vector indices in `ml_cell_set`, empty-cell normalization (`[]` vs `[[]]`), cell-array `repmat`, 1x1 cell broadcasting in `strcmp`/`strcmpi`, `axis >= ndim` in reductions (`any`, `all`, `sum`, `prod`, `cumsum`, `diff`), and sparse-matrix conversion in `ml_array`.
- **Math & stdlib additions (`builtins.py`, `stdlib.py`):** Complex elementwise `floor`/`ceil`/`round`/`fix`, complex-safe `acosh`/`asech` and degree-trig functions, `bsxfun` column/elementwise fallback for user lambdas (`@(u,v) u*v`), `cond([]) == 0`, `pascal`, `polyder`, `polyint`, `reallog`, `realpow`, `realsqrt`, `erfcx`, `strfind`, `ml_realmax`/`ml_realmin`/`ml_flintmax`, and N-D alignment in `cell2mat`.

### 3. Compiler Lowering (`packages/matlab-backends`)
- **Bare 0-arg external functions (`numpy_visitor.py`, `manifest.py`, `class_emitter.py`):** Automatically invoke bare `Identifier`s referencing standalone translated functions (`chebfuneps()`, `smoothie()`, etc.) while preserving bare symbols as call/index/handle targets.
- **Reassigned local variables (`numpy_visitor.py`):** Route non-empty calls on local variables (`v(args...)`) through `ml.ml_get` with `end` target tracking so variables reassigned from function handles to numeric arrays work identically to MATLAB.
- **Method-vs-class shadowing & `__new__` (`class_emitter.py`, `numpy_visitor.py`):** Alias shadowed classes (`@chebfun/domain.m` calling `domain.merge(...)` via `_cls_domain`), emit `ml.ml_getfield(..., False)` for non-class `FieldAccess` index targets (`f.funs{1}`), use `ml.ml_object_class` in generated `__new__`, and fix `realmax`/`realmin`/`flintmax` constant vs callable emission.

## Verification
- `uv run ruff check packages targets` — **All checks passed**.
- `uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src packages/matlab-backends/src packages/chebfun-dsl/src targets/chebfun/src` — **Success: no issues found in 30 source files**.
- `uv run pytest` across `matlab-ir`, `matlab-runtime-numpy` (including 5 new Milestone 7.5 regression tests in `test_milestone7_5_hardening.py`), `matlab-backends`, `chebfun-dsl`, and `targets/chebfun` (including all 8 tests in `test_matlab_parity.py` and `test_milestone7_core1d.py` verified against live MATLAB R2026a) — **59 passed**.
- `uv run pytest targets/pyodide/tests -v -s` — **3 passed** (pure-Python `-py3-none-any.whl` wheels, WebAssembly vertical-slice suite, and rebuilt `demo/chebfun_playground.html` executing all 9 MATLAB + 4 YAML examples in Pyodide).
- `uv run python targets/chebfun/scripts/run_parity_scoreboard.py --skip-translate --timeout 25` — **280 / 375 (74.7%) passing**, **3,766 / 3,830 subtests**, **0 compile errors**.
