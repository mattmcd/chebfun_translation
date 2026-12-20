# Implementation Plan — *Exploring ODEs* Full-Book Test Extraction, Compiler Hardening & Playground Parity

> **Approved decisions (2026-12-20):**
> 1. **Scope:** Tier 1 + Tier 2 (Chapters 1–11, 14–16, 19–21, Appendix B, plus `randnfun.m` for Ch. 12 and `plot3` for Ch. 13; track `followpath` Ch. 18 & `spin`/`@spinop` PDEs Ch. 22 as out-of-scope in the scoreboard).
> 2. **Copyright / Git Hygiene:** Option A — keep the extracted PDF corpus JSON in a gitignored local cache (`targets/chebfun/tests/exploring_odes/.book_corpus_local.json`), commit the Poppler extractor script, test runner, aggregate chapter scoreboard, and minimal synthetic regression tests.
> 3. **Playground Architecture:** Keep `< 600 KB` `lite` initial load + automatic lazy-load of `chebfun_full1d.zip` switching to full translated v5 `@chebfun`/`@chebop` on demand.
> 4. **Git Workflow:** Separate feature branches with commit, push, PR, and merge between chunks of work.

---

## Goal Description

Testing Chapter 2 snippets from *Exploring ODEs* directly in the live browser playground (`chebfun_playground.html`) exposed two distinct layers of issues:

1. **Playground `lite` vs `full1d` & Facade Divergence:**
   - [`targets/chebfun/src/chebfun_target/api.py`](../../targets/chebfun/src/chebfun_target/api.py) binds `chebfun(...)` to the lightweight Phase-4 single-piece [`Chebfun`](../../targets/chebfun/src/chebfun_target/chebfun.py) wrapper even when the full translated v5 stack (`@chebfun`, `@chebop`, 35 classes) is loaded. That wrapper hardcodes `'x'` in `_eval_string_expr` (breaking `chebfun('t', [0, 1])`) and lacks `round`, `sign`, `floor`, `ceil`, `heaviside`, `<`, `>`, and piecewise breakpoints—even though `targets/chebfun/src/chebfun_target/translated/chebfun/` already contains mechanically translated `round.py`, `sign.py`, `abs.py`, `lt.py`, `gt.py`, `le.py`, `ge.py`, `floor.py`, `ceil.py`, and `heaviside.py`.
   - [`targets/pyodide/demo/template.html`](../../targets/pyodide/demo/template.html) only lazy-loads `chebfun_full1d.zip` when a curated `[full1d]` dropdown example is selected—never when a user pastes or edits custom MATLAB code in the editor.
2. **Real Compiler, Runtime & Translated Chebfun Gaps Exposed by Book Chapters:**
   A diagnostic probe of all 7 Chapter 2 examples directly against the translated Chebfun v5 engine already revealed 3 concrete bugs:
   - `ch2_2` (`diff(y) - sin(t^2)*y`) and `ch2_3` (`diff(y) - sign(sin(t^2))*y`): `MatlabError: Dimension mismatch` (scalar/chebfun `^` / `*` inside `L.op`).
   - `ch2_5` (`g = sign(sin(t^2)); y = L\g`) and `ch2_6` (`g = 10*(abs((t+1)/2-round((t+1)/2))<.05); y = L\g`): exceeded 20s timeout (piecewise splitting or multi-breakpoint `solveivp`).
   - `ch2_7` (coffee intake: `16*(t > t0)*(t < t0+0.5)` + `L\intake`): constructed the piecewise chebfun cleanly, then hit `AttributeError: 'numpy.ndarray' object has no attribute 'x'` at `packages/matlab-runtime-numpy/src/matlab_runtime_numpy/stdlib.py:3039` inside `deval` during piecewise `ode113`.

### Feasibility of Poppler Extraction (Verified)
Poppler (`pdftohtml -xml -i`) extracts the entire 343-page PDF in `< 2s`. Because the book was typeset in LaTeX/InDesign with Computer Modern Typewriter fonts:
- **`CMTT10`** tags every displayed chapter code block across Chapters 1–22 + Appendix A (**364 blocks, 1,346 lines**, clean ASCII—verified verbatim on all 23 lines of Chapter 2).
- **`CMTT9`** (pages 317–336) tags all **100 Appendix B examples**.

---

## Phased PR Chunks

1. **PR 1 (`feat/exploring-odes-extractor`):** Save this plan, add `.book_corpus_local.json` to `.gitignore`, build `scripts/extract_exploring_odes_pdf.py` + `targets/chebfun/tests/exploring_odes/book_runner.py`, and generate the baseline chapter-by-chapter scoreboard (`doc/llm/exploring_odes_book_scoreboard.md`).
2. **PR 2 (`fix/exploring-odes-ch2-and-core-runtime`):** Fix Chapter 2 bugs (`mpower`/`mtimes` in `L.op`, piecewise `sign`/`round`/`lt`/`gt`/`abs` splitting & `solveivp` timeouts, piecewise `deval` struct handling, `techPref` warnings) and top Tier 1 runtime/compiler failure clusters across Chapters 1–11, 14–16, 19–21, and Appendix B; add minimal synthetic regression tests and update scoreboard.
3. **PR 3 (`feat/exploring-odes-tier2-and-hardening`):** Add `randnfun.m` (Ch. 12) to `chebfun_m8.yaml` and mechanically translate it, harden remaining Tier 1 & Tier 2 chapters (systems, periodic, complex plane, multiple nonlinear solutions, layers), run MATLAB R2026a oracle spot-checks, and update scoreboard.
4. **PR 4 (`feat/playground-full1d-autoupgrade-and-plotting`):** Fix `Chebfun` (`chebfun('t', ...)`, unary/relational ops + `Full1DRequiredError`), wire `chebfun_playground_runtime.py` to full translated v5 `@chebfun`/`@chebop` when `full1d` is loaded, add textbook plotting (`plot(u, v)` phase plane, piecewise `NaN` jump separation, complex `plot(z)`, `subplot`, `loglog`, `axis`, `quiver`, `plot3`), add automatic `full1d` lazy-load & retry in `template.html`, rebuild `< 600 KB` `demo/chebfun_playground.html` + `demo/chebfun_full1d.zip`, and add Pyodide WASM tests.

---

## Verification Plan

- **PDF Extraction & Scoreboard:**
  ```bash
  uv run python scripts/extract_exploring_odes_pdf.py --pdf "/Users/mattmcd/Downloads/Exploring ODEs.pdf"
  uv run python targets/chebfun/tests/exploring_odes/book_runner.py --all --engine v5
  uv run python targets/chebfun/tests/exploring_odes/book_runner.py --all --engine playground
  ```
- **Workspace Test Suite & Static Checks:**
  ```bash
  uv run pytest packages/matlab-ir packages/matlab-backends packages/matlab-runtime-numpy \
    packages/chebfun-dsl targets/chebfun/tests/test_translated_pure_python.py \
    targets/chebfun/tests/test_oop_and_adversarial.py \
    targets/chebfun/tests/exploring_odes/ targets/pyodide/tests -v
  uv run python targets/pyodide/scripts/build_demo_html.py --profile lite --max-lite-kb 600
  uv run ruff check packages/ targets/ scripts/
  uv run mypy packages/ targets/pyodide/
  ```
