# Day 4 Work Summary & Retrospective (2026-12-18 – 2026-12-20)

## 1. Overview of What We Built

Across six pull requests (`#14`–`#19`) on `https://github.com/mattmcd/chebfun_translation`, we sharpened the project's intermediate-DSL narrative and mobile first-load UX, extracted and tested all 419 MATLAB/Chebfun snippets from *Exploring ODEs* (Trefethen, Birkisson & Driscoll), drove full-book `v5` parity from **40.2% → 82.2%** with **0 compile errors**, and upgraded the Pyodide WebAssembly browser playground with seamless automatic `lite` → `full1d` upgrading, textbook plotting, Chrome split-view responsiveness, and a `Playground → Scratchpad` mode:

| Workstream / PR | Commit / Merge | Key Deliverable |
|---|---|---|
| **Demo Motivation, README Tools & Mobile UX** | PR #14 (`823f9f0`) | Added a **Tools Created** overview with Mermaid architecture diagrams to `README.md`, moved the original project prompt to `doc/INITIAL_PROMPT.md`, and updated `targets/pyodide/demo/template.html` so mobile opens on the **About** tab with a live-booting CTA (`View Live Plot ▶`), reordered tabs (`About | Plot | Code | Python | Console`), and a one-tap **Try YAML Math DSL** button. |
| ***Exploring ODEs* PDF Extractor & Baseline Scoreboard** | PR #15 (`d98ccf0`) | Added `doc/llm/20261220_01_implementation_plan_exploring_odes.md`, Poppler XML extractor `scripts/extract_exploring_odes_pdf.py` (**419 runnable snippets**: 344 Tier 1, 44 Tier 2, 31 Tier 3; **100/100** Appendix B), parallel runner `targets/chebfun/tests/exploring_odes/book_runner.py` (`--engine v5\|playground`), copyright-clean gitignored local cache (`.book_corpus_local.json`), and baseline `doc/llm/exploring_odes_book_scoreboard.md` (**156 / 388 = 40.2%**). |
| **Core Runtime, `vectorizeOp` & Piecewise IVP Parity** | PR #16 (`c5863c1`) | Fixed `chebop.vectorizeOp` via bytecode `co_names` rewriting in `stdlib.py` (resolving **154** `DimensionMismatch`/`ADCHEBFUN` failures), unwrapped `MatlabStruct`/`MatlabObject` in `arrayfun`, fixed `_CellList` preservation & `ml_cell_get`, added 1-ULP inward piecewise endpoint evaluation + `options.Events` (`N.maxnorm`) + complex `y0` to `_run_ode_ivp`, bytecode-compiled `inline()`, fast-pathed scalar Clenshaw `feval` & `ml_array`, filtered echoed MATLAB command output in the extractor, and added synthetic regression suite `test_book_regressions.py`. Full-book pass rate jumped to **310 / 388 (79.9%)**. |
| **Tier 2 Hardening (`linopAdjoint`, `maxnorm` `join`, `quantumstates`)** | PR #17 (`78efcfb`) | Added `*ml.ml_as_csl(...)` multi-index cell expansion (`c{k, :}`) and `eval(['var = ' ...])` / `eval(['obj.f = ' ...])` local rebinding (`CharLiteral`/`StringLiteral`) in `numpy_visitor.py`, added `ishold`/`drawnow` to `_ZERO_ARG_BUILTINS` + headless plotting stubs, filtered exact `t == t0` event hits in `_run_ode_ivp`, and mechanically re-emitted affected translated files. Full-book pass rate reached **319 / 388 (82.2%)** with **0 compile errors**. |
| **Playground Auto-`full1d` Upgrade, Textbook Plotting & Bundle Compaction** | PR #18 (`c440bfa`) | Wired automatic `lite` → `full1d` detection & one-shot retry in `chebfun_playground_runtime.py` and `template.html`, added free-variable support (`chebfun('t', [0 1])`) + `Full1DRequiredError` guards in `chebfun.py`, added textbook `PlotSession` features (`null`-separated piecewise jump breaks, strict JSON `allow_nan=False`, phase-plane `plot(u, v)`, `arrowplot`, `plot3`, `quiver`, `fill`, `subplot`, `loglog`, `semilogx`, `axis`, `ishold`), fixed `ml_set(empty, matlab_obj, 1)` singleton unwrapping in `array.py`, and added lossless tokenize-based Python comment stripping + CSS compaction in `build_demo_html.py` (**598.4 KB → 500.1 KB**). Chapters 1–5 reached **49 / 49 (100%)** through the playground runtime. |
| **Split-View Layout, Scratchpad, Timeline & Day 4 Summary** | PR #19 (current) | Lowered two-pane desktop layout breakpoint from `900px` → `680px` (with compact `680–959px` split-view rules) so Chrome default 50/50 split view opens directly in side-by-side Code + Plot mode alongside *Exploring ODEs*, added a **Playground → Scratchpad** entry in `examples.json`, added a **Side-by-Side with *Exploring ODEs*** guide linking to Prof. Trefethen's online PDF in `About`, regenerated `doc/llm/compiler_change_timeline.{md,json}`, and updated `SUMMARY.md`. |

---

## 2. Verification & Benchmark Snapshot (End of Day 4)

| Check / Benchmark | Result | Notes |
|---|---|---|
| **ANTLR4 Parse Coverage (`vendor/chebfun`)** | **3,435 / 3,435 (100.0%)** | Still **0 parser edits** since Day 1 (`b649dfb9`) |
| ***Exploring ODEs* Full Book (Tier 1 + Tier 2, `engine=v5`)** | **319 / 388 (82.2%)** | **0 compile errors**; 100% on Ch. 01–05, 11, 15, 18 (in-scope), 20, 21, App A (`doc/llm/exploring_odes_book_scoreboard.md`) |
| ***Exploring ODEs* Chapters 1–5 (`engine=playground`)** | **49 / 49 (100.0%)** | Executed end-to-end through `chebfun_playground_runtime.run_matlab` + `PlotSession` |
| ***Exploring ODEs* Appendix B (Live MATLAB R2026a / Pyodide WASM)** | **100 / 100** / **14 / 14** | Full MATLAB parity + 7-category WASM verification |
| **Workspace `pytest` Suite** | **90 / 90 passed** | IR, NumPy/JAX backends, Array-API, `chebfun-dsl`, Chebfun facade, `test_book_regressions.py`, Appendix B, and Pyodide WASM |
| **Static Checks (`ruff`, `mypy`)** | **0 issues** | Clean across `packages/`, `targets/`, and `scripts/` |
| **Browser Playground Bundles** | **501.8 KB** (`lite`) + **871.6 KB** (`chebfun_full1d.zip`) | 98 KB below the 600 KB `lite` budget; 17 dropdown entries (including `Playground → Scratchpad`) |
| **Cross-Session Compiler Timeline (Regenerated)** | **5 sessions, 1,466 turns, 395 edits, 14 commits** | Day 4 needed only **29 edits** (**0 parser, 0 IR**, 6 codegen, 23 runtime) across 419 textbook snippets |

---

## 3. Compiler Stability Signal (Days 1–4)

Regenerating `doc/llm/compiler_change_timeline.{md,json}` via `scripts/extract_compiler_timeline.py --include-runtime` shows clear convergence of the layered compiler stack:

| Session / Day | Scope Breakdown (`parser / ir / codegen / runtime`) | Total Compiler/Runtime Edits |
|---|---|---:|
| Day 1 (`b649dfb9`, Dec 15) | `29 / 28 / 21 / 19` | 97 |
| Day 2 (`de5faa03`, Dec 16) | `0 / 15 / 64 / 117` | 196 |
| Day 3 (`6c48a37f`, Dec 17) | `0 / 6 / 24 / 43` | 73 |
| Day 4 (`6671dcb2`, Dec 18–20) | **`0 / 0 / 6 / 23`** | **29** |
| **Cumulative (5 sessions)** | **`29 / 49 / 115 / 202`** | **395** |

Stress-testing the toolchain against an entire 343-page textbook (419 unseen MATLAB snippets) required **zero grammar edits and zero IR edits**—all fixes landed cleanly in codegen (6 edits) and the NumPy runtime (23 edits).

---

## 4. Day 4 Human / AI Interaction Retrospective

### Plus (What Worked Well)
- **Live user textbook testing exposed real browser gaps fast:** Pasting a single Chapter 2 snippet (`g = 10*(abs((t+1)/2-round((t+1)/2))<.05); y = L\g; plot(y)`) immediately exposed both `lite` vs `full1d` dispatch gaps and `chebop.vectorizeOp`, motivating a systematic full-book corpus that lifted 154+ snippets at once.
- **Poppler XML extraction with copyright hygiene:** Using `pdftohtml -xml -i` cleanly separated `CMTT10`/`CMTT9` code blocks from prose while keeping extracted textbook snippets strictly gitignored (`.book_corpus_local.json`), committing only the extractor, aggregate scoreboard, and original synthetic regressions.
- **Strict JSON (`allow_nan=False`) & Pyodide WASM custom checks:** Catching Python `float("nan")` vs JSON `null` jump breaks and `ml_set(empty, obj, 1)` singleton wrapping before release prevented silent browser failures when plotting discontinuous textbook ODEs.
- **Lossless tokenize-based comment stripping in `build_demo_html.py`:** Shrank `demo/chebfun_playground.html` by ~100 KB (**605.4 KB → 500.1 KB**) while leaving source files untouched and preserving exact Python semantics.
- **Visual split-view screenshot feedback:** Inspecting Chrome's default 50/50 split view alongside *Exploring ODEs* pinpointed the `900px` CSS breakpoint immediately and enabled a clean programmatic fix (`680px` compact split-view layout) plus `Playground → Scratchpad`.

### Delta (Opportunities for Future Work)
- **Remaining 48 timeouts in Chapters 13, 16, 19 & Appendix B:** Most remaining in-scope failures are not errors but 15s timeouts on chaotic/stiff long-time IVPs or nested multi-branch continuation sweeps; profiling `ode113`/`DOP853` step overhead and translated `chebop` Newton loops could push full-book parity above 90%.
- **Interactive state persistence in Scratchpad:** Currently each `Run` executes in a fresh workspace (matching standalone MATLAB scripts). Adding an optional "Keep Workspace / REPL" toggle or multi-snippet session mode would let users paste sequential follow-up snippets from *Exploring ODEs* (such as `L.op = ...; y = L\0;` reusing `L` from the previous paragraph) without re-pasting setup lines.
