# MATLAB-to-Python Toolchain Implementation Plan (Reference Target: Chebfun)

## Global Engineering Constraints
- **Package Manager:** `uv` workspaces (Python 3.12+). All commands run via `uv run`.
- **Reference Codebase:** `vendor/chebfun` (git submodule). Never modify files inside `vendor/`.
- **Architecture Rule:** Never translate ANTLR4 parse trees directly to target Python. Always lower `ANTLR4 Parse Tree -> Normalized IR (matlab-ir) -> Target Backend`.
- **Verification Rule:** Every phase must end with automated `pytest` verification.

---

## Phase 1: Workspace Setup & MATLAB R2026a Oracle
**Goal:** Establish the `uv` monorepo and verify that Chebfun's native MATLAB test suite can be executed and asserted from Python via `matlabengine`.

### Tasks
1. Initialize a virtual `uv` workspace root `pyproject.toml` with members `["packages/*"]` and shared dev dependencies (`pytest`, `ruff`, `mypy`, `antlr4-python3-runtime`).
2. Add `https://github.com/chebfun/chebfun` as a git submodule at `vendor/chebfun`.
3. Create `packages/matlab-oracle`:
   - Configure `matlabengine` as an optional/local dependency compatible with MATLAB R2026a.
   - Implement a session-scoped `pytest` fixture that starts a single MATLAB Engine instance (`matlab.engine.start_matlab("-nodesktop -nosplash")`) and adds `vendor/chebfun` to the MATLAB path.
   - Write a baseline MATLAB smoke script to verify `chebfun` tests run and pass natively in R2026a.
4. Build a test-discovery wrapper in `packages/matlab-oracle` that scans `vendor/chebfun/tests/`, invokes individual test functions via the Engine, and maps MATLAB pass/fail vectors (`pass = [1 1 0 ...]`) into structured `pytest` test cases.

### Exit Criteria
- `uv sync --all-packages` succeeds cleanly.
- `uv run pytest packages/matlab-oracle` executes a starter subset of Chebfun tests (e.g., `tests/chebfun/test_constructor.m`) through MATLAB R2026a and reports pass/fail parity.

---

## Phase 2: Complete ANTLR4 MATLAB Grammar (`matlab-antlr`)
**Goal:** Build a standalone, PyPI-ready ANTLR4 lexer/parser capable of parsing 100% of `vendor/chebfun` source and test files with zero syntax errors.

### Tasks
1. Create `packages/matlab-antlr` with `grammar/MatlabLexer.g4` and `grammar/MatlabParser.g4`, starting from the `antlr/grammars-v4` MATLAB grammar.
2. Add missing modern MATLAB and Chebfun syntax:
   - `classdef` blocks (`properties`, `methods`, `events`, `enumeration`) with attribute lists `(Static, Access = private, Hidden)`.
   - Package/class path syntax (`+pkg`, `@class`), superclasses (`< handle`), and method calls (`obj.method()`, `pkg.func()`).
   - Anonymous functions (`@(x) ...`), function handles (`@sin`), cell arrays (`{}`), dynamic field names (`s.(field)`), and `~` ignored outputs.
   - Lexer disambiguation for transpose `'` vs. char-vector `'...'` and double-quoted strings `"..."`.
3. Add a build script (`scripts/generate_parser.py`) to compile `.g4` files into `src/matlab_antlr/generated/`.
4. Write a corpus-wide parser test in `packages/matlab-antlr/tests/test_corpus.py` that parses every `.m` file in `vendor/chebfun` and logs failing files + line numbers.
5. Iterate on the grammar until the corpus parse rate reaches 100% (or explicitly documents any deprecated/unreachable test files).

### Exit Criteria
- `uv run pytest packages/matlab-antlr` parses 100% of `vendor/chebfun` `.m` files with zero syntax errors.
- `packages/matlab-antlr` has zero dependencies on `matlabengine` or `chebfun` and builds cleanly via `uv build`.

---

## Phase 3: Normalized IR & Symbol Resolution (`matlab-ir`)
**Goal:** Lower ANTLR4 parse trees into a clean, language-agnostic Python dataclass IR that resolves MATLAB's syntactic ambiguities.

### Tasks
1. Define immutable dataclass IR nodes in `packages/matlab-ir`:
   - `Module`, `ClassDef`, `FunctionDef` (capturing `in_args`, `out_args`, `uses_nargout`, `uses_varargin`), `Assign`, `IndexAccess`, `Call`, `MatrixLiteral`, `CellLiteral`, `BinaryOp`, `ForLoop`, `WhileLoop`, `IfStmt`, `AnonymousFunc`.
2. Implement an ANTLR4 visitor (`ParseTreeToIR`) to construct the raw IR.
3. Implement a **Symbol Resolution Pass** that inspects the MATLAB directory tree (`+packages`, `@classes`, local functions, builtins) to disambiguate `a(i)` into either `Call(target=a, args=[i])` or `IndexAccess(target=a, indices=[i])`.
4. Implement a **Semantics Tagging Pass** that flags:
   - Mutated array arguments (requiring Copy-on-Write guards).
   - `end` expressions inside indexing (requiring dimension-aware lowering).
   - `nargout`-dependent functions.

### Exit Criteria
- Round-trip serialization (IR -> JSON -> IR) works for a vertical slice of Chebfun (`@chebtech`, `@chebtech2`, and core `@chebfun` constructor).
- Unit tests confirm `a(i)` disambiguation and `nargout` detection on representative Chebfun files.

---

## Phase 4: NumPy Runtime & First Vertical Slice (`matlab-runtime-numpy`, `matlab-backends`)
**Goal:** Translate a minimal, working vertical slice of Chebfun to Python/NumPy and pass the translated tests against the Phase 1 MATLAB oracle.

### Tasks
1. Create `packages/matlab-runtime-numpy` containing minimal, well-tested runtime primitives:
   - `ml_array` / helper functions enforcing 2D-minimum semantics and 1-based indexing helpers (`ml_get`, `ml_set`, `ml_colon`).
   - Builtin shims mapped to NumPy/SciPy (`fft`, `ifft`, `linsolve`, `qr`, `svd`, `eps`, `nargout` context).
2. Create `packages/matlab-backends/src/matlab_backends/numpy_visitor.py` that lowers `matlab-ir` to readable Python code using `matlab-runtime-numpy`.
3. Select a **Vertical Slice** (do not translate the whole repo yet):
   - Target: 1D Chebyshev approximation (`chebtech2` + basic `chebfun` construction + `+`, `-`, `*`, `diff`, `sum`).
4. Translate both the vertical-slice source files and their corresponding test files into `targets/chebfun/`.
5. Run the translated tests in pure Python and compare numerical outputs against the Phase 1 MATLAB oracle within floating-point tolerance (`rtol=1e-12, atol=1e-12`).

### Exit Criteria
- The vertical slice runs in pure Python (no MATLAB installed) and passes numerical parity tests against MATLAB R2026a.

---

## Phase 5: External Mathematical DSL & Multi-Target Backends (Pyodide / JAX)
**Goal:** Decouple high-level mathematical intent from MATLAB mechanics and enable browser (Pyodide) and autodiff (JAX) targets.

### Tasks
1. **Pyodide Target:** Verify `matlab-runtime-numpy` + `targets/chebfun` are pure Python + NumPy/SciPy (no C extensions outside Pyodide's built-in packages) and run the Phase 4 test suite inside Pyodide.
2. **External Mathematical DSL:**
   - Design a declarative Python/YAML DSL inspired by DCP and Trefethen's *Exploring ODEs* (e.g., `Domain`, `ChebFun`, `DiffOp`, `BoundaryCondition`, `SpectralSolve`).
   - Implement a lifting/mapping layer from the DSL to the translated Chebfun kernels.
3. **JAX Backend (`jax_visitor.py`):**
   - Implement an IR-to-JAX visitor for pure numerical kernels (fixed-degree Chebyshev transforms, differentiation matrices, Clenshaw evaluation).
   - Keep adaptive degree-doubling loops in Python host code or lower to padded `jax.lax.while_loop`.

### Exit Criteria
- Vertical slice executes in Pyodide.
- At least one end-to-end ODE example from *Exploring ODEs* runs via the External DSL on both NumPy and JAX backends with verified gradients (`jax.grad`).