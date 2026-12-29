# Milestone 10.4 — Time-Dependent PDE Solvers (`@spin*`) & Dedicated 2D/3D WebGL Pyodide Playground

**Date:** 2026-12-29  
**Branch:** `milestone-10/4-spin-and-nd-playground`  
**Plan Reference:** `doc/llm/20261229_01_implementation_plan_milestone10.md`  
**Scoreboards:** `doc/llm/parity_scoreboard_m10_4.md`, `doc/llm/parity_scoreboard_m10_4.json`

## Summary

Milestone 10.4 completes the Milestone 10 multidimensional roadmap with two major deliverables:

1. **Part A — `@spin*` / `@expinteg` / `@imex` Time-Dependent PDE Subsystem (`chebfun-nd` `0.5.0`):**
   - Translated all **13 spin classes** (`@spinpreference`, `@spinpref`, `@spinpref2`, `@spinpref3`, `@spinprefsphere`, `@spinscheme`, `@expinteg`, `@imex`, `@spinoperator`, `@spinop`, `@spinop2`, `@spinop3`, `@spinopsphere`), **5 root functions** (`spin.m`, `spin2.m`, `spin3.m`, `spinsphere.m`, `spincomp.m`), and **9 native test suites** (14 native tests, 60 subtests) into `targets/chebfun-nd` with **0 compile errors**.
   - Achieved **14 / 14 (100.0%) native spin tests passing (60 / 60 subtests)** in `doc/llm/parity_scoreboard_m10_4.md` (with `doc/llm/parity_scoreboard.{md,json}` preserved untouched).
   - Added pure-Python & live MATLAB R2026a parity + adversarial tests in `targets/chebfun-nd/tests/test_spin_parity.py` (verifying 1D KdV `spin`, 2D coupled Gray-Scott `spin2`, 3D Ginzburg-Landau `spin3`, and sphere Allen-Cahn `spinsphere` with both `lirk4` and `imexbdf4` matching MATLAB R2026a to `< 1e-11`).
2. **Part B — Dedicated 2D/3D WebGL Pyodide Playground (`chebfun-pyodide-runner` `0.10.0`):**
   - Built `demo/chebfun_nd_playground.html` (`523.5 KB`) + `demo/chebfun_nd.zip` (`772.8 KB`, 1,020 `.py` files) using full Plotly WebGL (`plotly.js-dist-min@2.35.3`) with parallel lazy fetch of `chebfun_full1d.zip` + `chebfun_nd.zip`, 14 curated 2D/3D/sphere/disk/ball/spin examples (`examples_nd.json`), live `1D ↔ 2D/3D` header cross-links, and dynamic **Mounted Component Versions** tables on both playgrounds.
   - Kept the primary 1D playground `demo/chebfun_playground.html` at **542.5 KB** (strictly `< 600 KB`).
   - Verified all **14 / 14 ND WASM examples**, all **1D `lite` + `full1d` WASM examples**, all **14 / 14 Appendix B WASM checks**, and live HTTP IDE Browser smoke tests on both playgrounds with zero console errors.

## Compiler & Runtime Improvements

### `matlab-backends` (`0.10.0` → `0.11.0`)
- **`Dependent` property descriptors:** Skipped default initialization for `Dependent` class properties and emitted Python `property(get_<prop>[, _prop_set_<prop>])` descriptors while preserving `@chebop`'s stored `set_*` setter semantics.
- **Exact MATLAB anonymous function source capture:** Added `source_text` slicing using `AnonymousFunc.span` + `_normalize_matlab_anon_src` / `_format_matlab_expr` to emit `ml.ml_anon(inner, matlab_src)`, enabling exact MATLAB `func2str()` strings required by `@spinoperator` symbolic operator parsing.
- **Builtins:** Added `"rats"` to `_RUNTIME_BUILTINS` and `"rng"` to `_ZERO_ARG_CALLABLE_BUILTINS`.

### `matlab-runtime-numpy` (`0.12.0` → `0.13.0`)
- **Anonymous introspection & eval:** Added `ml_anon`, `rats`, closure workspace extraction in `functions(fn)` via `inspect.getclosurevars`, exact `func2str` output, dynamic struct field access (`wrk.(names{k})`), colon slice rewriting inside `eval`/`inline`, and `isprop` support for `Dependent` properties.
- **MATLAB 1-arg complex `toeplitz(r)` fix:** Fixed `stdlib.py:toeplitz` to match MATLAB's Hermitian convention (first row = `r`, first column = `[r(1); conj(r(2:end))]`) rather than SciPy's opposite convention. Discovered via live MATLAB R2026a oracle triage on `spinsphere('AC')`, eliminating a sign flip in `Mcossin` and tightening `lirk4` vs `imexbdf4` agreement from `1.65e-10` to `1.07e-11`.
- **Sparse matrix preservation (WASM32 `int32`-safe):** Preserved `scipy.sparse.csc_matrix` across `ml_power(S, p)`, `diag(S)`, `kron`, `round(S, N)` (also adding missing `N`-digit precision support), `lu(S)` (via `splu(..., permc_spec="NATURAL")`), `ml_mrdivide(S, c)`, `ml_rdivide(S, c)`, `fftshift(S)`, `ifftshift(S)`, and `isreal(S)`. This eliminated multi-gigabyte densifications in `@spinop3/discretize` (dropping `test_spin3` from `> 60s` timeout to `4.7s`) and `@spinopsphere`/`@imex` (dropping `test_spinsphere` from `> 120s` timeout to `15.4s`).
- **Regex & string polish:** Fixed `num2str(str)`, `spdiags` single-offset row vectors, and `regexp`/`regexprep` cell-array patterns and MATLAB unmatched literal parentheses (`'diff('`, `',\d*)'`).

## Native M10.4 Spin Scoreboard (`doc/llm/parity_scoreboard_m10_4.md`)

| Suite | Python Pass | Pass Rate | Subtests |
|---|---:|---:|---:|
| `spinop` | 2 / 2 | 100.0% | 6 / 6 |
| `spinop2` | 2 / 2 | 100.0% | 5 / 5 |
| `spinop3` | 2 / 2 | 100.0% | 5 / 5 |
| `spinopsphere` | 2 / 2 | 100.0% | 4 / 4 |
| `spinpref` | 1 / 1 | 100.0% | 8 / 8 |
| `spinpref2` | 1 / 1 | 100.0% | 9 / 9 |
| `spinpref3` | 1 / 1 | 100.0% | 9 / 9 |
| `spinprefsphere` | 1 / 1 | 100.0% | 7 / 7 |
| `spinscheme` | 2 / 2 | 100.0% | 7 / 7 |
| **Total (M10.4)** | **14 / 14** | **100.0%** | **60 / 60** |

## 2D/3D WebGL Playground & CI Artifacts

- **`chebfun-pyodide-runner` (`0.10.0`):** Added `has_nd_overlay()`, `load_nd_overlay()`, full ND symbol table bindings (`chebfun2*`, `chebop2`, `spherefun*`, `diskfun*`, `chebfun3*`, `ballfun*`, `spin*`), `source_text=code` pass-through to `emit_module`, and strict-JSON (`allow_nan=False`) Plotly 2D/3D WebGL `PlotSession` methods (`surf`, `mesh`, `contour`, `contourf`, `pcolor`, `imagesc`, `quiver`, `quiver3`, `slice`, `isosurface`, `plot3` `scatter3d`, `colorbar`, `colormap`, `caxis`/`clim`, `zlim`, `zlabel`, `view`, and ND `plot()` auto-dispatch).
- **Bundle Artifacts (`demo/`):**
  - `demo/chebfun_playground.html` — **542.5 KB** (`lite`, `< 600 KB` budget)
  - `demo/chebfun_full1d.zip` — **873.1 KB** (983 `.py` files)
  - `demo/chebfun_nd_playground.html` — **523.5 KB** (`nd` WebGL HTML shell + `lite` base)
  - `demo/chebfun_nd.zip` — **772.8 KB** (1,020 `.py` files)
- **GitHub Pages (`.github/workflows/pages.yml`):** Updated to stage `index.html`, `chebfun_playground.html`, `chebfun_full1d.zip`, `nd.html`, `chebfun_nd_playground.html`, and `chebfun_nd.zip`.

## Component Versions Verified (`scripts/check_versions.py`)

| Component | Version |
|---|---:|
| `matlab-antlr` | `1.0.0` |
| `matlab-ir` | `0.9.0` |
| `matlab-backends` | `0.11.0` |
| `matlab-runtime-numpy` | `0.13.0` |
| `chebfun-dsl` | `0.9.0` |
| `chebfun-target` | `0.9.0` |
| `chebfun-nd` | `0.5.0` |
| `matlab-oracle` | `0.1.0` |
| `chebfun-pyodide-runner` | `0.10.0` |

## Quality Gate & Verification Summary

- `uv run python scripts/check_versions.py`: **OK** (9 components verified).
- `uv run ruff check packages targets scripts`: **All checks passed**.
- `uv run mypy ...` (41 source files): **0 issues**.
- Full workspace `pytest` (`-m "not matlab"`): **128 passed** (including `targets/chebfun-nd/tests` and `targets/pyodide/tests` wheel purity + all 3 Node.js WASM verification suites).
- Live MATLAB R2026a parity (`test_spin_parity_against_matlab_r2026a`): **PASSED** (`< 1e-11` agreement across 1D KdV `spin`, 2D Gray-Scott `spin2`, and sphere Allen-Cahn `spinsphere` `lirk4` & `imexbdf4`).
- Live HTTP IDE Browser smoke tests: **PASSED** on both `demo/chebfun_nd_playground.html` (WebGL 3D `chebfun2` + `spherefun`, live versions table, error & recovery, split-view & desktop) and `demo/chebfun_playground.html` (`lite` boot, cross-link `1D ↔ 2D/3D`, live versions table, zero console errors).
- Repository hygiene: `vendor/chebfun` clean, `doc/llm/parity_scoreboard.{md,json}` untouched, compiler timeline regenerated (`doc/llm/compiler_change_timeline.{md,json}`).

