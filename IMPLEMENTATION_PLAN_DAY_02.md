# Chebfun Translation — Day 2 Implementation Plan

> Continuation of [IMPLEMENTATION_PLAN.md](./IMPLEMENTATION_PLAN.md) following completion of Phases 1–5 and the initial Pyodide HTML playground demo (merged to `main` at `3a03e8c`, PRs #1–#5).

---

## Starting Baseline (End of Day 1)
- **Toolchain (`packages/`):** `matlab-oracle` (MATLAB R2026a), `matlab-antlr` (100% parse rate across 3,435 `vendor/chebfun` `.m` files), `matlab-ir` (frozen IR + symbol resolution + CoW/`end`/`nargout` tagging), `matlab-runtime-numpy`, `matlab-backends` (NumPy + JAX visitors), `chebfun-dsl` (Python/YAML ODE DSL on NumPy & JAX with `jax.grad`).
- **Vertical Slice (`targets/chebfun`):** 1D smooth Chebyshev `chebtech2` + `Chebfun` (`+`, `-`, `*`, `/`, `^`, `diff`, `cumsum`, `sum`, `roots` with recursive subdivision, `minandmax`, `norm`, ufuncs, singularity/non-convergence safeguards) + lightweight linear `chebop`.
- **Browser Demo (`targets/pyodide`, `demo/chebfun_playground.html`):** Single 382 KB mobile-first HTML playground compiling MATLAB live in Pyodide WebAssembly with 9 curated examples (*Chebfun Guide* Ch. 1–4 + *Exploring ODEs*).

---

## Day 2 Architectural Principles & Constraints

All Day 1 global constraints continue to apply (`uv` workspaces on Python 3.12+, immutable `vendor/chebfun` submodule, strict `ANTLR4 -> IR -> Backend` lowering, per-milestone feature branches, automated `pytest` + MATLAB R2026a verification), plus the following Day 2 decisions:

1. **Pyodide Compatibility as a Hard Requirement:**
   - All translated numerical packages remain **pure Python + NumPy/SciPy only** (zero custom C/Cython extensions).
   - Keeping the core runtime anchored on standard NumPy/SciPy array idioms also preserves a clean compatibility path for alternative array frameworks (**JAX**, **MLX**, Python Array API).
2. **Numerical Core Only (Exclude Plotting & GUI):**
   - Skip `@chebgui*` and MATLAB figure/graphics methods (`plot*`, `surf*`, `mesh*`, `contour*`, `quiver*`, `waterfall*`, etc.) during automated translation; plotting remains a thin adapter layer (e.g., Plotly.js in the browser demo, Matplotlib/Plotly in Python).
3. **Modular Packaging & Browser Demo Bundles:**
   - Structure `targets/chebfun` into cleanly layered subpackages/extras (`core1d`, `approx`, `ode`, `sing`, and optionally `nd`) so the Pyodide HTML playground can stay compact and load only the numerical modules needed (or lazy-load heavier bundles).
4. **2D / 3D / Geometry Deferred to Optional:**
   - `@chebfun2*`, `@chebop2`, `@spherefun*`, `@diskfun*`, `@chebfun3*`, `@ballfun*`, and `@spin*` (~1,050 files) are explicitly out of scope for the core Day 2 milestones and kept as an optional future milestone.

---

## Architectural Notes from *Exploring ODEs* (Trefethen, Birkisson & Driscoll)

### Lessons from Chebfun's History (*Exploring ODEs*, Appendix A, pp. 305–315)
Chebfun's own evolution from v1 through v5 provides a proven dependency order for our translation:
- **Separation of *tech* vs. *fun* vs. *chebfun*:** Unit-interval representations (`@chebtech1`, `@chebtech2`, `@trigtech`) are decoupled from physical-domain mappings (`@classicfun`, `@bndfun`, `@unbndfun`, `@mapping`), singularities (`@singfun`, `@deltafun`), and piecewise breakpoint containers (`@chebfun`). Translating bottom-up mirrors how Chebfun itself was refactored in v5.
- **Periodic representations (`@trigtech` / `trigfun`, introduced 2014):** Fourier/trigonometric techs sit cleanly alongside `@chebtech` under `@smoothfun`/`@onefun` and dramatically accelerate periodic ODEs and BVPs (`@trigcolloc`, `@trigspec`).
- **Two complementary ODE paradigms:**
  - **BVPs & Eigenvalues:** Automatic differentiation via operator overloading (`@adchebfun`) computes exact Fréchet derivatives (`@linop` / `@chebmatrix`) for damped Newton iteration, discretized via either collocation (`@chebcolloc2`, `@trigcolloc`) or banded **ultraspherical spectral methods** (`@ultraS`, Olver & Townsend).
  - **IVPs:** Rather than forcing global spectral discretizations onto stiff/chaotic initial-value problems, Chebfun v5 inspects the ODE with `@treeVar` to automatically rewrite higher-order IVPs as first-order systems and hands them to time-stepping solvers (`ode113` / `ode15s` -> `scipy.integrate.solve_ivp` in Python).
- **Splitting & Edge Detection:** Piecewise construction (`'splitting', 'on'`) relies on `@chebfun` edge detection + domain subdivision, which unlocks `abs(x)`, `max(f, g)`, jump discontinuities, and non-smooth ODE coefficients without complicating the smooth `@chebtech` kernels.

### North-Star Acceptance Benchmark: *Exploring ODEs* Appendix B ("100 More Examples", pp. 316–335)
Appendix B of *Exploring ODEs* provides ~100 concise, self-contained MATLAB/Chebfun ODE programs spanning the full breadth of 1D numerical computing. Adopting **Appendix B as a tracked regression benchmark** (verified numerically against MATLAB R2026a) gives an objective, end-user-relevant definition of "done" for Milestones 6–8:

| Appendix B Category | Chebfun Subsystems Exercised | Target Milestone |
|---|---|---|
| Linear constant/variable-coeff BVPs & boundary layers | `@chebtech2`, `@chebop`, `@linop`, `@ultraS` / `@chebcolloc2` | Milestone 6–8 (basic linear already works) |
| Piecewise coefficients, jumps & nonsmooth forcing | `@chebfun` splitting, breakpoints, `@classicfun`/`@bndfun` | Milestone 7 |
| Periodic BVPs & Floquet / Mathieu problems | `@trigtech`, `@trigcolloc`, `@trigspec` | Milestone 7–8 |
| Nonlinear BVPs (damped Newton, continuation, multiple solutions) | `@adchebfun`, `@chebop` Newton solver, `@chebmatrix` | Milestone 8 |
| Linear & nonlinear IVPs (stiff, chaotic, events) | `@treeVar`, `scipy.integrate.solve_ivp` bridge | Milestone 8 |
| Differential eigenvalues (`eigs`) & systems of ODEs | `@chebmatrix`, `@linop`, `@operatorBlock`, `scipy.linalg`/`sparse.linalg.eigs` | Milestone 8 |
| Singularities, poles, interior conditions & unbounded domains | `@singfun`, `@unbndfun`, `@functionalBlock`, `@linopConstraint` | Milestone 8 |

---

## Milestone 6: Compiler OOP Lowering, Runtime Stdlib & Parity Scoreboard
**Branch:** `milestone-6/compiler-oop-runtime`  
**Goal:** Upgrade `matlab-ir`, `matlab-backends`, and `matlab-runtime-numpy` so entire MATLAB `@ClassName/` folders translate mechanically with minimal hand-written glue, and establish an automated parity scoreboard against MATLAB R2026a.

### Tasks
1. **MATLAB OOP Lowering (`matlab-ir` + `matlab-backends`):**
   - Merge `@ClassName/ClassName.m` (`classdef` properties, inline methods, superclasses) with standalone method files in `@ClassName/*.m` and private helpers in `@ClassName/private/*.m`.
   - Support superclass method dispatch (`method@Superclass(obj, ...)`), `Static` vs. instance methods, abstract/base classes (`@onefun`, `@smoothfun`, `@fun`, `@opDiscretization`), `varargin`/`varargout`, `nargin`/`nargout`, and `subsref`/`subsasgn` overloading.
   - Add a `chebpref` / `chebfunpref` / `cheboppref` preferences layer in Python.
2. **Pure-Python / NumPy / SciPy Runtime Stdlib Expansion (`matlab-runtime-numpy`):**
   - Sparse & linear algebra: `sparse`, `spdiags`, `speye`, `spones`, `full`, `issparse`, `eig`, `eigs`, `lu`, `chol`, `cond`, `pinv`, `null`, `orth`, `expm`.
   - Array & cell utilities: `cellfun`, `arrayfun`, `bsxfun` (full op table), `unique`, `sortrows`, `intersect`, `ismember`, `setdiff`, `accumarray`, `sub2ind`, `ind2sub`, `ndgrid`, `meshgrid`, `blkdiag`, `diag`, `triu`, `tril`, `toeplitz`, `hankel`, `circshift`, `permute`, `squeeze`.
   - Special functions & ODE bridges (via `scipy.special` / `scipy.integrate`): `besselj`, `bessely`, `airy`, `gamma`, `gammaln`, `erf`, `erfc`, `ode113`/`ode45`/`ode15s` wrappers over `scipy.integrate.solve_ivp`.
   - Keep an explicit Array-API compatibility boundary so array ops remain friendly to JAX/MLX backends later.
3. **Batch Translation Driver & Automated Parity Scoreboard:**
   - Replace the small hardcoded list in `translate_chebfun_slice.py` with a declarative manifest (YAML/JSON) listing target classes, excluded GUI/plot files, and translated test suites.
   - Add a `pytest` / CLI parity report script that translates Chebfun's `vendor/chebfun/tests/<class>/test_*.m`, runs them in pure Python and MATLAB R2026a, and outputs per-class pass counts and failure categories.

### Exit Criteria
- `@chebtech` + `@chebtech1` + `@chebtech2` translate mechanically via the manifest (replacing hand-written method glue where feasible).
- Parity scoreboard runs cleanly and reports pass/fail rates against MATLAB R2026a for `tests/chebtech1/` and `tests/chebtech2/`.
- `matlab-runtime-numpy` wheel remains pure Python (`numpy`, `scipy` deps only) and passes Pyodide wheel-purity checks.

---

## Milestone 7: Full 1D Smooth, Periodic & Piecewise Core + Approximation Algorithms
**Branch:** `milestone-7/chebfun-1d-core`  
**Goal:** Achieve comprehensive 1D Chebfun numerical functionality — including piecewise splitting, periodic Fourier representations, quasimatrices, and Chebfun's flagship standalone approximation algorithms.

### Tasks
1. **Complete Tech Layer (`targets/chebfun` — `core1d`):**
   - Finish translating `@onefun`, `@smoothfun`, `@chebtech`, `@chebtech1`, `@chebtech2` (including `rootsunit`, `extrema`, `compose`, `innerProduct`, `qr`, `polyfit`, `feval`, `bary`).
   - Translate `@trigtech` for smooth periodic functions (FFT-based Fourier series, differentiation, integration, `roots`, `compose`).
2. **Mapped & Piecewise 1D Functions (`@fun`, `@classicfun`, `@bndfun`, `@unbndfun`, `@mapping`, `@chebfun`):**
   - Translate domain mapping and multi-fun `@chebfun` with breakpoints (`domain = [a, x1, ..., b]`).
   - Translate `'splitting', 'on'` and Chebfun's edge-detection algorithm (unlocking `abs(x)`, `sign(x)`, `max(f, g)`, `min(f, g)`, piecewise-defined functions).
   - Support array-valued chebfuns & quasimatrices (`qr`, `svd`, `cond`, `pinv`, matrix-vector operations), `conv`, `ode`/quadrature, and `chebfun(..., 'trig')`.
3. **Standalone Approximation & Quadrature (`approx`):**
   - Translate high-value `<root>` `.m` algorithms: `aaa`, `aaatrig`, `bary`, `baryWeights`, `barymat`, `diffmat`, `cumsummat`, `intmat`, `legpts`, `jacpts`, `hermpts`, `lagpts`, `padeapprox`, `cf`, `minimax`, `remez`, `lebesgue`.
4. **Verification:**
   - Run translated `vendor/chebfun/tests/chebtech*/`, `tests/trigtech/`, `tests/chebfun/`, and `tests/misc/` (for `aaa`, `legpts`, `jacpts`, etc.) against MATLAB R2026a (`rtol=1e-12, atol=1e-12`) and in Pyodide.

### Exit Criteria
- Piecewise splitting (`chebfun(@(x) abs(x), 'splitting', 'on')`), periodic `trigtech`, quasimatrix `qr`/`svd`, and `aaa` rational approximation all execute in pure Python and Pyodide with MATLAB R2026a numerical parity.
- High pass rate (>90% of non-plotting numerical tests) across `tests/chebtech2/`, `tests/trigtech/`, and core `tests/chebfun/`.

---

## Milestone 8: Full ODE / BVP / Eigenvalue & Singularity Engine (*Exploring ODEs* Benchmark)
**Branch:** `milestone-8/chebop-and-singularities`  
**Goal:** Translate Chebfun's full 1D differential-equation stack and singularity handling, validated against the **Appendix B "100 More Examples"** benchmark from *Exploring ODEs*.

### Tasks
1. **Automatic Differentiation & IVP Tree Analysis:**
   - Translate `@adchebfun` (operator-overloading Fréchet derivative computation for nonlinear `chebop` operators).
   - Translate `@treeVar` + IVP bridge (`ode113`/`ode15s` -> `scipy.integrate.solve_ivp`) for higher-order scalar and system IVPs.
2. **Linear Operators, Block Matrices & Spectral Discretizations:**
   - Translate `@linBlock`, `@operatorBlock`, `@functionalBlock`, `@blockFunction`, `@blockCoeff`, `@chebmatrix`, `@linop`, `@linopConstraint`.
   - Translate `@opDiscretization`, `@valsDiscretization`, `@coeffsDiscretization`, `@chebcolloc*`, `@trigcolloc`, `@trigspec`, and **`@ultraS`** (ultraspherical spectral method).
3. **Full `@chebop` Solver:**
   - Translate `@chebop` nonlinear damped Newton BVP solver, `eigs` differential eigenvalue solver, `expm`, systems of coupled ODEs (`@(x, u, v) ...`), interior point/integral constraints (`sum(u) == 1`), and periodic BCs (`L.bc = 'periodic'`).
4. **Singularities & Impulses (`sing`):**
   - Translate `@singfun` (poles & fractional endpoint exponents — enabling `tan(x)` with `'blowup'` / poles) and `@deltafun` (Dirac deltas / distributions).
5. ***Exploring ODEs* Appendix B Benchmark Suite (`targets/chebfun/tests/exploring_odes/`):**
   - Encode the non-GUI/non-interactive examples from *Exploring ODEs* Appendix B ("100 More Examples", pp. 316–335) into a parameterized test corpus (MATLAB `.m` snippets executed through our full `matlab-antlr -> matlab-ir -> matlab-backends` pipeline).
   - Assert numerical agreement against MATLAB R2026a Chebfun and track coverage progress (`X / 100` passing in CPython and Pyodide).

### Exit Criteria
- Nonlinear BVPs, differential eigenvalue problems (`eigs`), ODE systems, periodic BVPs, IVPs, and pole/singularity examples run end-to-end via translated `@chebop` + `@ultraS` + `@adchebfun` + `@singfun`.
- Majority (target $\ge 80\%$) of *Exploring ODEs* Appendix B examples execute and match MATLAB R2026a in pure Python, with any unsupported examples explicitly categorized (e.g., interactive GUI, plotting-only, or specialized solver edge cases).

---

## Milestone 9: Modular Browser Demo Bundles & Array-Framework Portability
**Branch:** `milestone-9/modular-pyodide-and-array-api`  
**Goal:** Keep the browser playground fast and lightweight as `targets/chebfun` grows, and verify portability beyond NumPy/SciPy.

### Tasks
1. **Modular Pyodide Packaging:**
   - Split the embedded zip builder (`targets/pyodide/scripts/build_demo_html.py`) into profile-based bundles:
     - `lite` (default single-file HTML: compiler + `core1d` + linear/nonlinear `chebop` + `aaa`, targeting < 600 KB HTML).
     - `full1d` (adds `trigtech`, `singfun`, `ultraS`, full Appendix B catalog, either as a standalone HTML or lazy-loaded `.zip` asset over HTTP).
   - Expand `targets/pyodide/demo/examples.json` with a curated picker covering Chebfun Guide Ch. 1–10 and selected *Exploring ODEs* Appendix B highlights (nonlinear BVPs, `eigs`, periodic ODEs, AAA rational approx, piecewise splitting).
2. **Array-Framework Portability Check (JAX / MLX):**
   - Audit `matlab-runtime-numpy` hot-path kernels (`chebpts`, `vals2coeffs`, `coeffs2vals`, `clenshaw`, `diffmat`, `ultraS` banded solves) against the Python Array API standard so `jax_visitor.py` (and a future MLX backend) can share kernel specifications cleanly.
   - Extend `chebfun-dsl` to lift nonlinear BVPs and eigenvalue problems onto both NumPy and JAX (`jax.grad` sensitivity with respect to ODE parameters).

### Exit Criteria
- `demo/chebfun_playground.html` (`lite` profile) stays compact, loads quickly on mobile, and passes automated Pyodide WebAssembly tests across all curated examples.
- `full1d` profile passes the Pyodide subset of the Appendix B benchmark.

---

## Optional Future Milestone 10: Multidimensional Chebfun (2D / 3D / Geometry)
*Explicitly deferred until Milestones 6–9 are stable and shipped as separate optional packages to avoid bloating the 1D / Pyodide core:*
- **2D:** `@separableApprox`, `@chebfun2`, `@chebfun2v`, `@chebop2` (~320 files)
- **Surfaces & Domains:** `@spherefun*`, `@diskfun*`, `@ballfun*` (~450 files)
- **3D & Time-Dependent PDEs:** `@chebfun3*`, `@spin*` (~280 files)

---

## Suggested Work Order for Day 2
1. Start a fresh branch `milestone-6/compiler-oop-runtime` off `main`.
2. Build the `@ClassName/` folder-to-class lowering in `matlab-ir` / `matlab-backends` and test it immediately on `@chebtech` + `@chebtech2`.
3. Stand up the automated MATLAB R2026a parity scoreboard early so every subsequent runtime shim or compiler improvement shows immediate measurable progress.
