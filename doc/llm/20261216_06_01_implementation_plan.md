# Milestone 6 Implementation Plan: Compiler OOP Lowering, Runtime Stdlib, Pythonic Facade & Parity Scoreboard

## Goal Description

Upgrade the MATLAB-to-Python toolchain (`matlab-ir`, `matlab-backends`, `matlab-runtime-numpy`) so entire MATLAB `@ClassName/` class folders translate mechanically into Python packages with faithful MATLAB OOP semantics, expand the pure-Python/NumPy/SciPy runtime stdlib and preferences layer, expose a thin SymPy/MATLAB-like Python facade (`cb.var`, `cb.chebfun`, `cb.diff`, `cb.chebop`, `L.solve`), and establish an automated local **Python-vs-MATLAB R2026a parity scoreboard** across Chebfun's 63 `chebtech*` test files (`tests/chebtech1/`, `tests/chebtech2/`, `tests/chebtech/`).

This milestone completes the foundation required for Milestones 7 (`@trigtech`, `@bndfun`, piecewise `@chebfun`, `aaa`) and 8 (`@adchebfun`, `@treeVar`, `@ultraS`, full `@chebop`, `@singfun`, *Exploring ODEs* Appendix B).

```mermaid
flowchart LR
    M["vendor/chebfun/@ClassName/*.m"] --> A["matlab-antlr (100% parse)"]
    A --> IR["matlab-ir (ClassBundle + Resolve + CoW/nargout)"]
    IR --> BE["matlab-backends (Package-per-Class Emitter)"]
    BE --> GEN["targets/chebfun/translated/<cls>/ (*.py + _private/)"]
    RT["matlab-runtime-numpy (Pure Python + NumPy/SciPy)"] --> GEN
    PREF["chebpref / chebfunpref / cheboppref (Python Shim)"] --> GEN
    GEN --> FAC["Thin Pythonic Facade (cb.var, cb.chebfun, cb.diff, cb.chebop)"]
    GEN --> SB["Parity Scoreboard (Python vs MATLAB R2026a)"]
    ORC["matlab-oracle (R2026a)"] --> SB
```

---

## Aligned Design Decisions

1. **Two-layer architecture:** Mechanical `@ClassName/` OOP compiler + runtime + parity scoreboard as the core layer, with a thin Pythonic facade (`cb.var`, `cb.chebfun`, `cb.diff`, `cb.cumsum`, `cb.sum`, `cb.roots`, `cb.chebop`, `L.solve`, auto-wired Python operators) sitting directly on top.
2. **Package-per-class codegen layout:** Each MATLAB `@ClassName/` directory translates to a Python subpackage (`translated/<cls>/`) with one `.py` file per `.m` method, a `_private/` subpackage for private helpers, and an auto-generated class module (`_class.py` / `__init__.py`) binding inheritance, properties, constructor, static/instance methods, and Python operator dunders.
3. **Runtime & preferences scope:** Clean Python `chebpref` / `chebfunpref` / `cheboppref` matching Chebfun defaults; demand-driven `matlab-runtime-numpy` expansion prioritizing all builtins required by `tests/chebtech*` (63 test files) first, plus Milestone 6 sparse/eig/special/ODE shims with unit tests.
4. **Local parity scoreboard focus:** Target **>= 80% test-file pass rate** across `tests/chebtech1/` (6), `tests/chebtech2/` (6), and `tests/chebtech/` (51), with checked-in `doc/llm/parity_scoreboard.md` and `doc/llm/parity_scoreboard.json` plus adversarial tests. GitHub Actions CI and headless Chrome smoke checks are deferred to later milestones.
5. **Pyodide Compatibility Constraint:** `matlab-runtime-numpy` and `chebfun-target` remain strictly pure Python + `numpy`/`scipy` (`-py3-none-any.whl`) with zero C extensions or non-Pyodide dependencies. Existing Phase 4/5 and Pyodide Node.js tests stay green throughout Milestone 6.

---

## Proposed Changes

Work executes on feature branch `milestone-6/compiler-oop-runtime` branched from `main`.

### Component 1: `packages/matlab-ir` — `@ClassName/` Folder IR & OOP Resolution
- **`nodes.py` / `serde.py`:** Add frozen dataclass `ClassBundle` representing a lowered `@ClassName/` folder (`classdef_module`, `method_modules`, `private_modules`, `superclasses`, `static_methods`, `abstract_methods`, `is_handle`) with JSON round-trip support.
- **`symbol_table.py`:** Add inheritance graph helpers (`get_ancestors`, `is_handle_class`, `is_static_method`, `all_class_methods`, `private_helpers_for_class`) and missing builtins (`verLessThan`, `spones`, `toeplitz`, `hankel`, `accumarray`, `mat2cell`, `cell2mat`, `num2cell`, `narginchk`, `nargoutchk`, etc.).
- **`resolve.py`:** Inside `@ClassName/*.m` and `private/*.m`, tag bare calls as `"private"`, `"class_method"`, or `"static_method"`; resolve `obj@Super(args)` and `method@Super(obj, args)`.
- **`semantics.py`:** Preserve CoW `mutated_params` guards on value classes, skip CoW receiver copy for `< handle` classes, and accurately tag `varargout`/`nargout`.
- **`pipeline.py`:** Add `lower_class_folder(class_dir, *, symbol_table, exclude_methods) -> ClassBundle`.

### Component 2: `packages/matlab-runtime-numpy` — OOP Dispatch, Errors, Stdlib & Array-API Boundary
- **`context.py`:** Add `MatlabError(RuntimeError)` (`.identifier`, `.message`), `MatlabHandleObject(MatlabObject)`, `MatlabObject.__array_priority__ = 1000.0`, `ml_subsref`/`ml_subsasgn`, `ml_unpack_varargout`, and `ml_wrap_exception`.
- **`array.py`:** Distinguish `times` vs `mtimes`, `rdivide` vs `mrdivide`, `ldivide` vs `mldivide`, `power` vs `mpower`, `transpose` vs `ctranspose`, relational ops, `horzcat`/`vertcat`, and `subsref`/`subsasgn` on `MatlabObject`, plus MATLAB cell-array helpers and logical mask indexing.
- **`builtins.py` (and clean helper submodules):** Polymorphic `_dispatch_obj` for overridden builtins (`isempty`, `size`, `abs`, `sum`, `diff`, `cumsum`, `minandmax`, `roots`, `qr`, `feval`, etc.), plus demand-driven stdlib expansion:
  - Predicates, strings, version & RNG (`isa`, `verLessThan` emulating R2026a, `rng`, `rand`/`randn`/`randi`/`randperm`, `str2func`/`func2str`, `isfield`/`fieldnames`, `error`/`warning`, `deal`, etc.)
  - Elementary & special functions (`scipy.special`: `airy`, `bessel*`, `gamma`, `gammaln`, `erf`, `erfc`, hyperbolic/inverse trig, etc.)
  - Array & cell utilities (`cellfun`, `arrayfun`, `bsxfun`, `unique`, `sortrows`, `intersect`, `ismember`, `setdiff`, `accumarray`, `sub2ind`, `ind2sub`, `ndgrid`, `meshgrid`, `blkdiag`, `diag`, `triu`, `tril`, `toeplitz`, `hankel`, `circshift`, `permute`, `squeeze`, `mat2cell`, `cell2mat`, `num2cell`, `conv`, `polyval`, `polyfit`, etc.)
  - Sparse & linear algebra (`sparse`, `spdiags`, `speye`, `spones`, `full`, `issparse`, `eig`, `eigs`, `lu`, `chol`, `cond`, `pinv`, `null`, `orth`, `expm`, `dct`, `fftshift`, etc.)
  - ODE solver bridges (`ode113`, `ode45`, `ode23`, `ode15s`, `odeset` over `scipy.integrate.solve_ivp`)
- **`array_api_compat.py`:** Explicit Array-API namespace hook (`get_xp`) for hot-path array kernels.

### Component 3: `packages/matlab-backends` — Package-per-Class Emitter & Manifest Driver
- **`numpy_visitor.py`:** Constructor lowering (`__new__` + `_init_default_props` + `_matlab_ctor`), inherited `@staticmethod` detection, bare class/private method dispatch, `SuperclassAccess`, `varargin`/`varargout`, `try ... catch ME` wrapping, and automatic Python operator dunder wiring.
- **`class_emitter.py`:** `emit_class_package(bundle, out_dir, ...)` writing `<method>.py`, `_private/<helper>.py`, `_class.py`, and `__init__.py`.
- **`manifest.py` + `manifests/chebfun_m6.yaml` + `scripts/translate_chebfun_slice.py`:** Declarative YAML manifest translating `onefun`, `smoothfun`, `chebtech`, `chebtech1`, `chebtech2`, required root helpers, and `tests/chebtech*` (excluding GUI/plotting files).

### Component 4: `targets/chebfun` — Translated `@chebtech*`, Preferences Shim & Thin Pythonic Facade
- **`prefs.py`:** Pure-Python `chebpref`, `chebfunpref`, `cheboppref` matching Chebfun v5 defaults.
- **`translated/{onefun,smoothfun,chebtech,chebtech1,chebtech2}/`:** Mechanically translated packages.
- **`chebtech2.py`:** Thin re-exports of translated `chebtech`, `chebtech1`, `chebtech2`.
- **`api.py` + `__init__.py` + `chebop.py`:** Thin Pythonic facade (`cb.var`, `cb.chebfun`, `cb.diff`, `cb.cumsum`, `cb.sum`, `cb.roots`, `cb.chebop`, `L.solve`, math functions).

### Component 5: Automated Parity Scoreboard & Adversarial Test Suite
- **`targets/chebfun/scripts/run_parity_scoreboard.py`:** Translates and runs all 63 `tests/chebtech1/`, `tests/chebtech2/`, and `tests/chebtech/` files in pure Python and (with `--with-matlab`) MATLAB R2026a, categorizing failures and writing `doc/llm/parity_scoreboard.md` and `doc/llm/parity_scoreboard.json`.
- **`targets/chebfun/tests/test_oop_and_adversarial.py` & `packages/matlab-runtime-numpy/tests/test_runtime_stdlib.py`:** OOP inheritance, value CoW vs `< handle`, nested `nargout`, `varargin`/`varargout`, `try/catch ME`, unhappy/singular functions, thin Pythonic facade, and stdlib shim tests.

---

## Verification Plan
1. `uv run ruff check packages targets` and `uv run mypy packages targets/chebfun/src`
2. `uv run pytest packages/matlab-ir packages/matlab-runtime-numpy packages/matlab-backends packages/chebfun-dsl`
3. `uv run python packages/matlab-backends/scripts/translate_chebfun_slice.py` + `uv run pytest targets/chebfun/tests/test_translated_pure_python.py targets/chebfun/tests/test_oop_and_adversarial.py`
4. `uv run python targets/chebfun/scripts/run_parity_scoreboard.py --with-matlab` + `uv run pytest targets/chebfun/tests/test_matlab_parity.py` (target: 100% on `tests/chebtech1/` & `tests/chebtech2/`, >= 80% overall across all 63 `tests/chebtech*` files)
5. `uv run pytest targets/pyodide` (pure-Python wheel purity + Pyodide Node.js suite)
