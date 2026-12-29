# Project Summary — Chebfun MATLAB-to-Python Translation Toolchain

> An AI-assisted overview of the architecture, deliverables, parity results, and chronological engineering logs for this repository. For the motivation and tools overview, see [README.md](README.md); for the original project prompt, see [doc/INITIAL_PROMPT.md](doc/INITIAL_PROMPT.md); for component versioning, see [doc/VERSIONING.md](doc/VERSIONING.md).
>
> **Live Browser Playgrounds (Pyodide WASM):**
> - **1D Chebfun & *Exploring ODEs*:** [https://mattmcd.github.io/chebfun_translation/](https://mattmcd.github.io/chebfun_translation/)
> - **2D / 3D / Sphere / Ball & Spin PDEs (WebGL):** [https://mattmcd.github.io/chebfun_translation/nd.html](https://mattmcd.github.io/chebfun_translation/nd.html)

---

## 1. What Was Built

This monorepo implements an end-to-end **MATLAB → ANTLR4 → Typed IR → Python (NumPy / SciPy / JAX / Pyodide)** compiler and runtime, applied to both the **1D** and **2D/3D/Sphere/Disk/Ball/Spin PDE** numerical cores of [Chebfun](https://www.chebfun.org), independently versioned via SemVer 2.0.0 (`scripts/check_versions.py`), and verified against live **MATLAB R2026a** and in browser WebAssembly (**Pyodide**).

### Architecture & Workspace Packages

| Package / Target | SemVer | Role | Key Capabilities |
|---|---:|---|---|
| [`packages/matlab-antlr`](packages/matlab-antlr) | `1.0.0` | Lexer & Parser | Custom SLL-friendly ANTLR4 MATLAB grammar (initially inspired by `grammars-v4/matlab`, extended with full `classdef` OOP, attributes, `@Superclass` dispatch, anonymous handles, cell arrays, command syntax). **100% parse rate across all 3,435 `.m` files** in `vendor/chebfun` (**0 grammar edits since Day 1**). |
| [`packages/matlab-ir`](packages/matlab-ir) | `0.9.0` | Typed IR & Analysis | Frozen AST/IR, directory-tree symbol table (`@ClassName/`, `+packages`, private helpers), `end`/`nargout`/copy-on-write tagging, exact anonymous-function source spans. |
| [`packages/matlab-backends`](packages/matlab-backends) | `0.11.0` | Code Generators | Declarative manifest-driven `@ClassName` emitter (`NumpyBackendVisitor`, `class_emitter.py`) with cross-package `extends` inheritance, `Dependent` properties, `ml.ml_anon` source capture, + pure-functional `JaxBackendVisitor` & `jax_runtime.py`. |
| [`packages/matlab-runtime-numpy`](packages/matlab-runtime-numpy) | `0.13.0` | Pure-Python Runtime | MATLAB 2D-minimum & left-aligned N-D array semantics, OOP value/handle/`builtin()` dispatch, 300+ stdlib shims (dense/sparse linalg, `qz`/`ordqz`/`lyap`/`dlyap`, `fft2`/`fftn`/`pagemtimes`, overflow-safe `legendre`, Marching Squares `contourc`, `ode*` → `solve_ivp`, sparse-preserving `lu`/`kron`/`diag`/`round`), plus Python Array API 2023.12-compliant spectral kernels (`chebpts_xp`, `vals2coeffs_xp`, `coeffs2vals_xp`, `clenshaw_xp`, `diffmat_xp`, `ultraspherical_bvp_solve_xp`). |
| [`packages/matlab-oracle`](packages/matlab-oracle) | `0.9.0` | Oracle Harness | Live MATLAB R2026a Engine bridge for automated numerical parity verification across 1D, 2D, 3D, spherical/disk/ball, and `@spin*` PDE suites. |
| [`packages/chebfun-dsl`](packages/chebfun-dsl) | `0.9.0` | External Math DSL | Declarative Python & YAML DSL for linear BVPs, nonlinear BVPs (`NonlinearODEProblem`), and differential eigenvalue problems (`EigenvalueProblem`) on both NumPy and JAX (`jax.jit` + `jax.grad` parameter sensitivities, including ultraspherical solves and exact biorthogonal Hellmann–Feynman eigenvalue gradients). |
| [`targets/chebfun`](targets/chebfun) | `0.9.0` | Translated 1D Chebfun | Mechanically translated **35 classes + 83 root functions** (`@chebtech*`, `@trigtech`, `@singfun`, `@deltafun`, `@chebfun`, `@adchebfun`, `@treeVar`, `@linop`, `@chebmatrix`, `@ultraS`, `@trigspec`, `@chebop`, `aaa`, `legpts`, `minimax`, etc.) + Pythonic facade (`chebfun_target`). |
| [`targets/chebfun-nd`](targets/chebfun-nd) | `0.5.0` | Translated N-D & Spin | Mechanically translated **27 classes + 14 root functions** (`@separableApprox`, `@chebfun2`, `@chebfun2v`, `@adchebfun2`, `@chebop2`, `@spherefun*`, `@diskfun*`, `@chebfun3*`, `@ballfun*`, 13 `@spin*`/`@expinteg`/`@imex` PDE solvers, `spin`, `spin2`, `spin3`, `spinsphere`, `spincomp`, `+cheb` shim) inheriting from `chebfun-target`. |
| [`targets/pyodide`](targets/pyodide) & [`demo/`](demo) | `0.10.0` | Browser Playgrounds | Two modular Pyodide WASM playgrounds with `1D ↔ 2D/3D` header switcher and dynamic **Mounted Component Versions** table:<br>• **1D Playground (`demo/chebfun_playground.html`, 542.5 KB < 600 KB)** + lazy `demo/chebfun_full1d.zip` (**873.1 KB**), auto-`full1d` upgrade, split-view layout (≥ 680 px), `Scratchpad`, 17 examples.<br>• **2D/3D WebGL Playground (`demo/chebfun_nd_playground.html`, 523.5 KB < 600 KB; GitHub Pages `nd.html`)** + `demo/chebfun_nd.zip` (**772.8 KB**, 1,020 `.py` files), Plotly WebGL (`2.35.3`), parallel overlay loading, 14 curated N-D & Spin PDE examples. |

---

## 2. Headline Verification Results

- **ANTLR4 Parse Rate:** **3,435 / 3,435 (100.0%)** of `vendor/chebfun/**/*.m` files parse cleanly (**0 grammar edits since Day 1**).
- **Native N-D & Spin Chebfun Test Suites (Milestone 10, 21 suites across 27 classes + 14 root functions):**
  - **Combined N-D:** **441 / 486 (90.7%)** overall, **441 / 473 (93.2%)** non-plotting, **2,670 / 2,682 (99.6%)** subtests passing with **0 compile errors**:
    - M10.1 2D Core (`chebfun2`, `chebfun2v`, `chebop2`): **120 / 145 (82.8%; 85.7% non-plotting; 99.4% subtests)** ([parity_scoreboard_m10_1.md](doc/llm/parity_scoreboard_m10_1.md))
    - M10.2 Sphere & Disk (`spherefun*`, `diskfun*`): **123 / 135 (91.1%; 95.3% non-plotting; 99.4% subtests)** ([parity_scoreboard_m10_2.md](doc/llm/parity_scoreboard_m10_2.md))
    - M10.3 3D & Ball (`chebfun3*`, `ballfun*`): **184 / 192 (95.8%; 96.8% non-plotting; 99.9% subtests)** ([parity_scoreboard_m10_3.md](doc/llm/parity_scoreboard_m10_3.md))
    - M10.4 Spin Stiff PDEs (`@spin*`, `@expinteg`, `@imex`): **14 / 14 (100.0%; 60 / 60 subtests)** ([parity_scoreboard_m10_4.md](doc/llm/parity_scoreboard_m10_4.md))
- **Native 1D Chebfun Test Suites (`vendor/chebfun/tests/`):** **455 / 595 (76.5%)** passing across 19 translated test suites with **0 compile errors** ([parity_scoreboard.md](doc/llm/parity_scoreboard.md)). **Combined 1D + N-D:** **896 / 1,081 (82.9%)** across 40 suites (**62 classes + 97 root functions**, 0 compile errors).
- ***Exploring ODEs* Full-Book Corpus (Chapters 1–21 + Appendices A–B, 419 snippets extracted via Poppler XML):**
  - **319 / 388 (82.2%)** in-scope Tier 1 + Tier 2 passing with **0 compile errors** ([exploring_odes_book_scoreboard.md](doc/llm/exploring_odes_book_scoreboard.md)); **100%** across Chapters 01–05, 11, 15, 18 (in-scope), 20, 21, and Appendix A; **49 / 49 (100%)** for Chapters 01–05 through the Pyodide playground runtime & `PlotSession`.
- ***Exploring ODEs* Appendix B ("100 More Examples") Benchmark:**
  - **100 / 100 (100.0%)** passing against live **MATLAB R2026a** in pure Python ([appendix_b_scoreboard.md](doc/llm/appendix_b_scoreboard.md)).
  - **14 / 14 (100.0%)** representative subset across all 7 categories passing inside **Pyodide WebAssembly** (`max_err` `1.1e-16` to `3.2e-11`).
- **Pyodide WASM & Browser Verification:** **14 / 14** curated N-D & Spin PDE examples + 1D `lite`/`full1d` + **14 / 14** Appendix B examples verified inside Node.js Pyodide WASM32, plus live HTTP IDE Browser smoke tests across desktop, split-view, and mobile viewports (0 console errors).
- **Workspace Test Suite & Static Checks:** **128 / 128** pure-Python `pytest` tests passing (IR, NumPy/JAX backends, Array-API portability, nonlinear/eigenvalue `chebfun-dsl` with `jax.grad`, 1D & N-D Chebfun facades, *Exploring ODEs* regressions & Appendix B, and Pyodide WASM) + **4 / 4** live MATLAB R2026a parity tests (`< 1e-11` across 1D/2D/Sphere/Disk/3D/Ball/Spin) + **0 `ruff`** / **0 strict `mypy`** issues + **9 / 9** SemVer consistency checks (`scripts/check_versions.py`).

### Code Provenance: Authored vs. Mechanically Generated

Excluding the unmodified `vendor/chebfun` submodule (3,435 MATLAB `.m` files), lockfiles, built browser bundles (`demo/`), and generated Markdown/JSON reports, **80.6% of all code lines (3,253 / 3,371 files) are mechanically generated** from MATLAB `.m` sources or ANTLR4 `.g4` grammars with zero hand edits:

| Category | Provenance | Files | Lines | Share of Code |
|---|---|---:|---:|---:|
| Translated 1D Chebfun library (`targets/chebfun/src/.../translated/`) | **Mechanically generated** (from MATLAB via our compiler) | 1,105 | 55,124 | **26.7%** |
| Translated 1D Chebfun native tests (`targets/chebfun/tests/translated/`) | **Mechanically generated** (from MATLAB via our compiler) | 618 | 38,311 | **18.5%** |
| Translated N-D Chebfun library (`targets/chebfun-nd/src/.../translated/`) | **Mechanically generated** (from MATLAB via our compiler) | 1,016 | 42,574 | **20.6%** |
| Translated N-D Chebfun native tests (`targets/chebfun-nd/tests/translated/`) | **Mechanically generated** (from MATLAB via our compiler) | 508 | 21,992 | **10.6%** |
| ANTLR4 parser & lexer (`packages/matlab-antlr/.../generated/`) | **Mechanically generated** (from `.g4` via ANTLR4) | 6 | 8,494 | **4.1%** |
| **Subtotal — Mechanically Generated Code** | **Compiler / ANTLR4 output** | **3,253** | **166,495** | **80.6%** |
| Compiler, runtime, DSL, facades & tooling (`packages/*/src`, `targets/*/src`, `scripts/`) | **AI-authored** (human-directed & reviewed) | 58 | 27,669 | 13.4% |
| Handwritten tests & parity/Appendix B corpora (`packages/*/tests`, `targets/*/tests`) | **AI-authored** (human-directed & reviewed) | 42 | 7,455 | 3.6% |
| Non-Python code (`.g4` grammars, `template*.html`, `.mjs` Pyodide runners, YAML manifests/DSL, `examples*.json`, MATLAB oracle helpers, `pages.yml`) | **AI-authored** (human-directed & reviewed) | 18 | 5,002 | 2.4% |
| **Subtotal — Authored Code** | **AI-authored under human direction/review** | **118** | **40,126** | **19.4%** |
| **Total Source Code** | | **3,371** | **206,621** | **100.0%** |

*Human vs. AI authorship note:* Human contributions centered on the original prompt and [README.md](README.md), architectural & scoping decisions (e.g., `/plan` + `/grill-me`, Appendix B and *Exploring ODEs* north-star benchmarks, modular `lite`/`full1d`/`nd` Pyodide split, per-component SemVer, licensing/attributions), live browser/mobile testing, and PR review across 26 PRs; virtually all authored source code (~40.1K lines) and milestone documentation were written by **Gemini** inside JetBrains PyCharm / Air under human direction, while **~166.5K lines (80.6%)** were mechanically generated by the compiler and ANTLR4 toolchain.

---

## 3. Documentation Index

### Implementation Plans & Policies
| Document | Scope |
|---|---|
| [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) | Day 1 architecture & Phases 1–5 plan (oracle, ANTLR4 grammar, IR, NumPy vertical slice, JAX & external DSL) |
| [IMPLEMENTATION_PLAN_DAY_02.md](IMPLEMENTATION_PLAN_DAY_02.md) | Day 2–3 roadmap: Milestones 6–9 (OOP lowering, full 1D core, `@chebop` + Appendix B benchmark, modular Pyodide & Array-API portability) |
| [doc/llm/20261215_demo_01_pyodide_chebfun_demo_implementation_plan.md](doc/llm/20261215_demo_01_pyodide_chebfun_demo_implementation_plan.md) | Initial single-file mobile-first Pyodide playground design plan |
| [doc/llm/20261216_06_01_implementation_plan.md](doc/llm/20261216_06_01_implementation_plan.md) | Milestone 6 detailed OOP compiler & runtime stdlib implementation plan |
| [doc/llm/20261220_01_implementation_plan_exploring_odes.md](doc/llm/20261220_01_implementation_plan_exploring_odes.md) | *Exploring ODEs* full-book PDF snippet extraction, parity loop, and playground auto-`full1d` / plotting plan |
| [doc/llm/20261229_01_implementation_plan_milestone10.md](doc/llm/20261229_01_implementation_plan_milestone10.md) | Milestone 10 (`M10.0`–`M10.4`) N-D Chebfun (`chebfun2`, `spherefun`, `diskfun`, `chebfun3`, `ballfun`, `spin*`), SemVer, and 2D/3D WebGL playground plan |
| [doc/VERSIONING.md](doc/VERSIONING.md) | Per-component Semantic Versioning 2.0.0 policy and release-bump checklist across all 9 packages/targets |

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
| 2026-12-29 | [doc/llm/20261229_02_milestone_10_0_semver_and_nd_scaffold.md](doc/llm/20261229_02_milestone_10_0_semver_and_nd_scaffold.md) | Milestone 10.0 — Per-component SemVer, manifest `extends`, and `targets/chebfun-nd` scaffold |
| 2026-12-29 | [doc/llm/20261229_03_milestone_10_1_chebfun2_and_chebop2.md](doc/llm/20261229_03_milestone_10_1_chebfun2_and_chebop2.md) | Milestone 10.1 — 2D core (`chebfun2`, `chebfun2v`, `chebop2`) & 2D stdlib (120/145 = 82.8%) |
| 2026-12-29 | [doc/llm/20261229_04_milestone_10_2_spherefun_and_diskfun.md](doc/llm/20261229_04_milestone_10_2_spherefun_and_diskfun.md) | Milestone 10.2 — Spherical & disk geometry (`spherefun*`, `diskfun*`) (123/135 = 91.1%) |
| 2026-12-29 | [doc/llm/20261229_05_milestone_10_3_chebfun3_and_ballfun.md](doc/llm/20261229_05_milestone_10_3_chebfun3_and_ballfun.md) | Milestone 10.3 — 3D cuboids & unit ball (`chebfun3*`, `ballfun*`, `+cheb`) (184/192 = 95.8%) |
| 2026-12-29 | [doc/llm/20261229_06_milestone_10_4_spin_and_nd_playground.md](doc/llm/20261229_06_milestone_10_4_spin_and_nd_playground.md) | Milestone 10.4 — `@spin*` stiff PDE solvers (14/14 = 100%) & 2D/3D WebGL Pyodide playground |
| 2026-12-29 | [doc/llm/20261229_work_summary.md](doc/llm/20261229_work_summary.md) | **Day 5 Consolidated Work Summary** (Workspace Rules/Skills, Milestone 10.0–10.4 N-D Core + Spin PDEs + 2D/3D WebGL Playground) |

### Parity Scoreboards & Compiler Timeline Artifacts
| Artifact | Description |
|---|---|
| [doc/llm/parity_scoreboard.md](doc/llm/parity_scoreboard.md) ([JSON](doc/llm/parity_scoreboard.json)) | 1D native Chebfun test suites across 19 suites (**455 / 595 = 76.5%**, 0 compile errors) |
| [doc/llm/parity_scoreboard_m10_1.md](doc/llm/parity_scoreboard_m10_1.md) ([JSON](doc/llm/parity_scoreboard_m10_1.json)) | M10.1 2D Core (`chebfun2`, `chebfun2v`, `chebop2`) native suites (**120 / 145 = 82.8%**, 99.4% subtests) |
| [doc/llm/parity_scoreboard_m10_2.md](doc/llm/parity_scoreboard_m10_2.md) ([JSON](doc/llm/parity_scoreboard_m10_2.json)) | M10.2 Sphere & Disk (`spherefun*`, `diskfun*`) native suites (**123 / 135 = 91.1%**, 99.4% subtests) |
| [doc/llm/parity_scoreboard_m10_3.md](doc/llm/parity_scoreboard_m10_3.md) ([JSON](doc/llm/parity_scoreboard_m10_3.json)) | M10.3 3D & Ball (`chebfun3*`, `ballfun*`) native suites (**184 / 192 = 95.8%**, 99.9% subtests) |
| [doc/llm/parity_scoreboard_m10_4.md](doc/llm/parity_scoreboard_m10_4.md) ([JSON](doc/llm/parity_scoreboard_m10_4.json)) | M10.4 Spin PDEs (`@spin*`, `@expinteg`, `@imex`) native suites (**14 / 14 = 100.0%**, 60 / 60 subtests) |
| [doc/llm/exploring_odes_book_scoreboard.md](doc/llm/exploring_odes_book_scoreboard.md) | Full-book *Exploring ODEs* aggregate chapter pass-rate scoreboard (**319 / 388 = 82.2%**, 0 compile errors; generated by `book_runner.py` without copyrighted excerpts) |
| [doc/llm/appendix_b_scoreboard.md](doc/llm/appendix_b_scoreboard.md) ([JSON](doc/llm/appendix_b_scoreboard.json)) | Full 100-example *Exploring ODEs* Appendix B numerical parity report against live MATLAB R2026a (**100 / 100**) |
| [doc/llm/compiler_change_timeline.md](doc/llm/compiler_change_timeline.md) ([JSON](doc/llm/compiler_change_timeline.json)) | Full chronological audit of **515 compiler/runtime edits across 11 sessions (19 commits)** mapped to triggering `vendor/chebfun/**/*.m` files and git authors (**0 grammar edits since Day 1**, only 2 functional IR edits across all of Milestone 10; generated by [`scripts/extract_compiler_timeline.py`](scripts/extract_compiler_timeline.py)) |

---

## 4. Quickstart

Try both playgrounds immediately in the browser — [1D Playground](https://mattmcd.github.io/chebfun_translation/) and [2D/3D WebGL Playground](https://mattmcd.github.io/chebfun_translation/nd.html) (deployed via [`.github/workflows/pages.yml`](.github/workflows/pages.yml)) — or run locally:

```bash
# 1. Serve and open the browser playgrounds locally (supports lazy-loading full1d + nd overlays)
python3 -m http.server 8000 --directory demo
# Open http://localhost:8000/chebfun_playground.html      (1D & Exploring ODEs)
# Open http://localhost:8000/chebfun_nd_playground.html   (2D/3D/Sphere/Ball & Spin PDEs)

# 2. Run the pure-Python + JAX + Pyodide WASM test suite and SemVer check
uv run python scripts/check_versions.py
uv run pytest packages/matlab-ir packages/matlab-backends packages/matlab-runtime-numpy \
  packages/chebfun-dsl targets/chebfun/tests/test_translated_pure_python.py \
  targets/chebfun/tests/test_oop_and_adversarial.py \
  targets/chebfun/tests/exploring_odes/test_appendix_b.py \
  targets/chebfun-nd/tests targets/pyodide/tests

# 3. Rebuild modular Pyodide bundles (1D lite < 600 KB + full1d zip, and 2D/3D WebGL + nd zip)
uv run python targets/pyodide/scripts/build_demo_html.py --profile lite
uv run python targets/pyodide/scripts/build_demo_html.py --profile nd
```

---

## 5. Consolidated Plus / Delta Retrospective (Days 1–5)

Synthesized from all five daily work summaries ([Day 1](doc/llm/20261215_work_summary.md), [Day 2](doc/llm/20261216_work_summary.md), [Day 3](doc/llm/20261217_work_summary.md), [Day 4](doc/llm/20261220_work_summary.md), [Day 5](doc/llm/20261229_work_summary.md)):

### Plus (What Worked Well)
- **Phased planning with hard exit criteria & early architecture alignment:** Starting from explicit plans (`IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_PLAN_DAY_02.md`, `20261220_01_implementation_plan_exploring_odes.md`, `20261229_01_implementation_plan_milestone10.md`) and using `/plan` + `/grill-me` kept the layered architecture (`ANTLR4 -> IR -> translated.* -> thin facade -> Pyodide/JAX`) clean across 1D and N-D with zero rework.
- **Front-loaded grammar completeness paid massive compounding dividends:** Reaching **100% parse coverage across all 3,435 Chebfun `.m` files on Day 1** meant **zero grammar or lexer edits** across Days 2–5 while translating 62 classes, 97 root functions, 1,081 native test suites, and 419 textbook snippets — and only **2 functional IR edits** across the entire N-D Milestone 10 rollout.
- **Oracle-first numerical verification & concrete north-star benchmarks:** Live MATLAB R2026a verification grounded every milestone in ground truth (**100/100** Appendix B, **319/388** *Exploring ODEs*, **441/486** N-D native tests, **14/14** Spin PDEs `< 1e-11`) and isolated subtle bugs like the 1-arg complex Hermitian `toeplitz(r)` sign flip in `spinsphere('AC')` in minutes.
- **Scoped per-sub-milestone sessions & codified repo skills (`AGENTS.md`):** Splitting Milestone 10 into five fresh sub-milestone sessions cut cache-read token volume roughly **2×** (65.0M across 489 Day 5 turns vs. 129.8M across 540 Day 2 turns), while `.agents/skills/` standardized oracle triage, isolated translation, WASM32 checks, and live HTTP browser smoke testing across every PR.
- **Modular bundle architecture & fast human-in-the-loop visual feedback:** Keeping `chebfun_playground.html` (**542.5 KB**) and `chebfun_nd_playground.html` (**523.5 KB**) both `< 600 KB` via lossless compaction and parallel zip overlays (`chebfun_full1d.zip` + `chebfun_nd.zip`), combined with live browser/split-view/mobile inspection, caught UI and WebGL rendering edge cases before release.

### Delta (Lessons Learned & Opportunities to Improve)
- **Profile remaining timeouts in stiff/high-rank loops:** Most remaining non-plotting failures in both *Exploring ODEs* (48 timeouts at 15s) and N-D stress suites (60s timeouts on high-rank 3D Tucker/ACA & multi-variable rootfinding) are throughput bottlenecks rather than correctness errors; targeted NumPy/SciPy hot-loop optimization could push both suites past 90–96%.
- **Interactive state persistence & PDE animation controls in browser playgrounds:** Adding an optional "Keep Workspace / REPL" toggle (for pasting sequential *Exploring ODEs* snippets) and lightweight frame-slider playback for `spin*` PDE time series would improve interactive exploration.
- **Automated PR CI & future backend expansion:** Adding a GitHub Actions CI workflow (`ruff`, strict `mypy`, `check_versions.py`, pure-Python `pytest`, and Node.js Pyodide 1D + N-D WASM tests on every PR), extending the Array-API / JAX differentiable backend to 2D/3D spectral operators, and adding an MLX backend on top of the Array-API kernel boundary remain clean follow-on items.

---

## 6. License, Attribution & Disclaimers

- **This repository:** 3-Clause BSD License — see [LICENSE](LICENSE).
- **Chebfun & Third-Party Notices:** Translated Chebfun files under `targets/chebfun/src/chebfun_target/translated/` and `targets/chebfun-nd/src/chebfun_nd/translated/` are derived from `vendor/chebfun/` under the Chebfun 3-Clause BSD License (`Copyright (c) 2017, The Chancellor, Masters and Scholars of the University of Oxford, and the Chebfun Developers`). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [`vendor/chebfun/LICENSE.txt`](vendor/chebfun/LICENSE.txt) for full license terms, ANTLR4 grammar attribution notes, and runtime dependencies.
- **Trademarks & Non-Affiliation:** MATLAB is a registered trademark of The MathWorks, Inc. This project has no current association with The MathWorks, Inc. or the University of Oxford and is not endorsed by or affiliated with either entity.
