# Compiler, Parser & Codegen Timeline Summary (2026-12-17)

## 1. Overview & Artifacts

To trace how real-world MATLAB idioms in Chebfun shaped our compiler pipeline, we built a zero-dependency log/git extractor and ran it across all three Antigravity development sessions (Dec 15–17, 2026) and the `vendor/chebfun` submodule git history:

- **Extractor script:** `scripts/extract_compiler_timeline.py` (`ruff` and strict `mypy` clean; supports `--scopes parser,ir,codegen,runtime`, `--include-runtime`, `--conversation-id`, `--lookback-steps`, `--no-git`)
- **Full timeline report:** `doc/llm/compiler_change_timeline.md` (348 chronological edit events with agent rationale, preceding errors, triggering `vendor/chebfun/**/*.m` files/line ranges, and `git blame` attribution)
- **Structured dataset:** `doc/llm/compiler_change_timeline.json`
- **Previous Milestone 8 summary:** `doc/llm/20261217_01_milestone8_summary.md`

---

## 2. Cross-Session Trajectory & Effort

Across **3 sessions** (`1,045` model turns on Gemini 4 Neon (High)) and **10 repository commits** (`c4b4c5e` through `cf0a3b1`), **348 edits** were made to the compiler and runtime packages (`29` parser, `49` IR, `102` codegen, `168` runtime):

| Session | Date (UTC) | Milestones | Turns | Parser | IR | Codegen | Runtime | Total Edits | Uncached In | Cache Read | Output |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `b649dfb9` | Dec 15 (09:39–12:40) | Phases 1–5 + Playground | 285 | **29** | **28** | 21 | 19 | 97 | 1,572,397 | 55,242,249 | 383,271 |
| `de5faa03` | Dec 16 (09:58–16:01) | Milestones 6, 7, 7.5 | 540 | **0** | 15 | **64** | **117** | 196 | 2,667,144 | 129,840,646 | 547,001 |
| `6c48a37f` | Dec 17 (08:02–09:31) | Milestone 8 + Appendix B | 220 | **0** | 6 | 17 | 32 | 55 | 811,871 | 54,649,030 | 209,167 |
| **Total** | **Dec 15–17** | **Phases 1–5, M6–M8** | **1,045** | **29** | **49** | **102** | **168** | **348** | **5,051,412** | **239,731,925** | **1,139,439** |

### Key Structural Finding: Front-Loaded Grammar Stability

1. **Zero ANTLR4 parser/lexer edits after Day 1:** All 29 `matlab-antlr` edits occurred during Phase 2 on Dec 15 (`b649dfb9`). Once the grammar reached 100% parse coverage across the full 3,435-file Chebfun corpus, **neither `MatlabLexer.g4`, `MatlabParser.g4`, nor `lexer_base.py` needed a single change** while translating 35 classes, 83 root functions, and 595 test files (1,703 `.py` files) in Milestones 6–8.
2. **Diminishing marginal compiler churn:** Compiler + runtime edits dropped by **3.6×** from Day 2 (`196` edits for core 1D Chebfun OOP/approx) to Day 3 (`55` edits for the entire `@chebop`/`@linop`/`@ultraS`/`@adchebfun`/`@treeVar`/`@deltafun` stack and 100/100 *Exploring ODEs* Appendix B parity).
3. **Top edited files overall:** `numpy_visitor.py` (61 edits), `stdlib.py` (40), `array.py` (36), `matlab_runtime_numpy/__init__.py` (34), `builtins.py` (27), `context.py` (25), `class_emitter.py` (9), `lowering.py` / `resolve.py` / `semantics.py` / `symbol_table.py` (7 each), `MatlabParser.g4` (6), `MatlabLexer.g4` (5).

---

## 3. MATLAB Idioms That Prompted Compiler & Runtime Changes

Grouping the 348 events by pipeline stage highlights the specific MATLAB constructs that caused translation friction:

### A. Lexer & Parser (`packages/matlab-antlr`, 29 edits — Day 1 only)
- **`end` triple-duty ambiguity:** `end` serves simultaneously as a block terminator, an array-index sentinel (`x(1:end-1)`), and an overloaded method name (`@chebfun/end.m`, `@separableApprox/end.m`, `@chebmatrix/chebmatrix.m`). Resolving this required bracket-depth tracking in `lexer_base.py` and disallowing bare `end` tokens inside generic function signatures.
- **Complex `classdef` method & attribute syntax:** Abstract/external method signatures, metaclass attributes, and visibility expressions (`@chebfun/fill.m`, `@chebfun/horzcat.m`, `@chebfun/plotcoeffs.m`).
- **Matrix/cell continuation & package syntax:** Dense numerical scripts in `+cheb/` (`+cheb/choreo.m`, `+cheb/bernoulli.m`, `+cheb/bspline.m`) stressed precedence rules and matrix-literal newline/separator disambiguation.

### B. IR Lowering & Symbol Resolution (`packages/matlab-ir`, 49 edits)
- **Assignment-context indexing bugs:** Logical negation inside indexed LHS expressions (`aaa.m`, `tests/chebfun/test_aaa.m`) required resetting assignment-target state cleanly during AST lowering.
- **Inline `classdef` methods vs. folder methods vs. static methods:** Placing inline class methods into `local_functions` shadowed `ml_dispatch` on receiver methods (`@chebop/chebop.m`, `@operatorBlock/operatorBlock.m`); restricting bare `static_method` resolution to 0-arg calls and prioritizing workspace functions (`trigpts`, `chebpts`) eliminated dispatch collisions.
- **Builtin registry growth:** Newer MATLAB APIs encountered as coverage widened (`inputParser`, `addRequired`/`addOptional`/`addParameter`/`addParamValue`, `deval`, `ode78`/`ode89`, `ellipj`/`ellipke`, `nchoosek`, `minres`, `rref`).

### C. Code Generation (`packages/matlab-backends`, 102 edits — led by `numpy_visitor.py`)
- **Multi-output propagation:** `[varargout{1:nargout}] = expr` (`@chebmatrix/size.m`, `@chebcolloc2/functionPoints.m`) and multi-output operators (`[u, v] = N \ rhs`) originally emitted `nargout=1`, silently dropping outputs until explicit multi-output cell capture and `BinaryOp` `nargout` wrappers were added.
- **Function-handle & anonymous-function edge cases:** Dotted static handles (`@chebop.displayInfo`) missed class imports in `class_emitter.py`; `@class` was lowered as reserved `class_`; `@(varargin)` in `@chebop/parseBC.m` required `*args` cell packing.
- **Implicit struct/cell auto-vivification & optional sentinels:** MATLAB allows writing `f.blocks{k, 1} = ...` on an empty struct (`@linop/expm.m`) and mutating fields on omitted optional arguments (`@bndfun/bndfun.m`, `@onefun/onefun.m`, `@singfun/singfun.m`).
- **Identifier & class-alias hygiene:** Python keyword collisions (`type`, `class`, `end`) in struct field accesses (`@chebfun/horzcat.m`, `@chebfun/vertcat.m`, `@chebfun/end.m`) and missing `self._class_aliases` lookups in field access (`@chebfun/repmat.m`).

### D. Runtime Semantics (`packages/matlab-runtime-numpy`, 168 edits)
- **MATLAB property accessors & custom indexing:** Dynamic `set.<prop>` / `get.<prop>` hooks (`@chebop`, `@chebmatrix`) and distinguishing builtin vs. overloaded `subsref`/`subsasgn` (`@chebfun/subsref.m`, `@chebmatrix/subsref.m`).
- **Cell-array vs. ndarray fidelity:** `reshape`, `fliplr`, `flipud`, and `flip` converting cell lists into `ndarray(dtype=object)` broke `@ultraS` and `@chebop/solveivp.m`; preserving `list` cells and callable pass-through fixed ~30 failures at once.
- **Sparse & linear-algebra convention gaps:** `lu(A, 'vector')` 1-based permutation vectors (`@valsDiscretization`), sparse row/column deletion `P(v, :) = []` (`@ultraS/reduce.m`), multi-output `cellfun`, and cell-broadcasting `strncmp`/`strncmpi`.
- **Metaprogramming & reflection idioms:** `nargin(fh)`/`nargout(fh)`, `functions(fh)`/`func2str(fh)`, `inputParser`/`validateattributes` (`@chebfun/quantumstates.m`), and `eval`/`inline` string parsing (`@treeVar/toRHS.m`, `@chebop/numVars.m`).

---

## 4. Chebfun Subsystems & Author Style Correlation

Merging duplicate git author aliases (`Nick Hale`/`nickhale`, `Alex Townsend`/`Townsend`/`ajt60gaibb`, `Lloyd N. Trefethen`/`Nick Trefethen`, `Jared`/`Jared Aurentz`, `nakatsukasayuji`, `gradywright`) across the 348 linked events gives the following breakdown:

| Chebfun Author (deduplicated) | Total Linked Edits | Parser | IR | Codegen | Runtime | Characteristic Subsystems & Idioms |
|---|---:|---:|---:|---:|---:|---|
| **Anthony P. Austin** | 224 | 18 | 23 | 63 | 120 | `@chebtech*`, `@trigtech`, `@onefun`, `@smoothfun`, `@chebfun/constructor.m`, `bary.m` — OOP preference hierarchies, `techPref` structs, optional-arg defaults |
| **Nick Hale** | 205 | 11 | 23 | 56 | 115 | `@chebfun`, `@chebmatrix`, `@chebop`, `@chebtech` — core dispatch, `subsref`/`subsasgn`, `domain`/`restrict` edge cases |
| **Mohsin Javed** | 126 | 11 | 19 | 32 | 64 | `@singfun`, `@onefun`, `@chebtech` — fractional exponents, multi-index normalization, singular composition |
| **Asgeir Birkisson** | 89 | 12 | 4 | 24 | 49 | `@chebop`, `@treeVar`, `@adchebfun`, `@bndfun` — `set.<prop>` accessors, `@(varargin)` BCs, `nargin(fh)`/`func2str` reflection, `eval`/`inline` ODE rewriting |
| **Kuan Xu** | 89 | 0 | 12 | 24 | 53 | `@unbndfun`, `@singfun`, `@chebfun/constructor.m` — unbounded mappings, boundary root extraction |
| **Hrothgar** | 56 | 10 | 4 | 20 | 22 | `@chebtech*` — low-level arithmetic & barycentric routines |
| **Alex Townsend** | 52 | 3 | 7 | 17 | 25 | `ultra2ultra.m`, `@ultraS`, `@chebtech/times.m` — sparse ultraspherical operators, row/col deletion |
| **Hadrien Montanelli** | 44 | 16 | 8 | 9 | 11 | `+cheb/`, `@chebop`, `@chebmatrix` — heavy Day-1 parser stress tests & periodic/PDE workflows |
| **Lloyd N. Trefethen** | 36 | 10 | 2 | 7 | 17 | `aaa.m`, `+cheb/` — concise, vectorised rational-approximation idioms & assignment indexing |
| **Toby Driscoll** | 36 | 0 | 3 | 9 | 24 | `@chebmatrix`, `@linop`, `tests/chebtech2/` — block-operator algebra, `[varargout{1:nargout}]` |
| **Colin B. Macdonald** | 35 | 10 | 2 | 8 | 15 | Cross-codebase maintenance & `bary.m` |
| **Jared Aurentz** | 32 | 0 | 6 | 10 | 16 | `chebtech` rootfinding & companion-matrix tests |
| **Grady Wright** | 30 | 10 | 2 | 7 | 11 | `@trigtech`, Fourier/trigonometric tech |
| **Yuji Nakatsukasa** | 25 | 0 | 2 | 6 | 17 | `aaa.m` — SVD/complex rational approximation |

> **Caveat:** High-volume core Chebfun v5 architects (Anthony P. Austin, Nick Hale, Mohsin Javed) naturally lead raw counts because their files sit at the bottom of the call stack (`techPref.m`, `chebtech2.m`, `chebfun.m`, `onefun.m`). The clearest **style-specific signals** are the spikes by subsystem:
> - **`+cheb/` demos (Hadrien Montanelli et al.)** accounted for a disproportionate share of **parser** fixes (`16` of `29`) due to varied script-style MATLAB syntax.
> - **`@chebop` / `@chebmatrix` / `@treeVar` (Asgeir Birkisson, Toby Driscoll, Nick Hale)** concentrated **metaprogramming & OOP accessor** fixes (`set.*`/`get.*`, `@(varargin)`, `func2str`, `nargin(fh)`, `[varargout{1:nargout}]`).
> - **`@ultraS` (Alex Townsend et al.)** concentrated **sparse matrix & cell-shape** fixes (`P(v,:) = []`, cell-preserving `reshape`/`flip*`).
> - **`aaa.m` (Lloyd N. Trefethen, Yuji Nakatsukasa)** surfaced subtle **assignment-context indexing** and complex linear-algebra edge cases.

---

## 5. Takeaways for Milestone 9+

1. **The parser is done; focus investments on semantics and runtime parity:** Because `matlab-antlr` required zero changes after Day 1, expanding into 2D/3D (`@chebfun2`, `@chebfun3`, `@spherefun`) or new MATLAB codebases will mainly exercise `numpy_visitor.py` and `matlab-runtime-numpy`.
2. **High-leverage idiom checklist for onboarding new MATLAB subsystems:** Before translating a new `@ClassName` tree, grepping for `set.`/`get.`, `subsref`/`subsasgn`, `varargout{1:nargout}`, `inputParser`, `func2str`/`nargin(`, and `eval`/`inline` immediately predicts which runtime hooks will be exercised.
3. **Re-running the extractor:** Run `uv run python scripts/extract_compiler_timeline.py --include-runtime` after Milestone 9 (or omit `--include-runtime` for a pure parser/IR/codegen view) to keep the longitudinal dataset up to date.
