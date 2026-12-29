# Milestone 10 Implementation Plan — Semantic Versioning, Multidimensional Chebfun (`chebfun-nd`), and 2D/3D WebGL Playground

> **Approved decisions (2026-12-29):**
> 1. **Semantic Versioning:** Independent per-component SemVer (`matlab-antlr` `1.0.0`, core toolchain & `chebfun-target` `0.9.0`, new `chebfun-nd` `0.1.0`, `chebfun-pyodide-runner` `0.9.0`) exposed via Pyodide-safe `_version.py` (`__version__`) and verified by an automated consistency check.
> 2. **Packaging & Phasing:** Separate optional workspace package `targets/chebfun-nd` (`chebfun_nd`) rolled out across 5 sub-milestone PRs (`M10.0` SemVer/infra → `M10.1` 2D → `M10.2` Sphere/Disk → `M10.3` 3D/Ball → `M10.4` Spin + 2D/3D WebGL Playground), keeping `targets/chebfun` strictly 1D.
> 3. **Browser Demo Deployment:** Dedicated 2D/3D WebGL playground (`demo/chebfun_nd_playground.html` / GitHub Pages `nd.html`) using full Plotly.js WebGL + lazy `chebfun_full1d.zip` & `chebfun_nd.zip` overlays, linked from the 1D playground header while keeping `demo/chebfun_playground.html` strictly `< 600 KB` on `plotly-basic.min.js`.

---

## Goal Description

Following completion of Milestones 1–9 and the *Exploring ODEs* full-book corpus (**100/100** Appendix B parity against MATLAB R2026a, **82.2%** full-book corpus pass rate, **455/595** native 1D Chebfun tests, and a `< 600 KB` `lite` + lazy `full1d` Pyodide browser playground), this plan kicks off **Milestone 10** from [IMPLEMENTATION_PLAN_DAY_02.md](../../IMPLEMENTATION_PLAN_DAY_02.md) with three coordinated goals:

1. **Introduce independent per-component Semantic Versioning (SemVer) first** across all workspace packages, generated manifests, and the Pyodide playground so every library, overlay archive, and deployed HTML artifact carries an explicit, machine-verified version.
2. **Translate Chebfun's multidimensional subsystems (27 classes, ~1,069 `.m` files, 486 native tests)** into a **separate optional workspace package** (`targets/chebfun-nd`, importable as `chebfun_nd`) via a clean phased rollout (`M10.0 → M10.4`), keeping the 1D `chebfun-target` package lean and untouched.
3. **Deploy a dedicated 2D/3D WebGL browser playground** (`demo/chebfun_nd_playground.html` / GitHub Pages `nd.html`) backed by full Plotly.js WebGL (`plotly-2.35.3.min.js`) and lazy-loaded `chebfun_full1d.zip` + `chebfun_nd.zip` overlays, linked from the 1D playground header while preserving the 1D `lite` HTML strictly `< 600 KB` on `plotly-basic.min.js`.

---

## Component Semantic Versioning Baseline (Phase M10.0)

| Component | Path | Proposed Initial Version | Rationale |
|---|---|---:|---|
| `matlab-antlr` | [`packages/matlab-antlr`](../../packages/matlab-antlr) | **`1.0.0`** | 3,435/3,435 (100%) Chebfun parse rate; 0 grammar edits since Day 1. |
| `matlab-ir` | [`packages/matlab-ir`](../../packages/matlab-ir) | **`0.9.0`** | Feature-complete for 1D OOP/IR (0 edits on Day 4); pre-1.0 pending M10 `Dependent` properties if needed. |
| `matlab-backends` | [`packages/matlab-backends`](../../packages/matlab-backends) | **`0.9.0` → `0.10.0`** | Manifest-driven NumPy + JAX emitters; bumped to `0.10.0` once `extends` lands in M10.0. |
| `matlab-runtime-numpy` | [`packages/matlab-runtime-numpy`](../../packages/matlab-runtime-numpy) | **`0.9.0`** | Pure-Python NumPy/SciPy + Array-API 2023.12 runtime; bumped per minor ND stdlib expansion (`0.10.0`–`0.12.0`). |
| `matlab-oracle` | [`packages/matlab-oracle`](../../packages/matlab-oracle) | **`0.9.0`** | Stable MATLAB R2026a Engine test harness. |
| `chebfun-dsl` | [`packages/chebfun-dsl`](../../packages/chebfun-dsl) | **`0.9.0`** | Linear/nonlinear/eigenvalue YAML+Python DSL on NumPy & JAX. |
| `chebfun-target` | [`targets/chebfun`](../../targets/chebfun) | **`0.9.0`** | Full 1D Chebfun core (35 classes, 83 root funcs, 100/100 Appendix B). |
| `chebfun-nd` *(new)* | `targets/chebfun-nd` | **`0.1.0`** | New optional 2D/3D/geometry/spin package (`0.1.0` scaffold → `0.2.0` 2D → `0.3.0` Sphere/Disk → `0.4.0` 3D/Ball → `0.5.0` Spin). |
| `chebfun-pyodide-runner` | [`targets/pyodide`](../../targets/pyodide) | **`0.9.0`** | 1D `lite` + `full1d` playground; bumped to `0.10.0` with 2D/3D `nd.html` release. |

> **Pyodide-Safe Version Exposure:** Because Pyodide zip bundles extract source trees directly into `/workspace` without `.dist-info` metadata, every package defines a pure-Python `_version.py` (`__version__ = "X.Y.Z"`) re-exported from `__init__.py`. An automated check (`scripts/check_versions.py` + `packages/matlab-backends/tests/test_component_versions.py`) enforces exact agreement between every `pyproject.toml`, `targets/pyodide/package.json`, and its corresponding `_version.py`.

---

## Architecture Overview

```mermaid
flowchart TD
    subgraph Compiler["Toolchain (packages/*)"]
        ANTLR["matlab-antlr 1.0.0"]
        IR["matlab-ir 0.9.0"]
        BACK["matlab-backends 0.10.0<br/>(manifest extends)"]
        RT["matlab-runtime-numpy 0.9.x+<br/>(fft2/fftn, qz, sph2cart, legendre)"]
        ANTLR --> IR --> BACK
    end

    subgraph Targets["Translated Pure-Python Targets"]
        M8["chebfun-target 0.9.0<br/>chebfun_target.translated<br/>(35 1D classes, 83 root funcs)"]
        M10["chebfun-nd 0.1.0 -> 0.5.0<br/>chebfun_nd.translated<br/>(27 ND classes, 11 root funcs)"]
        BACK -->|chebfun_m8.yaml| M8
        BACK -->|chebfun_m10.yaml<br/>extends: chebfun_m8.yaml| M10
        M10 -->|imports 1D classes/prefs| M8
        M8 --> RT
        M10 --> RT
    end

    subgraph Pages["GitHub Pages Deployment (demo/ -> _site/)"]
        P1D["index.html / chebfun_playground.html<br/>(< 600 KB lite + plotly-basic.min.js)"]
        PND["nd.html / chebfun_nd_playground.html<br/>(compact loader + plotly-2.35.3.min.js WebGL)"]
        Z1D["chebfun_full1d.zip (~872 KB)"]
        ZND["chebfun_nd.zip (~1.0 MB)"]
        P1D -.->|lazy on full1d/IVP| Z1D
        PND -.->|lazy on boot/run| Z1D
        PND -.->|lazy on boot/run| ZND
        P1D <-->|header switcher| PND
    end
```

### Sub-Milestone Phasing & Branch Strategy

Each phase lands as its own feature branch and PR off `main` with passing `ruff`, strict `mypy`, `pytest`, MATLAB R2026a parity scoreboard deltas, and chronological `doc/llm/YYYYMMDD_NN_<topic>.md` logs:

| Sub-Milestone | Branch | Scope | Native Chebfun Tests Added |
|---|---|---|---:|
| **M10.0** | `milestone-10/0-semver-and-nd-scaffold` | Per-component SemVer (`_version.py`, tests, policy), manifest `extends`, `cheb2Prefs`/`cheb3Prefs`, `targets/chebfun-nd` scaffold | — (infra + version tests) |
| **M10.1** | `milestone-10/1-chebfun2-and-chebop2` | `@separableApprox`, `@chebfun2`, `@chebfun2v`, `@chebop2`, `@adchebfun2` + 2D runtime stdlib (`fft2`, `qz`, `lyap`, `contourc`, `pol2cart`, `fzero`) | **145** (`chebfun2` 75, `chebfun2v` 40, `chebop2` 30) |
| **M10.2** | `milestone-10/2-spherefun-and-diskfun` | `@spherefun`, `@spherefunv`, `@diskfun`, `@diskfunv` + spherical/polar stdlib (`sph2cart`, `cart2sph`, `legendre`) | **135** (`spherefun` 41, `spherefunv` 23, `diskfun` 47, `diskfunv` 24) |
| **M10.3** | `milestone-10/3-chebfun3-and-ballfun` | `@chebfun3`, `@chebfun3t`, `@chebfun3v`, `@ballfun`, `@ballfunv` + 3D tensor runtime (`fftn`, `ifftn`, `interp3`, ND indexing audit) | **192** (`chebfun3` 82, `chebfun3t` 7, `chebfun3v` 29, `ballfun` 49, `ballfunv` 25) |
| **M10.4** | `milestone-10/4-spin-and-nd-playground` | `@spin*` / `@expinteg` / `@imex` (`Dependent` `get.*`, `functions()`/`func2str`) + dedicated 2D/3D WebGL playground (`nd.html`, `chebfun_nd.zip`, 2D/3D `PlotSession`, Pages CI, WASM & browser smoke tests) | **14** (`spinop*` 8, `spinpref*` 4, `spinscheme` 2) + WASM ND suite |

---

## Proposed Changes

---

### Phase M10.0 — Component Semantic Versioning, Manifest `extends`, & `targets/chebfun-nd` Scaffolding

#### [MODIFY] [`pyproject.toml`](../../pyproject.toml)
- Add `"targets/chebfun-nd"` to `[tool.uv.workspace].members` and `chebfun-nd = { workspace = true }` to `[tool.uv.sources]`.
- Add `"targets/chebfun-nd/src"` to `[tool.mypy].mypy_path` and add `"chebfun_nd.translated"`, `"chebfun_nd.translated.*"` to `ignore_missing_imports` overrides (matching `chebfun_target.translated`).

#### [MODIFY] Component `pyproject.toml`, `package.json`, and `__init__.py` + [NEW] `_version.py` per package
Update versions and add `_version.py` (re-exported as `__version__`) across all workspace components:
- `packages/matlab-antlr/pyproject.toml` (`1.0.0`) + `matlab_antlr/_version.py` & `__init__.py`
- `packages/matlab-ir/pyproject.toml` (`0.9.0`) + `matlab_ir/_version.py` & `__init__.py`
- `packages/matlab-backends/pyproject.toml` (`0.10.0`) + `matlab_backends/_version.py` & `__init__.py`
- `packages/matlab-runtime-numpy/pyproject.toml` (`0.9.0`) + `matlab_runtime_numpy/_version.py` & `__init__.py`
- `packages/matlab-oracle/pyproject.toml` (`0.9.0`) + `matlab_oracle/_version.py` & `__init__.py`
- `packages/chebfun-dsl/pyproject.toml` (`0.9.0`) + `chebfun_dsl/_version.py` & `__init__.py`
- `targets/chebfun/pyproject.toml` (`0.9.0`) + `chebfun_target/_version.py` & `__init__.py`
- `targets/pyodide/package.json` (`0.9.0`) + `targets/pyodide/src/chebfun_playground_runtime.py` (`__version__ = "0.9.0"` + `get_component_versions() -> dict[str, str]`)

#### [NEW] `scripts/check_versions.py` & `packages/matlab-backends/tests/test_component_versions.py`
- Parse every workspace `pyproject.toml` (`tomllib`) and `targets/pyodide/package.json`, validate strict SemVer (`MAJOR.MINOR.PATCH` with optional prerelease/build), and assert exact agreement with each Python module's `__version__`.
- Support `--print-table` to emit a clean Markdown version summary for release notes and `doc/VERSIONING.md`.

#### [NEW] `doc/VERSIONING.md`
- Document per-component SemVer rules (`PATCH` / `MINOR` / `MAJOR` criteria for compiler, runtime, translated targets, and playground bundles), tag naming (`<component>/vX.Y.Z` for component releases, `vX.Y.Z` for coordinated milestones), and generated `translated/__init__.py` version provenance stamps.

#### [MODIFY] [`packages/matlab-backends/src/matlab_backends/manifest.py`](../../packages/matlab-backends/src/matlab_backends/manifest.py)
Add cross-package manifest composition (`extends`) and provenance version metadata:
- Add `extends: tuple[Path, ...] = ()` to `TranslationManifest` (resolved relative to the manifest directory or `repo_root`).
- In `_build_symbol_registry(manifest)`, recursively load parent manifests in `extends` first and seed `sym_reg`, `base_imports`, `class_names`, and `external_func_names` with all parent classes, root functions, and `external_symbols` pointing to the parent's `output_package` (e.g., `chebfun_target.translated.*`).
- Stamp `__manifest_name__`, `__compiler_version__` (`matlab_backends.__version__`), and `__runtime_min_version__` into generated `translated/__init__.py`.
- Keep `run_manifest` translating **only** the classes, root functions, and tests declared in the child manifest (zero duplication of 1D files).

#### [MODIFY] [`targets/chebfun/src/chebfun_target/prefs.py`](../../targets/chebfun/src/chebfun_target/prefs.py)
Add `cheb2Prefs` and `cheb3Prefs` structs to `chebfunpref._factory_dict()` matching `vendor/chebfun/@chebfunpref/chebfunpref.m` lines 730–741:
```python
"cheb2Prefs": ml.MatlabStruct(
    chebfun2eps=float(2.0**-52),
    maxRank=513,
    sampleTest=1,
),
"cheb3Prefs": ml.MatlabStruct(
    constructor="chebfun3f",
    chebfun3eps=float(2.0**-52),
    maxRank=128,
    sampleTest=1,
),
```

#### [NEW] `targets/chebfun-nd/` package scaffold
- `targets/chebfun-nd/pyproject.toml` (`name = "chebfun-nd"`, `version = "0.1.0"`, pure Python depending on `matlab-runtime-numpy`, `chebfun-target`, `uv_build` backend).
- `targets/chebfun-nd/src/chebfun_nd/_version.py` (`__version__ = "0.1.0"`).
- `targets/chebfun-nd/src/chebfun_nd/__init__.py` & `api.py` (exports `__version__`, `has_nd_translated()`, lazy accessors for ND classes).
- `targets/chebfun-nd/tests/test_nd_scaffold.py` (pure-Python import, version consistency, coexistence with `chebfun_target`).

---

### Phase M10.1 — 2D Core (`@separableApprox`, `@chebfun2`, `@chebfun2v`, `@chebop2`, `@adchebfun2`)

#### [MODIFY] `packages/matlab-runtime-numpy/src/matlab_runtime_numpy/` (`stdlib.py`, `builtins.py`, `context.py`, `__init__.py`, `_version.py` → `0.10.0`)
- **2D FFTs:** `fft2`, `ifft2` (with MATLAB `(m, n)` padding/truncation semantics).
- **Generalized Schur & matrix equations (used by `@chebop2`):** `qz`, `ordqz`, `ordschur`, `rsf2csf`, `lyap`, `dlyap` (via `scipy.linalg`), plus `sylvester` multi-output/complex checks.
- **Coordinate & array utilities:** `pol2cart`, `cart2pol`, `repelem`, `interp2`.
- **Optimization, rootfinding & contouring:** `fzero`, `fminbnd`, `fminsearch`, and pure-NumPy `contourc` (zero `matplotlib` dependency for Pyodide purity).
- **OOP dispatch verification:** Verify `InferiorClasses = {?chebfun2}` on `@adchebfun2`, `subsref`/`subsasgn`, and `varargout{1:nargout}` (108 occurrences).

#### [NEW] `packages/matlab-backends/manifests/chebfun_m10.yaml` (Stage 1)
- `extends: [packages/matlab-backends/manifests/chebfun_m8.yaml]`
- `classes`: `separableApprox`, `chebfun2`, `chebfun2v`, `adchebfun2`, `chebop2`
- `root_functions`: `chebfun2eps.m`, `chebpts2.m`, `paduapts.m`, `randnfun2.m`
- `test_suites`: `tests/chebfun2`, `tests/chebfun2v`, `tests/chebop2` (145 native test files).

#### [MODIFY] `targets/chebfun-nd/` (`_version.py` → `0.2.0`, `pyproject.toml`, `api.py`, `tests/test_2d_parity.py`)
- Isolated translation + parallel parity scoreboard (`>= 85%` non-plotting pass target, 0 compile errors) + live MATLAB R2026a parity & adversarial regressions.

---

### Phase M10.2 — Spherical & Disk Geometry (`@spherefun`, `@spherefunv`, `@diskfun`, `@diskfunv`)

#### [MODIFY] `packages/matlab-runtime-numpy/src/matlab_runtime_numpy/` (`stdlib.py`, `__init__.py`, `_version.py` → `0.11.0`)
- Add `sph2cart`, `cart2sph` (MATLAB `(az, elev, r)` convention) and `legendre(n, X, norm)` (`'unnorm'`, `'sch'`, `'norm'` via `scipy.special.lpmv` verified against MATLAB R2026a).

#### [MODIFY] `packages/matlab-backends/manifests/chebfun_m10.yaml` (Stage 2)
- Append `spherefun`, `spherefunv`, `diskfun`, `diskfunv`, root functions `randnfunsphere.m`, `randnfundisk.m`, and 4 test suites (135 native tests).

#### [MODIFY] `targets/chebfun-nd/` (`_version.py` → `0.3.0`, `api.py`, `tests/test_geometry_parity.py`)
- Re-translate in isolated subprocess, hit `>= 85%` non-plotting pass rate (0 compile errors), and verify spherical harmonics, Poisson/Helmholtz on sphere & disk, and vector calculus against MATLAB R2026a.

---

### Phase M10.3 — 3D Cuboids & Unit Ball (`@chebfun3`, `@chebfun3t`, `@chebfun3v`, `@ballfun`, `@ballfunv`)

#### [MODIFY] `packages/matlab-runtime-numpy/src/matlab_runtime_numpy/` (`array.py`, `stdlib.py`, `__init__.py`, `_version.py` → `0.12.0`)
- Audit and harden 3D/ND column-major array semantics (`ml_array`, `ml_get`, `ml_set`, `ml_reshape`, `ml_size`, `ml_ndims`, `ml_cat`, `ml_permute`, `ml_ipermute`, `ml_shiftdim`, `ml_squeeze`, `ml_flip`, `ml_sub2ind`, `ml_ind2sub`) including 3D slice assignment `A(:, :, k) = ...` and `int32` WASM32 index safety.
- Add `fftn`, `ifftn`, `interp3`.

#### [MODIFY] `packages/matlab-backends/manifests/chebfun_m10.yaml` (Stage 3)
- Append `chebfun3`, `chebfun3t`, `chebfun3v`, `ballfun`, `ballfunv`, root functions `chebfun3eps.m`, `chebpts3.m`, and 5 test suites (192 native tests).

#### [MODIFY] `targets/chebfun-nd/` (`_version.py` → `0.4.0`, `api.py`, `tests/test_3d_parity.py`)
- Re-translate, target `>= 80%` pass rate across 3D/ball suites (0 compile errors), and add MATLAB R2026a parity & adversarial tests (`chebfun3f` & `'classic'`, `sum3`, `grad`/`div`/`curl`, `ballfun.solharm`).

---

### Phase M10.4 — Time-Dependent PDEs (`@spin*`) & Dedicated 2D/3D WebGL Playground (`nd.html`)

#### Part A: `@spin*` Compiler/Runtime Support & Translation
- **`Dependent` properties (`get.*` / `set.*`):** Emit Python `@property` getters/setters in `class_emitter.py` for MATLAB `get.<Prop>` / `set.<Prop>` methods (used by `@spinoperator` for `numVars`, `nonlinearPartCoeffs`, `nonlinearPartVals`).
- **`functions(fn)` & `func2str(fn)` closure introspection:** Attach original MATLAB source strings on emitted anonymous lambdas (`NumpyBackendVisitor`) and implement `ml.functions(fn)` returning `workspace` closure variables via `inspect.getclosurevars(fn)`.
- Append 13 spin classes (`spinpreference`, `spinpref*`, `spinscheme`, `expinteg`, `imex`, `spinoperator`, `spinop*`), 5 root functions (`spin.m`, `spin2.m`, `spin3.m`, `spinsphere.m`, `spincomp.m`), and 9 test suites (14 tests) to `chebfun_m10.yaml`; bump `chebfun-nd` to `0.5.0`.

#### Part B: Dedicated 2D/3D WebGL Pyodide Playground (`nd.html`)
- **[`targets/pyodide/src/chebfun_playground_runtime.py`](../../targets/pyodide/src/chebfun_playground_runtime.py):** Bump to `0.10.0`, add `get_component_versions()`, `load_nd_overlay()`, ND symbol table bindings, and strict-JSON (`allow_nan=False`) Plotly 2D/3D `PlotSession` methods (`surf`, `mesh`, `contour`, `contourf`, `pcolor`/`imagesc`, `quiver`/`quiver3`, `slice`, `isosurface`, plus `plot()` auto-dispatch for `chebfun2`, `spherefun`, `diskfun`, `chebfun3`, `ballfun`).
- **`targets/pyodide/demo/template_nd.html` & `examples_nd.json`:** Dedicated 2D/3D playground loading `plotly-2.35.3.min.js` (WebGL) + parallel lazy fetch of `chebfun_full1d.zip` & `chebfun_nd.zip`, header link switcher (`1D Playground` ↔ `2D / 3D Playground`), dynamic component version table in **About**, and 10–12 curated 2D/3D/sphere/disk/ball/spin examples + `ND Scratchpad`.
- **[`targets/pyodide/demo/template.html`](../../targets/pyodide/demo/template.html):** Add `2D / 3D ↗` header link and component version display in **About** (keeping `demo/chebfun_playground.html` strictly `< 600 KB`).
- **[`targets/pyodide/scripts/build_demo_html.py`](../../targets/pyodide/scripts/build_demo_html.py):** Support `--profile lite | full1d | nd | all`, emitting `demo/chebfun_nd_playground.html` + `demo/chebfun_nd.zip` alongside the 1D bundles.
- **[`.github/workflows/pages.yml`](../../.github/workflows/pages.yml):** Stage `index.html`, `chebfun_playground.html`, `chebfun_full1d.zip`, `nd.html`, `chebfun_nd_playground.html`, and `chebfun_nd.zip`.
- **`targets/pyodide/run_nd_examples_pyodide.mjs`:** Node.js Pyodide WASM verifier covering all curated 2D/3D examples.

---

## Verification Plan

### Automated Verification
1. **Version & Manifest Integrity (M10.0+):**
   ```bash
   uv run python scripts/check_versions.py && \
   uv run pytest packages/matlab-backends/tests/test_component_versions.py -v
   ```
2. **Isolated Manifest Translation & Parallel Parity Scoreboard (M10.1–M10.4):**
   ```bash
   uv run python -c "
   from pathlib import Path
   from matlab_backends import load_manifest, run_manifest
   m = load_manifest(Path('packages/matlab-backends/manifests/chebfun_m10.yaml'), repo_root=Path('.'))
   run_manifest(m, translate_tests=True, verbose=False)
   " && \
   uv run python targets/chebfun/scripts/run_parity_scoreboard.py \
     --manifest packages/matlab-backends/manifests/chebfun_m10.yaml \
     --skip-translate --workers 6
   ```
3. **Full Workspace Quality Gate:**
   ```bash
   uv run ruff check packages targets scripts && \
   uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src \
     packages/matlab-backends/src packages/chebfun-dsl/src \
     targets/chebfun/src targets/chebfun-nd/src targets/pyodide/src \
     targets/pyodide/scripts/build_demo_html.py && \
   uv run pytest packages/matlab-ir packages/matlab-backends \
     packages/matlab-runtime-numpy packages/chebfun-dsl \
     targets/chebfun/tests/test_translated_pure_python.py \
     targets/chebfun/tests/test_oop_and_adversarial.py \
     targets/chebfun/tests/exploring_odes/test_appendix_b.py \
     targets/chebfun/tests/exploring_odes/test_book_regressions.py \
     targets/chebfun-nd/tests \
     targets/pyodide/tests -q
   ```
4. **Pyodide Modular Bundles & Node.js WASM Checks (M10.4):**
   ```bash
   uv run python targets/pyodide/scripts/build_demo_html.py --profile lite && \
   uv run python targets/pyodide/scripts/build_demo_html.py --profile nd && \
   node targets/pyodide/run_demo_examples_pyodide.mjs && \
   node targets/pyodide/run_appendix_b_pyodide.mjs && \
   node targets/pyodide/run_nd_examples_pyodide.mjs
   ```

### Live Browser Verification (M10.4)
Serve `demo/` over local HTTP (`python3 -m http.server 8000 --directory demo`) and verify both `chebfun_playground.html` (1D) and `chebfun_nd_playground.html` (2D/3D) across desktop (`>= 960px`), split-view (`680px–959px`), and mobile (`< 680px`) viewports (boot, lazy overlay loads, interactive WebGL 3D rotation, edit + re-run, error + recovery, header cross-linking, and clean `vendor/chebfun` git status).
