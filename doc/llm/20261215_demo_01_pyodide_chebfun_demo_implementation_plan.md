# Single-HTML Pyodide Demo: Chebfun Guide & *Exploring ODEs* Playground

## Goal Description

Build a **single self-contained HTML file** (`demo/chebfun_playground.html`, generated reproducibly by a build script) that runs our **real MATLAB-to-Python toolchain** (`matlab-antlr` -> `matlab-ir` -> `matlab-backends` -> `matlab-runtime-numpy` -> `targets/chebfun` -> `chebfun-dsl`) entirely inside **Pyodide WebAssembly** in the browser—with zero backend server.

Users can explore curated examples from the **Chebfun Guide** (Chapters 1–4, 7) and Trefethen's ***Exploring ODEs***, tweak parameters with touch-friendly sliders, or type custom MATLAB/Chebfun code (or YAML DSL ODE specs) and immediately visualize plots, scalar outputs, and the generated Python/IR code on both **desktop** and **mobile** devices.

---

## Architecture Overview

```mermaid
flowchart LR
    UI["Single HTML UI (Desktop Split / Mobile Tabs)"] -->|"MATLAB/YAML code + slider params"| Worker["Pyodide WebAssembly Runtime (Web Worker)"]
    Bundle["Embedded Base64 Zip (~248 KB: antlr4 + all 6 packages)"] -->|"Extracted to /workspace"| Worker
    Worker -->|"1. Parse & Lower"| Compiler["matlab-antlr -> matlab-ir -> NumpyBackendVisitor"]
    Compiler -->|"2. Execute"| Runtime["matlab-runtime-numpy + targets/chebfun + chebfun-dsl"]
    Runtime -->|"3. JSON: stdout, figures, metrics, generated Python"| UI
    UI -->|"Render"| Plot["Interactive Plotly.js Chart (Touch Zoom/Pan/Semilogy)"]
```

- **Embedded Base64 Zip:** All `.py` files across `antlr4-python3-runtime` and all 6 workspace packages compress to ~248 KB (~331 KB base64), avoiding `micropip`/PyPI round-trips at startup. Only Pyodide (`numpy`, `scipy`, `pyyaml`) and `plotly-basic` are loaded from jsDelivr CDN.
- **Inline Web Worker with Main-Thread Fallback:** Keeps UI responsive during Pyodide boot and solves over HTTP(S), and automatically falls back to main-thread execution if opened directly via `file://`.

---

## Key UX & Design Decisions

1. **Mobile-First UX**
   - **Responsive layout:** Desktop (`>= 900px`) uses a 2-column split view (Editor + Console left; Interactive Plot + Generated Python / YAML tabs right). Mobile (`< 900px`) uses a full-width segmented tab bar (**Plot** | **Code** | **Console** | **Python** | **YAML**) with a sticky **Run ▶** button that auto-switches to **Plot** with compact scalar badges below the chart.
   - **Interactive Parameter Sliders:** Curated examples (boundary-layer $\varepsilon$, oscillator $\omega$, Runge sharpness $\alpha$, Airy $\varepsilon$) expose touch sliders directly above the plot that live-update the MATLAB snippet and re-solve smoothly.
   - **MATLAB Touch Accessory Bar:** Horizontally scrollable quick-key strip (`@(x)`, `.*`, `.^`, `'`, `[0, pi]`, `chebfun(`, `chebop(`, `diff(`, `sum(`, `roots(`, `plot(`, `\`) right above the editor.
2. **Plotting:** Plotly.js (`plotly-basic.min.js`) via CDN for pinch-zoom, pan, touch hover tooltips, `semilogy` (`plotcoeffs`), multi-trace `hold on`, and root/extrema scatter markers (`'ro'`, `'gs'`).
3. **Dual MATLAB + Optional YAML Mode:** Primary MATLAB interface (including `chebop` syntax) plus an optional YAML DSL tab for *Exploring ODEs* examples.

---

## Proposed Changes

### Component 1: Chebfun Guide & `chebop` Vertical-Slice Extensions (`targets/chebfun`)
- [translate_chebfun_slice.py](../../packages/matlab-backends/scripts/translate_chebfun_slice.py): add `@chebtech/cumsum.m` to the machine-translated vertical slice.
- [chebtech2.py](../../targets/chebfun/src/chebfun_target/chebtech2.py): wire translated `cumsum`, add `roots()`, `chebcoeffs()`, and `minandmax()`.
- [chebfun.py](../../targets/chebfun/src/chebfun_target/chebfun.py): support `chebfun('x', [a, b])`, string expressions, elementwise arithmetic/ufuncs (`sin`, `cos`, `tan`, `exp`, `log`, `sqrt`, `abs`, `./`, `.^`), plus `cumsum`, `roots`, `min`, `max`, `minandmax`, `norm`, `mean`, `chebcoeffs`.
- `targets/chebfun/src/chebfun_target/chebop.py`: MATLAB-compatible `chebop(a, b)` wrapper lifting `L.op`, `L.lbc`, `L.rbc`, and `L \ rhs` onto `chebfun_dsl.SpectralSolve`.

### Component 2: Browser Plot Capture & Live MATLAB/YAML REPL Runtime (`targets/pyodide`)
- [array.py](../../packages/matlab-runtime-numpy/src/matlab_runtime_numpy/array.py) & [builtins.py](../../packages/matlab-runtime-numpy/src/matlab_runtime_numpy/builtins.py): delegate operators and math/Chebfun builtins to `MatlabObject` methods when given `Chebfun`/`chebop` operands.
- `targets/pyodide/src/chebfun_playground_runtime.py`: in-Pyodide engine compiling MATLAB via `matlab-antlr -> matlab-ir -> matlab-backends`, executing with stdout & unsuppressed-expression display capture, capturing `plot`/`plotcoeffs`/`semilogy`/`hold`/`title`/`xlabel`/`ylabel`/`legend`/`grid`/`xlim`/`ylim` into Plotly traces, and supporting `run_yaml_ode(...)`.

### Component 3: Single-HTML Responsive Playground & Build Script (`targets/pyodide` & `demo/`)
- `targets/pyodide/demo/template.html`: responsive mobile + desktop playground with 9 curated examples across Chebfun Guide (Ch. 1–4) and *Exploring ODEs* (Ch. 7 / BVPs), parameter sliders, touch quick-keys, Plotly visualization, and Generated Python / YAML tabs.
- `targets/pyodide/scripts/build_demo_html.py`: bundles all pure-Python workspace packages + `antlr4` into base64 zip and builds `demo/chebfun_playground.html`.

---

## Verification Plan

### Automated Tests
1. `uv run pytest targets/chebfun packages/matlab-runtime-numpy packages/chebfun-dsl -v`: verify `cumsum`, `roots`, `minandmax`, `norm`, ufuncs, and `chebop` against exact analytical solutions and MATLAB R2026a (`rtol=1e-12, atol=1e-12`).
2. `uv run pytest targets/pyodide/tests/test_pyodide.py -v`: build `demo/chebfun_playground.html`, verify embedded bundle integrity, and execute all 9 curated MATLAB examples + YAML ODE runner inside Pyodide WebAssembly.
3. `uv run ruff check packages/ targets/` and `uv run mypy` (`--strict`) across all workspace packages and targets.

### Manual Verification
Serve locally via `python3 -m http.server 8000` and test `http://localhost:8000/demo/chebfun_playground.html` at desktop (`1440x900`) and mobile (`390x844`) viewports.
