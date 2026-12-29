---
name: chebfun-verify-and-oracle
description: >-
  Run numerical oracle triage against live MATLAB R2026a, re-translate Chebfun
  manifests in an isolated subprocess, run parallel native Chebfun and Exploring
  ODEs parity scoreboards, pre-check new MATLAB subsystems before onboarding,
  and execute the full workspace quality gate. Use when investigating numerical
  discrepancies, editing the compiler/runtime/manifests, onboarding new
  @ClassName trees, or verifying a PR.
---

# Chebfun Verification, Manifest Translation & MATLAB Oracle Runbook

> **Pre-flight:** Consult the `python-tools` skill (`get_python_environment`) before running Python commands, and remember macOS sandbox limits: `matlabengine`, `git`, and `gh` require unsandboxed execution if sandboxed runs fail.

## 1. Triage Numerical Discrepancies Against Live MATLAB R2026a First

Before assuming a failure is a Python translation bug, check upstream `vendor/chebfun` in live MATLAB R2026a using `MatlabOracleSession` (`packages/matlab-oracle/src/matlab_oracle/engine.py`; engine handle is `oracle.eng`):

```bash
uv run python -c "
from matlab_oracle.engine import MatlabOracleSession
with MatlabOracleSession() as oracle:
    eng = oracle.eng
    eng.eval('f = chebfun(@sin, [0, pi]);', nargout=0)
    print(eng.eval('sum(f)', nargout=1))
"
```

- If MATLAB R2026a fails identically (e.g., endpoint singularity $t^{\rho-1}$ at $t=0$ in `ode113`), report the upstream Chebfun behavior and mathematical workaround rather than patching around it in Python.
- For automated parity checks, run:
  ```bash
  uv run pytest targets/chebfun/tests/test_matlab_parity.py -v
  ```

## 2. Re-Translating Manifests Without `sys.modules` Contamination

Never re-translate and run tests in the same Python process — already-imported `chebfun_target.translated.*` modules mask newly emitted code. Always run translation in its own subprocess first, then run tests in a separate command:

```bash
# 1. Translate M8 manifest (35 classes, 83 root functions, 19 test suites) in an isolated process
uv run python -c "
from pathlib import Path
from matlab_backends import load_manifest, run_manifest
m = load_manifest(Path('packages/matlab-backends/manifests/chebfun_m8.yaml'), repo_root=Path('.'))
run_manifest(m, translate_tests=True, verbose=False)
"

# 2. Run targeted native suite scoreboard in parallel (always pass chebfun_m8.yaml explicitly; script default is m7)
uv run python targets/chebfun/scripts/run_parity_scoreboard.py \
  --manifest packages/matlab-backends/manifests/chebfun_m8.yaml \
  --skip-translate --workers 6 --suites chebop adchebfun --filter "test_*"
```

- Reserve full 595-test scoreboard runs (omitting `--suites` / `--filter`) for milestone sign-off; use `--suites` and `--filter` during inner edit loops.

## 3. Running the *Exploring ODEs* Book Corpus Scoreboard

If the local gitignored corpus (`targets/chebfun/tests/exploring_odes/.book_corpus_local.json`) is present:

```bash
# Fast chapter spot-check on translated v5 engine
uv run python targets/chebfun/tests/exploring_odes/book_runner.py \
  --engine v5 --chapters 1,2,3,4,5 --workers 6 --scoreboard ""

# Full-book v5 scoreboard (writes copyright-clean aggregate doc/llm/exploring_odes_book_scoreboard.md)
uv run python targets/chebfun/tests/exploring_odes/book_runner.py \
  --engine v5 --chapters all --workers 6

# End-to-end playground runtime + PlotSession check (Ch. 1–5)
uv run python targets/chebfun/tests/exploring_odes/book_runner.py \
  --engine playground --chapters 1,2,3,4,5 --workers 6 --scoreboard ""
```

## 4. Onboarding a New MATLAB `@ClassName` Subsystem (Idiom Pre-Check)

Before adding new classes (e.g., 2D/3D `@chebfun2`, `@spherefun`, `@chebfun3`) to a manifest, grep the target folder in `vendor/chebfun` for the high-churn idioms identified in the cross-session compiler timeline:

```bash
grep -rnE "function .*set\.|function .*get\.|subsref|subsasgn|varargout\{1:nargout\}|inputParser|func2str|nargin\(|eval\(|inline\(" \
  vendor/chebfun/@<ClassName>
```

Also inspect `InferiorClasses` headers and overlapping method names against `matlab_runtime_numpy` before translating.

## 5. Full Local Quality Gate (Before Committing / Opening a PR)

Run static checks and tests in one chained pass:

```bash
uv run ruff check packages targets scripts && \
uv run mypy packages/matlab-ir/src packages/matlab-runtime-numpy/src \
  packages/matlab-backends/src packages/chebfun-dsl/src \
  targets/chebfun/src targets/pyodide/src \
  targets/pyodide/scripts/build_demo_html.py && \
uv run pytest packages/matlab-ir packages/matlab-backends \
  packages/matlab-runtime-numpy packages/chebfun-dsl \
  targets/chebfun/tests/test_translated_pure_python.py \
  targets/chebfun/tests/test_oop_and_adversarial.py \
  targets/chebfun/tests/exploring_odes/test_appendix_b.py \
  targets/chebfun/tests/exploring_odes/test_book_regressions.py \
  targets/pyodide/tests -q
```

Verify `git status` confirms `vendor/chebfun` is clean and no `.book_corpus_local.json` is staged.
