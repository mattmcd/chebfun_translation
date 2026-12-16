# Milestone 6 Implementation Summary (2026-12-16)

Branch: `milestone-6/compiler-oop-runtime`  
Plan: `doc/llm/20261216_06_01_implementation_plan.md`  
Scoreboard: `doc/llm/parity_scoreboard.md` (`doc/llm/parity_scoreboard.json`)

## Key Deliverables
1. **`matlab-ir` OOP Folder Lowering:** Frozen `ClassBundle` IR node (with JSON round-trip), `lower_class_folder`, inheritance graph helpers (`get_ancestors`, `is_handle_class`, `is_static_method`), private/class method resolution, and `< handle` CoW suppression.
2. **`matlab-runtime-numpy` Expansion:** `MatlabError`, `MatlabHandleObject`, `ml_dispatch`, `ml_setfield`, `ml_subsref`/`ml_subsasgn`, `ml_unpack_varargout`, distinct elementwise/matrix operators, `scipy.sparse` operator & indexing support, array deletion (`a(idx) = []`), comprehensive stdlib shims (`stdlib.py`), and `array_api_compat.py` (pure Python + NumPy/SciPy only).
3. **`matlab-backends` Package-per-Class Emitter & Manifest:** `class_emitter.py` emitting `_class.py`, `<method>.py`, `_private/`, `_lazy.py`, auto-wired Python operator dunders, `__new__`/`_matlab_ctor` constructor lowering, `nargout` isolation, `persistent` variable caching, and YAML manifest driver (`manifests/chebfun_m6.yaml`).
4. **`targets/chebfun` Mechanically Translated Core & Thin Pythonic Facade:** `@onefun`, `@smoothfun`, `@chebtech` (89 methods), `@chebtech1` (13 methods), `@chebtech2` (13 methods), 16 root helpers, Python preferences (`prefs.py`), and `api.py` (`cb.var`, `cb.chebfun`, `cb.diff`, `cb.chebop`, `L.solve`).
5. **Automated Local Parity Scoreboard:** **58 / 67 (86.6%)** pure-Python test files passing (**6/6 `chebtech1`**, **6/6 `chebtech2`**, **46/55 `chebtech`**; **90.6%** of MATLAB R2026a's 64/67 passing tests; **856/870** subtests, **0 compile errors**, **0 missing builtins**).

## Verification
- `uv run ruff check packages targets` — passed
- `uv run mypy packages/*/src targets/chebfun/src` — 0 issues across 30 source files
- `uv run pytest` across `matlab-ir`, `matlab-runtime-numpy`, `matlab-backends`, `chebfun-dsl`, `targets/chebfun`, and `targets/pyodide` (including pure-Python wheels, WebAssembly suite, rebuilt 552 KB playground HTML demo, and MATLAB R2026a parity tests) — all passed.
