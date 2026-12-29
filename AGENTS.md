# Chebfun Translation — Repository Rules & Invariants

These invariants apply across the entire `chebfun-translation` monorepo. They encode hard-won architectural, numerical, and Pyodide/JAX portability boundaries verified across Days 1–4.

## 1. Source-of-Truth & Immutability Boundaries

- **Never modify `vendor/chebfun`.** It is the immutable upstream MATLAB reference submodule.
- **Never hand-edit mechanically generated code:**
  - `targets/chebfun/src/chebfun_target/translated/`
  - `targets/chebfun/tests/translated/`
  - `targets/chebfun-nd/src/chebfun_nd/translated/`
  - `targets/chebfun-nd/tests/translated/`
  - `packages/matlab-antlr/src/matlab_antlr/generated/`
  Fix the compiler (`matlab-ir`, `matlab-backends`), runtime (`matlab-runtime-numpy`), or manifest (`packages/matlab-backends/manifests/`) and re-generate instead.
- **Keep `packages/matlab-runtime-numpy`, `targets/chebfun`, and `targets/chebfun-nd` 100% pure Python** (NumPy + SciPy only; no C/Rust extensions) so Pyodide WebAssembly wheels stay valid.
- **Copyright hygiene:** Never commit extracted copyrighted textbook snippets (`.book_corpus_local.json` and `*.book_corpus_local.json` are gitignored). Commit only extractors, aggregate scoreboards, and original synthetic regressions.
- **License hygiene:** Keep `LICENSE` (plain filename, BSD-3-Clause) separate from `THIRD_PARTY_NOTICES.md` for clean license detection.

## 2. Compiler & Runtime Invariants

- **Grammar is complete (3,435 / 3,435 Chebfun `.m` files, 0 edits since Day 1).** Investigate `packages/matlab-backends` (`numpy_visitor.py`, `class_emitter.py`) and `packages/matlab-runtime-numpy` before considering changes to `matlab-antlr` or `matlab-ir`.
- **Prevent Python submodule shadowing on lazy package exports:** When a package exposes classes sharing names with child subpackages (e.g., `chebfun_target.translated.chebop` class vs. `translated/chebop/` subpackage), importing any nested submodule (`translated.chebop._class`) binds the module onto the parent namespace and shadows `__getattr__`. Bind installed classes eagerly via `refresh_exports()` (including immediately after lazy-loading the `full1d` overlay).
- **Isolate `nargout` inside internal helpers:** Helpers called during multi-output operations (e.g., `chebpts(n)` inside `[V, D] = eigs(...)` or `minandmax`) must wrap single-output calls in `with ml.nargout_context(1):` so `nargout > 1` cannot leak into nested calls.
- **Preserve MATLAB cell lists (`list` / `_CellList`):** Do not coerce cell arrays to `np.ndarray(dtype=object)` in `reshape`, `fliplr`, `flipud`, `flip`, `ml_cell_get`, or `ml_set`, and keep callable elements intact.
- **Check live MATLAB R2026a before assuming a translation bug:** When a numerical discrepancy or solver failure is reported, verify whether upstream `vendor/chebfun` fails identically in MATLAB R2026a (`MatlabOracleSession`) before modifying the compiler or runtime.

## 3. Pyodide WASM32 & Browser Playground Contracts

- **Use `int32` index arrays in shared/Array-API kernels:** Never pass `int64` index arrays to `np.take` or NumPy indexing in `array_api_compat.py` or runtime kernels — 32-bit Pyodide WASM raises `TypeError: Cannot cast array data from dtype('int64') to dtype('int32')`.
- **No top-level `multiprocessing` imports in WASM-imported modules:** Lazy-import `ProcessPoolExecutor` / `multiprocessing` only inside `workers > 1` branches.
- **Fail closed in `lite` — never return unconverged/unsupported guesses:** `lite` fallback paths (`Chebop.solve`, `chebfun` piecewise/discontinuous operations, etc.) must raise `Full1DRequiredError` on IVPs/FVPs, coupled systems, singular solves, non-finite iterates, or failure to converge so the playground auto-upgrades to `full1d` cleanly. Keep `playground_scratchpad` set to `"profile": "full1d"`.
- **Strict JSON plotting & Plotly DOM updates:** Emit JSON `null` (never `float("nan")`, serialize with `allow_nan=False`) for piecewise jump breaks in `PlotSession`. Never wipe a Plotly container with `innerHTML = ""` before calling `Plotly.react` (causes stale `_fullLayout` updates).
- **Bundle size budget:** Keep `demo/chebfun_playground.html` strictly `< 600 KB` (`build_demo_html.py --profile lite`).

## 4. JAX & Python Array API Invariants

- **Enable `jax_enable_x64` at every JAX entry point:** Never rely on `jax_runtime.py` being imported first; call `jax.config.update("jax_enable_x64", True)` (e.g., `_ensure_jax_x64()`) in every JAX solver/DSL entry point before constructing arrays.
- **Keep `array_api_compat.py` SciPy-free and Array API 2023.12-compliant:** Verify changes against `_make_strict_array_api_ns()` in `packages/matlab-runtime-numpy/tests/test_array_api_kernels.py`.

## 5. Documentation & PR Hygiene

- **Chronological `doc/llm/` naming:** Same-day milestone/design logs use `doc/llm/YYYYMMDD_NN_<topic>.md`; consolidated daily summaries use `doc/llm/YYYYMMDD_work_summary.md`. Regenerate the compiler timeline with `uv run python scripts/extract_compiler_timeline.py --include-runtime`.
- **PR descriptions:** Write PR bodies to a temporary/scratch file and pass `gh pr create --body-file <file>` to avoid zsh backtick command substitution.
- **Adversarial tests alongside happy-path tests:** Pair new numerical or runtime features with negative/edge tests (singularities/poles, non-convergence, nested `nargout > 1`, piecewise jumps, WASM32 indexing).

## 6. Session & Token Efficiency

- **Scope one sub-milestone per session:** Start each milestone or sub-milestone (e.g., M10.2, M10.3, M10.4) in a fresh session so the prompt prefix starts clean.
- **Compact at phase boundaries:** Recommend or run `/compact` at natural mid-milestone checkpoints (e.g., after adding runtime shims and completing initial manifest translation, before starting the parity triage loop) to keep per-turn cache-read tokens bounded.
- **Batch reads, edits, and diagnostics:** Group independent reads/edits in parallel and inspect multiple failing tests in a single diagnostic command rather than iterating one failure per turn.
- **Keep inner verification loops targeted:** Use single-test repros or `--suites` / `--filter` during debug loops, reserving full parity scoreboards and full workspace quality gates for milestone sign-off. Only re-translate upstream manifests (`chebfun_m8.yaml`) when shared compiler codegen or `external_symbols` actually changed.
