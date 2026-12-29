---
name: pyodide-playground-release
description: >-
  Rebuild the modular Pyodide WebAssembly browser playground (lite < 600 KB HTML
  + lazy full1d zip overlay), run Node.js Pyodide WASM numerical and Appendix B
  verifications, and perform a live HTTP browser UI smoke test across desktop,
  split-view, and mobile viewports. Use after editing targets/pyodide/,
  targets/chebfun/src/chebfun_target/, or packages/matlab-runtime-numpy/.
---

# Pyodide Playground Build, WASM & Browser Smoke-Test Runbook

> **Pre-flight:** Consult `python-tools` (`get_python_environment`) before Python commands. When checking the live UI in a browser, load `ide-browser` (or `chrome-devtools-cli` if Chrome is specifically requested).

## 1. Rebuild Modular Bundles (`lite` < 600 KB + `full1d` Overlay)

```bash
uv run python targets/pyodide/scripts/build_demo_html.py --profile lite
```

Verify the build output confirms:
- `demo/chebfun_playground.html` is **strictly `< 600 KB`** (uses lossless tokenize-based comment stripping + CSS compaction).
- `demo/chebfun_full1d.zip` is emitted alongside it in `demo/`.
- In `targets/pyodide/demo/examples.json`, `playground_scratchpad` remains `"profile": "full1d"` so pasted textbook IVPs/piecewise snippets do not hit `lite` limitations.

## 2. Run Node.js Pyodide WASM & Pure-Python Wheel Tests

Run both WASM verification scripts and the Pyodide pytest suite (catches WASM32 `int64 -> int32` casts, missing lazy imports, and wheel purity regressions):

```bash
node targets/pyodide/run_demo_examples_pyodide.mjs && \
node targets/pyodide/run_appendix_b_pyodide.mjs && \
uv run pytest targets/pyodide/tests -v
```

Confirm:
- All `lite` MATLAB + YAML examples pass on the embedded `lite` zip alone.
- Unsupported `lite` examples (e.g., IVPs, piecewise ops) report `needs_full1d=true` rather than returning garbage.
- Lazy-loading `demo/chebfun_full1d.zip` hot-upgrades `chebfun_target.translated` (calling `refresh_exports()`) and passes all `full1d` examples and all **14 / 14** Appendix B WASM checks.

## 3. Live Browser UI Smoke Check Over HTTP

Node.js Pyodide tests do **not** exercise the DOM, CSS breakpoints, or Plotly updates. Always serve `demo/` over HTTP (required so `fetch('chebfun_full1d.zip')` succeeds — do not test `full1d` over `file://`):

```bash
python3 -m http.server 8000 --directory demo
```

Open `http://localhost:8000/chebfun_playground.html` (using the `ide-browser` skill or Chrome) and verify:
1. **Boot & initial plot:** Playground reaches `Ready` and renders the initial SVG plot cleanly.
2. **Edit & re-run (Plotly `_fullLayout` check):** Edit the MATLAB snippet (e.g., change frequency/amplitude) and click **Run**; confirm the plot actually updates.
3. **Auto `lite` -> `full1d` upgrade:** Select a `full1d` example or `Scratchpad` and run an IVP / piecewise snippet; confirm `chebfun_full1d.zip` lazy-loads and renders without console/JSON errors.
4. **Error & recovery:** Run invalid syntax or a singular ODE, confirm a clear error appears, then run a valid snippet and confirm clean recovery.
5. **Responsive viewports:** Check mobile (`< 680px`, opens on **About** tab with live-booting CTA), Chrome 50/50 split-view (`680px–959px`, compact two-pane Code + Plot), and desktop (`>= 960px`).

Shut down the temporary HTTP server when finished.

## 4. Deployment Note

Merging updated `demo/chebfun_playground.html` and `demo/chebfun_full1d.zip` to `main` automatically deploys `https://mattmcd.github.io/chebfun_translation/` via `.github/workflows/pages.yml`.
