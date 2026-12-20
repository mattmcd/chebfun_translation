# Project Summary — Chebfun MATLAB-to-Python Translation Toolchain

> An AI-assisted overview of the architecture, deliverables, parity results, and chronological engineering logs for this repository. For the motivation and tools overview, see [README.md](README.md); for the original project prompt, see [doc/INITIAL_PROMPT.md](doc/INITIAL_PROMPT.md).
>
> **Live Browser Playground (Pyodide WASM):** [https://mattmcd.github.io/chebfun_translation/](https://mattmcd.github.io/chebfun_translation/)

---

## 1. What Was Built

This monorepo implements an end-to-end **MATLAB → ANTLR4 → Typed IR → Python (NumPy / SciPy / JAX / Pyodide)** compiler and runtime, applied to the 1D numerical core of [Chebfun](https://www.chebfun.org) and verified against live MATLAB R2026a and in browser WebAssembly (Pyodide).

### Architecture & Workspace Packages

| Package / Target | Role | Key Capabilities |
|---|---|---|
| [`packages/matlab-antlr`](packages/matlab-antlr) | Lexer & Parser | Custom SLL-friendly ANTLR4 MATLAB grammar (initially inspired by `grammars-v4/matlab`, extended with full `classdef` OOP, attributes, `@Superclass` dispatch, anonymous handles, cell arrays, command syntax). **100% parse rate across all 3,435 `.m` files** in `vendor/chebfun`. |
| [`packages/matlab-ir`](packages/matlab-ir) | Typed IR & Analysis | Frozen AST/IR, directory-tree symbol table (`@ClassName/`, `+packages`, private helpers), `end`/`nargout`/copy-on-write tagging. |
| [`packages/matlab-backends`](packages/matlab-backends) | Code Generators | Declarative manifest-driven `@ClassName` emitter (`NumpyBackendVisitor`, `class_emitter.py`) + pure-functional `JaxBackendVisitor` & `jax_runtime.py`. |
| [`packages/matlab-runtime-numpy`](packages/matlab-runtime-numpy) | Pure-Python Runtime | MATLAB 2D-minimum column-major array semantics, OOP value/handle dispatch, 250+ stdlib shims (sparse/dense linalg, special functions, `ode*` -> `solve_ivp`), plus Python Array API 2023.12-compliant spectral kernels (`chebpts_xp`, `vals2coeffs_xp`, `coeffs2vals_xp`, `clenshaw_xp`, `diffmat_xp`, `ultraspherical_bvp_solve_xp`). |
| [`packages/matlab-oracle`](packages/matlab-oracle) | Oracle Harness | Live MATLAB R2026a Engine bridge for automated numerical parity verification. |
| [`packages/chebfun-dsl`](packages/chebfun-dsl) | External Math DSL | Declarative Python & YAML DSL for linear BVPs, nonlinear BVPs (`NonlinearODEProblem`), and differential eigenvalue problems (`EigenvalueProblem`) on both NumPy and JAX (`jax.jit` + `jax.grad` parameter sensitivities, including ultraspherical solves and exact biorthogonal Hellmann–Feynman eigenvalue gradients). |
| [`targets/chebfun`](targets/chebfun) | Translated 1D Chebfun | Mechanically translated **35 classes + 83 root functions** (`@chebtech*`, `@trigtech`, `@singfun`, `@deltafun`, `@chebfun`, `@adchebfun`, `@treeVar`, `@linop`, `@chebmatrix`, `@ultraS`, `@trigspec`, `@chebop`, `aaa`, `legpts`, `minimax`, etc.) + Pythonic facade (`chebfun_target`). |
| [`targets/pyodide`](targets/pyodide) & [`demo/`](demo) | Browser Playground | Modular Pyodide WASM playground: compact **`lite` HTML (`demo/chebfun_playground.html`, 501.8 KB < 600 KB)** + lazy-loadable **`full1d` overlay (`demo/chebfun_full1d.zip`, 871.6 KB)** with automatic `lite` → `full1d` upgrade on piecewise/IVP commands, responsive split-view layout (≥ 680 px), `Playground → Scratchpad`, and 16 curated *Chebfun Guide* and *Exploring ODEs* examples. |

---

## 2. Headline Verification Results

- **ANTLR4 Parse Rate:** **3,435 / 3,435 (100.0%)** of `vendor/chebfun/**/*.m` files parse cleanly.
- ***Exploring ODEs* Full-Book Corpus (Chapters 1–21 + Appendices A–B, 419 snippets extracted via Poppler XML):**
  - **319 / 388 (82.2%)** in-scope Tier 1 + Tier 2 passing with **0 compile errors** ([exploring_odes_book_scoreboard.md](doc/llm/exploring_odes_book_scoreboard.md)); **100%** across Chapters 01–05, 11, 15, 18 (in-scope), 20, 21, and Appendix A; **49 / 49 (100%)** for Chapters 01–05 through the Pyodide playground runtime & `PlotSession`.
- ***Exploring ODEs* Appendix B ("100 More Examples") Benchmark:**
  - **100 / 100 (100.0%)** passing against live **MATLAB R2026a** in pure Python ([appendix_b_scoreboard.md](doc/llm/appendix_b_scoreboard.md)).
  - **14 / 14 (100.0%)** representative subset across all 7 categories passing inside **Pyodide WebAssembly** (`max_err` `1.1e-16` to `3.2e-11`).
- **Native Chebfun Test Suites (`vendor/chebfun/tests/`):** **455 / 595 (76.5%)** passing across 19 translated test suites with **0 compile errors** ([parity_scoreboard.md](doc/llm/parity_scoreboard.md)).
- **Workspace Test Suite & Static Checks:** **90 / 90** `pytest` tests passing (IR, NumPy/JAX backends, Array-API portability, nonlinear/eigenvalue `chebfun-dsl` with `jax.grad`, Chebfun facade, *Exploring ODEs* book regressions & Appendix B, and Pyodide WASM) + **3 / 3** live MATLAB R2026a parity tests + **0 `ruff`** / **0 strict `mypy`** issues.

### Code Provenance: Authored vs. Mechanically Generated

Excluding the unmodified `vendor/chebfun` submodule (3,435 MATLAB `.m` files), lockfiles, built browser bundles (`demo/`), and generated Markdown/JSON reports, **77.7% of all code lines (and 79.5% of all Python LOC / 95.8% of `.py` files) are mechanically generated** from MATLAB `.m` sources or ANTLR4 `.g4` grammars with zero hand edits:

| Category | Provenance | Files | Lines | Share of Code |
|---|---|---:|---:|---:|
| Translated Chebfun library (`targets/chebfun/src/.../translated/`) | **Mechanically generated** (from MATLAB via our compiler) | 1,105 | 55,149 | **42.0%** |
| Translated Chebfun native tests (`targets/chebfun/tests/translated/`) | **Mechanically generated** (from MATLAB via our compiler) | 618 | 38,311 | **29.2%** |
| ANTLR4 parser & lexer (`packages/matlab-antlr/.../generated/`) | **Mechanically generated** (from `.g4` via ANTLR4) | 6 | 8,494 | **6.5%** |
| **Subtotal — Mechanically Generated Code** | **Compiler / ANTLR4 output** | **1,729** | **101,954** | **77.7%** |
| Compiler, runtime, DSL, facades & tooling (`packages/*/src`, `targets/*/src`, `scripts/`) | **AI-authored** (human-directed & reviewed) | 45 | 21,145 | 16.1% |
| Handwritten tests & Appendix B corpus (`packages/*/tests`, `targets/*/tests`) | **AI-authored** (human-directed & reviewed) | 31 | 5,112 | 3.9% |
| Non-Python code (`.g4` grammars, `template.html`, `.mjs` Pyodide runners, YAML manifests/DSL, `examples.json`, MATLAB oracle helpers, `pages.yml`) | **AI-authored** (human-directed & reviewed) | 14 | 3,066 | 2.3% |
| **Subtotal — Authored Code** | **AI-authored under human direction/review** | **90** | **29,323** | **22.3%** |
| **Total Source Code** | | **1,819** | **131,277** | **100.0%** |

*Human vs. AI authorship note:* Human contributions centered on the original prompt and [README.md](README.md) (80 lines), architectural & scoping decisions (e.g., `/plan` + `/grill-me`, Appendix B north-star benchmark, modular `lite`/`full1d` Pyodide split, licensing/attributions), live browser/mobile testing, and PR review across all 13 PRs; virtually all authored source code (~29.3K lines) and milestone documentation (~22 files, ~1.4K lines) were written by **Gemini 4 Neon (High)** inside JetBrains PyCharm / Air under human direction, while **~102K lines (77.7%)** were mechanically generated by the compiler and ANTLR4 toolchain.

---

## 3. Documentation Index

### Implementation Plans
| Document | Scope |
|---|---|
| [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) | Day 1 architecture & Phases 1–5 plan (oracle, ANTLR4 grammar, IR, NumPy vertical slice, JAX & external DSL) |
| [IMPLEMENTATION_PLAN_DAY_02.md](IMPLEMENTATION_PLAN_DAY_02.md) | Day 2–3 roadmap: Milestones 6–9 (OOP lowering, full 1D core, `@chebop` + Appendix B benchmark, modular Pyodide & Array-API portability) |
| [doc/llm/20261215_demo_01_pyodide_chebfun_demo_implementation_plan.md](doc/llm/20261215_demo_01_pyodide_chebfun_demo_implementation_plan.md) | Initial single-file mobile-first Pyodide playground design plan |
| [doc/llm/20261216_06_01_implementation_plan.md](doc/llm/20261216_06_01_implementation_plan.md) | Milestone 6 detailed OOP compiler & runtime stdlib implementation plan |
| [doc/llm/20261220_01_implementation_plan_exploring_odes.md](doc/llm/20261220_01_implementation_plan_exploring_odes.md) | *Exploring ODEs* full-book PDF snippet extraction, parity loop, and playground auto-`full1d` / plotting plan |

### Chronological Work & Milestone Summaries
| Date | Document | Milestone / Focus |
|---|---|---|
| 2026-12-15 | [doc/llm/20261215_01_phase_01_implementation.md](doc/llm/20261215_01_phase_01_implementation.md) | Phase 1 — Monorepo scaffolding & MATLAB R2026a oracle harness |
| 2026-12-15 | [doc/llm/20261215_02_phase_02_implementation.md](doc/llm/20261215_02_phase_02_implementation.md) | Phase 2 — ANTLR4 MATLAB grammar (100% parse rate across 3,435 files) |
| 2026-12-15 | [doc/llm/20261215_03_phase_03_implementation.md](doc/llm/20261215_03_phase_03_implementation.md) | Phase 3 — Typed IR, symbol resolution, and NumPy runtime/backend |
| 2026-12-15 | [doc/llm/20261215_04_phase_04_implementation.md](doc/llm/20261215_04_phase_04_implementation.md) | Phase 4 — 1D smooth Chebfun vertical slice & Pyodide wheel verification |
| 2026-12-15 | [doc/llm/20261215_05_phase_05_implementation.md](doc/llm/20261215_05_phase_05_implementation.md) | Phase 5 — JAX backend (`jax.grad`) & declarative `chebfun-dsl` |
| 2026-12-15 | [doc/llm/20261215_demo_02_pyodide_chebfun_demo_implementation.md](doc/llm/20261215_demo_02_pyodide_chebfun_demo_implementation.md) | Initial Pyodide HTML playground implementation |
| 2026-12-15 | [doc/llm/20261215_work_summary.md](doc/llm/20261215_work_summary.md) | **Day 1 Consolidated Work Summary** (Phases 1–5 + initial browser demo) |
| 2026-12-16 | [doc/llm/20261216_06_02_milestone_6_implementation.md](doc/llm/20261216_06_02_milestone_6_implementation.md) | Milestone 6 — `@ClassName` OOP compiler lowering, runtime stdlib & parity scoreboard |
| 2026-12-16 | [doc/llm/20261216_07_01_milestone_7_implementation.md](doc/llm/20261216_07_01_milestone_7_implementation.md) | Milestone 7 — Full 1D core (`@trigtech`, `@chebfun` splitting, quasimatrices, `aaa`) |
| 2026-12-16 | [doc/llm/20261216_07_02_milestone_7_5_runtime_hardening.md](doc/llm/20261216_07_02_milestone_7_5_runtime_hardening.md) | Milestone 7.5 — Runtime & compiler hardening across native test suites |
| 2026-12-16 | [doc/llm/20261216_work_summary.md](doc/llm/20261216_work_summary.md) | **Day 2 Consolidated Work Summary** (Milestones 6–7.5) |
| 2026-12-17 | [doc/llm/20261217_01_milestone8_summary.md](doc/llm/20261217_01_milestone8_summary.md) | **Milestone 8 Summary** — `@chebop`, `@ultraS`, `@adchebfun`, `@treeVar`, `@singfun`/`@deltafun`, 100/100 Appendix B parity |
| 2026-12-17 | [doc/llm/20261217_02_compiler_timeline_summary.md](doc/llm/20261217_02_compiler_timeline_summary.md) | **Compiler Change Timeline Analysis** — cross-session audit of compiler/runtime edits linked to Chebfun source & authors |
| 2026-12-17 | [doc/llm/20261217_03_milestone9_summary.md](doc/llm/20261217_03_milestone9_summary.md) | **Milestone 9 Summary** — Modular `lite`/`full1d` Pyodide bundles, Array-API spectral kernels, nonlinear/eigenvalue JAX DSL |
| 2026-12-17 | [doc/llm/20261217_work_summary.md](doc/llm/20261217_work_summary.md) | **Day 3 Consolidated Work Summary** (Milestones 8–9, Compiler Timeline, Public Release Prep & GitHub Pages Deployment) |
| 2026-12-20 | [doc/llm/20261220_work_summary.md](doc/llm/20261220_work_summary.md) | **Day 4 Consolidated Work Summary** (README/Mobile UX, *Exploring ODEs* 419-Snippet Full-Book Corpus & 82.2% Parity, Auto-`full1d` Playground, Split-View & Scratchpad) |

### Parity Scoreboards & Compiler Timeline Artifacts
| Artifact | Description |
|---|---|
| [doc/llm/exploring_odes_book_scoreboard.md](doc/llm/exploring_odes_book_scoreboard.md) | Full-book *Exploring ODEs* aggregate chapter pass-rate scoreboard (**319/388 = 82.2%**, 0 compile errors; generated by `book_runner.py` without copyrighted excerpts) |
| [doc/llm/appendix_b_scoreboard.md](doc/llm/appendix_b_scoreboard.md) ([JSON](doc/llm/appendix_b_scoreboard.json)) | Full 100-example *Exploring ODEs* Appendix B numerical parity report against live MATLAB R2026a (**100/100**) |
| [doc/llm/parity_scoreboard.md](doc/llm/parity_scoreboard.md) ([JSON](doc/llm/parity_scoreboard.json)) | Per-suite pass rates and error categorization across 19 translated native Chebfun test suites (**455/595**) |
| [doc/llm/compiler_change_timeline.md](doc/llm/compiler_change_timeline.md) ([JSON](doc/llm/compiler_change_timeline.json)) | Full chronological audit of **395 compiler/runtime edits across 5 sessions (14 commits)** mapped to triggering `vendor/chebfun/**/*.m` files and git authors (0 parser edits since Day 1; 0 IR edits on Day 4; generated by [`scripts/extract_compiler_timeline.py`](scripts/extract_compiler_timeline.py)) |

---

## 4. Quickstart

Try it immediately in the browser at [https://mattmcd.github.io/chebfun_translation/](https://mattmcd.github.io/chebfun_translation/) (deployed via [`.github/workflows/pages.yml`](.github/workflows/pages.yml)), or run locally:

```bash
# 1. Serve and open the browser playground locally (supports lazy-loading chebfun_full1d.zip)
python3 -m http.server 8000 --directory demo
# Open http://localhost:8000/chebfun_playground.html

# 2. Run the pure-Python + JAX + Pyodide WASM test suite
uv run pytest packages/matlab-ir packages/matlab-backends packages/matlab-runtime-numpy \
  packages/chebfun-dsl targets/chebfun/tests/test_translated_pure_python.py \
  targets/chebfun/tests/test_oop_and_adversarial.py \
  targets/chebfun/tests/exploring_odes/test_appendix_b.py targets/pyodide/tests

# 3. Rebuild modular Pyodide bundles (lite < 600 KB + full1d overlay zip)
uv run python targets/pyodide/scripts/build_demo_html.py --profile lite
```

---

## 5. Consolidated Plus / Delta Retrospective (Days 1–3)

Synthesized from the daily work summaries ([Day 1](doc/llm/20261215_work_summary.md), [Day 2](doc/llm/20261216_work_summary.md), [Day 3](doc/llm/20261217_work_summary.md)) and Day 3 milestones ([Milestone 8](doc/llm/20261217_01_milestone8_summary.md), [Compiler Timeline](doc/llm/20261217_02_compiler_timeline_summary.md), [Milestone 9](doc/llm/20261217_03_milestone9_summary.md)):

### Plus (What Worked Well)
- **Phased planning with hard exit criteria & early architecture alignment:** Starting from explicit plans (`IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_PLAN_DAY_02.md`) and using `/plan` + `/grill-me` before Milestone 6 kept the layered architecture (`ANTLR4 -> IR -> translated.* -> thin cb.* facade -> Pyodide/JAX`) clean and prevented rework across Milestones 6–9.
- **Oracle-first verification & concrete benchmarks:** Wiring live MATLAB R2026a (`matlabengine`) in Phase 1 and adopting *Exploring ODEs* Appendix B ("100 More Examples") as a north-star benchmark grounded every milestone in numerical truth (**100/100** live MATLAB parity; **14/14** in Pyodide WASM).
- **Front-loaded grammar completeness paid massive dividends:** Pushing `matlab-antlr` to **100% parse coverage across all 3,435 Chebfun `.m` files on Day 1** meant **zero parser or lexer edits** were needed across Milestones 6–9 while translating 35 classes, 83 root functions, and 595 test suites; marginal compiler/runtime churn dropped **3.6x** from Day 2 (196 edits) to Day 3 (55 edits).
- **Systematic hardening & audits beat one-off fixes:** Pausing for Milestone 7.5 before Milestone 8 (eliminating 83 runtime errors and jumping native suite parity from 56.5% -> 74.7%) and running static/introspection audits (overlapping method dispatch, `InferiorClasses` precedence, strict `mypy`, Array-API strict namespace tests) caught entire classes of bugs in minutes.
- **Fast human-in-the-loop testing & disciplined git hygiene:** Interactive browser testing caught subtle UI and numerical edge cases early (Plotly stale `_fullLayout`, `tan(x)` pole blowup), while per-milestone feature branches, PRs, and `doc/llm/` summaries made resuming across sessions and auditing the full compiler timeline effortless.

### Delta (Lessons Learned & Opportunities to Improve)
- **Add real headless-browser UI smoke checks alongside Node.js Pyodide tests:** Node.js Pyodide runners verified the Python/WASM numerical engine thoroughly (and caught real WASM32 `int32` indexing issues!), but missed browser-only DOM/Plotly update bugs. Adding a quick headless-browser smoke test (boot -> edit -> run -> check SVG/DOM -> error -> recover) catches UI regressions automatically.
- **Pair happy-path tests with adversarial & failure-path tests up front:** Pole blowups, nested `nargout` leakage (`[V, D] = eigs(...)` calling `chebpts`), `int64 -> int32` WASM32 casts, and Python submodule-shadowing of lazy `__getattr__` package exports all surfaced only when probed outside the happy path.
- **Keep inner feedback loops fast & isolated from stale imports:** Parallelizing `run_parity_scoreboard.py` (`--workers`) on Day 3 resolved Day 2's 15-minute sequential bottleneck, and isolating manifest re-translation from test execution avoids `sys.modules` caching surprises.
- **Keep session contexts compact at milestone boundaries:** Starting fresh sessions or using `/compact` between milestones kept context crisp and avoided re-reading files.
- **Remaining optional engineering items:** Adding a GitHub Actions CI workflow (`ruff`, strict `mypy`, pure-Python `pytest`, and Node.js Pyodide tests on every PR), publishing the `demo/` playground via GitHub Pages, tightening remaining native Chebfun edge cases (e.g., 2D/3D optional Milestone 10: `@chebfun2`, `@spherefun`, `@chebfun3`), and adding an MLX backend on top of the Array-API kernel boundary.

---

## 6. License, Attribution & Disclaimers

- **This repository:** 3-Clause BSD License — see [LICENSE](LICENSE).
- **Chebfun & Third-Party Notices:** Translated Chebfun files under `targets/chebfun/src/chebfun_target/translated/` are derived from `vendor/chebfun/` under the Chebfun 3-Clause BSD License (`Copyright (c) 2017, The Chancellor, Masters and Scholars of the University of Oxford, and the Chebfun Developers`). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [`vendor/chebfun/LICENSE.txt`](vendor/chebfun/LICENSE.txt) for full license terms, ANTLR4 grammar attribution notes, and runtime dependencies.
- **Trademarks & Non-Affiliation:** MATLAB is a registered trademark of The MathWorks, Inc. This project has no current association with The MathWorks, Inc. or the University of Oxford and is not endorsed by or affiliated with either entity.
