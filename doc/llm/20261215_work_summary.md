# Day 1 Work Summary & Retrospective (2026-12-15)

## 1. Overview of What We Built Today

Across five merged pull requests (`#1`–`#5`) on `https://github.com/mattmcd/chebfun_translation`, we took the project from an empty repository to an end-to-end MATLAB-to-Python/Pyodide/JAX compiler pipeline verified against MATLAB R2026a and running live in a browser:

| Milestone | PR / Commit | Key Deliverable |
|---|---|---|
| **Phase 1: Workspace & Oracle** | `main` initial | `uv` Python 3.12 workspace, immutable `vendor/chebfun` submodule, `packages/matlab-oracle` wrapping MATLAB R2026a (`matlabengine`) as a `pytest` oracle. |
| **Phase 2: MATLAB Grammar** | PR #1 | `packages/matlab-antlr` (ANTLR4 lexer/parser with `MatlabLexerBase` transpose/quote & `end`-index disambiguation) achieving **100% parse rate across all 3,435 `.m` files** in `vendor/chebfun`. |
| **Phase 3: Normalized IR** | PR #2 | `packages/matlab-ir` frozen dataclass IR, `ParseTreeToIR`, directory-aware symbol resolution (`Call` vs. `IndexAccess`), CoW / `end` / `nargout` semantics tagging, and JSON round-trip. |
| **Phase 4: NumPy Runtime & 1D Vertical Slice** | PR #3 | `packages/matlab-runtime-numpy`, `packages/matlab-backends` (`numpy_visitor`), and `targets/chebfun` translating core `chebtech2` kernels + Chebfun's own `test_*.m` files and matching MATLAB R2026a to `rtol=1e-12, atol=1e-12`. |
| **Phase 5: External DSL, Pyodide & JAX** | PR #4 | `packages/chebfun-dsl` (Python/YAML ODE DSL on NumPy & JAX with verified `jax.grad`), `jax_visitor.py`, pure-Python wheel purity checks, and `targets/pyodide` running the Phase 4 test suite inside Pyodide WebAssembly. |
| **Browser Playground Demo** | PR #5 (`3a03e8c`) | Single-file mobile-first HTML playground (`demo/chebfun_playground.html`, 382 KB) compiling MATLAB live in Pyodide WASM with 9 curated examples (*Chebfun Guide* Ch. 1–4 + *Exploring ODEs*), translated `@chebtech/cumsum.m`, `roots` (with recursive interval subdivision), `minandmax`, `chebop`, and singularity safeguards. |

All phases and the demo are documented in `doc/llm/20261215_*.md`, with Day 2 scoped in `IMPLEMENTATION_PLAN_DAY_02.md`.

---

## 2. Known Gaps & Day 2 Plan Coverage

| Known Gap | Impact Today | Addressed in `IMPLEMENTATION_PLAN_DAY_02.md`? |
|---|---|---|
| **No automated `@ClassName/` OOP lowering** | `Chebfun`, `chebtech2`, and `chebop` still rely on thin hand-written Python class shells around translated methods. | **Yes — Milestone 6** (automated `classdef` + folder-method lowering, inheritance, `varargin`/`varargout`, `subsref`/`subsasgn`, `chebpref`). |
| **Single-piece smooth 1D `Chebfun` only** | No piecewise splitting (`abs(x)`, `max(f, g)`), no periodic Fourier `trigtech`, no quasimatrices. | **Yes — Milestone 7** (`@trigtech`, `@classicfun`/`@bndfun`, `@chebfun` splitting & edge detection, quasimatrices, `aaa`/`bary`/`minimax`). |
| **No pole/singularity representation (`@singfun`)** | Functions with poles inside the domain (e.g., `tan(x)` on `[0, 10]`) now fail cleanly with a `ValueError` instead of hanging, rather than solving with poles. | **Yes — Milestone 8** (`@singfun`, `@deltafun`, `@unbndfun`). |
| **Linear-only lightweight `chebop`** | Cannot yet solve nonlinear BVPs, differential eigenvalue problems (`eigs`), coupled ODE systems, or stiff/chaotic IVPs. | **Yes — Milestone 8** (`@adchebfun`, `@treeVar` + `solve_ivp`, `@linop`, `@chebmatrix`, `@ultraS`/`@chebcolloc2`, full `@chebop`, benchmarked against *Exploring ODEs* Appendix B). |
| **Partial `matlab-runtime-numpy` stdlib** | Missing `sparse`/`spdiags`, `eig`/`eigs`, `lu`/`chol`, `cellfun`/`arrayfun`, special functions, and ODE solver bridges needed by wider Chebfun classes. | **Yes — Milestone 6**. |
| **JAX backend limited to fixed-degree kernels** | `jax_visitor.py` handles fixed-degree kernels and `chebfun-dsl` solves linear ODEs with `jax.grad`, but does not yet cover nonlinear BVPs or general Array-API/MLX portability. | **Partially — Milestone 9** (Array-API audit + nonlinear/eigenvalue `chebfun-dsl` on JAX; full MLX backend remains future work). |
| **2D / 3D / geometry Chebfun (`chebfun2`, `spherefun`, `diskfun`, `chebfun3`, `ballfun`)** | Not translated (~1,050 `.m` files). | **Explicitly deferred — Optional Milestone 10** (separate optional packages to keep 1D/Pyodide lean). |
| **No GitHub Actions CI workflow** | Automated checks (`ruff`, `mypy`, pure-Python `pytest`, Pyodide Node.js runner) run locally only. | **Not yet in Day 2 plan** — recommended quick addition (see Section 3 below). |
| **Single-file HTML bundle size growth** | Currently 382 KB (`lite`); embedding all of 1D Chebfun + `chebop` + `singfun` in one HTML file will grow the zip noticeably. | **Yes — Milestone 9** (`lite` vs. `full1d` modular profiles / lazy-loaded bundle). |

---

## 3. Human / AI Interaction Retrospective

### Plus (What Worked Well)
- **Clear, phased plan with hard exit criteria:** Having `IMPLEMENTATION_PLAN.md` up front with explicit architectural boundaries (immutable `vendor/chebfun`, mandatory IR lowering, automated `pytest` per phase) kept execution focused and prevented shortcuts.
- **Oracle-first verification:** Standing up the live MATLAB R2026a oracle in Phase 1 paid off throughout the day — every numerical kernel, `cumsum`, `roots`, `minandmax`, and `chebop` solve was validated against ground truth rather than intuition.
- **Disciplined git & documentation hygiene:** Switching to per-phase feature branches + PRs + concise `doc/llm/` summary notes made every milestone easy to review, revert, or resume later.
- **Fast human-in-the-loop browser feedback:** Your live testing in Chrome caught two genuinely subtle issues immediately:
  1. The Plotly `innerHTML = ""` + `Plotly.react` stale `_fullLayout` bug (plots not updating on code edits).
  2. `tan(x)` hitting poles on `[0, 10]` and triggering a degree-65,537 colleague-matrix blowup in `roots()`.
- **Decisive scoping & architecture instincts:** Choosing mobile-first CDN defaults for the demo, keeping Pyodide pure-Python compatibility (aligned with JAX/MLX), excluding GUI/plotting, and using *Exploring ODEs* Appendix B as a concrete Day 2 benchmark gave the project sharp direction.

### Delta (What We'd Change to Improve the Process)
- **Run a real headless browser smoke check before handoff:** Our Node.js Pyodide tests validated the Python/WASM engine thoroughly, but missed the browser-only Plotly DOM update bug because they didn't exercise the HTML UI. Running a quick `chrome-devtools` smoke check (boot → edit code → click Run → verify SVG updates → trigger error → recover) before reporting a UI feature "done" would catch this automatically.
- **Write adversarial / failure-path tests alongside happy-path tests:** All 9 curated demo examples were smooth and well-posed, so pole blowups (`tan(x)` on `[0, 10]`, `1 ./ x`) and `nargout=2` context leakage inside `minandmax()` only surfaced after interactive probing. Including negative tests (singularities, non-convergence, multi-output nesting, high-degree rootfinding) in the initial test pass will harden new features earlier.
- **Reset conversation context at natural milestone boundaries:** Completing Phases 1–5 plus the demo in a single long thread triggered context compaction. Starting a fresh session per major milestone (anchored on `IMPLEMENTATION_PLAN_DAY_02.md` and `doc/llm/` notes) keeps context crisp and avoids re-reading files.

### Any Other Suggestions
1. **Add a lightweight GitHub Actions CI workflow early on Day 2:** Run `ruff`, `mypy --strict`, non-MATLAB `pytest`, and the Node.js Pyodide verification on every PR automatically (while continuing to run `@pytest.mark.matlab` locally against MATLAB R2026a).
2. **Start Day 2 with `/grill-me` or `/plan` on Milestone 6:** Before mass-translating `@ClassName/` folders, spending 5 minutes aligning on the Python class-generation conventions (how `@ClassName/` files map to modules, how `subsref`/value-copy semantics work, and how the parity scoreboard stores results) will save refactoring across Milestones 7–8.
3. **Keep `demo/chebfun_playground.html` easy to share on mobile:** Adding a tiny `uv run python scripts/serve_demo.py` (binding `0.0.0.0` and printing the local LAN URL) or publishing a static copy via GitHub Pages makes testing on a phone effortless.
4. **Track Appendix B as a living scoreboard file:** Checking a simple markdown/JSON scoreboard (e.g., `doc/llm/appendix_b_scoreboard.md`) into the repo as Milestone 8 progresses will give immediate visibility into which Chebfun features unlock the biggest batches of ODE examples.
