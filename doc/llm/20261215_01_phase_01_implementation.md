# Phase 1 Implementation Summary: Workspace Setup & MATLAB R2026a Oracle

Phase 1 of [IMPLEMENTATION_PLAN](../../IMPLEMENTATION_PLAN.md) is complete and verified against MATLAB R2026a (`26.1.0.3312084 Update 4`).

## What Was Implemented

1. **Git repository & Chebfun submodule**
   - Initialized git and added `https://github.com/chebfun/chebfun` as a submodule at `vendor/chebfun` (unmodified; configured in [.gitmodules](../../.gitmodules) and [.gitignore](../../.gitignore)).

2. **Virtual `uv` workspace**
   - Configured [pyproject.toml](../../pyproject.toml) as a virtual workspace with `members = ["packages/*"]`, shared `dev` dependencies (`pytest`, `ruff`, `mypy`, `antlr4-python3-runtime`), and a `matlab` dependency group (enabled by default, skippable via `--no-group matlab` on machines without MATLAB).
   - Removed the leftover boilerplate `src/` directory.

3. **`packages/matlab-oracle` package & MATLAB helpers**
   - [pyproject.toml](../../packages/matlab-oracle/pyproject.toml): declares `matlabengine>=26.1,<26.2` under `[project.optional-dependencies].matlab`.
   - [smoke_chebfun.m](../../packages/matlab-oracle/matlab/smoke_chebfun.m): standalone MATLAB R2026a smoke script that prepends `vendor/chebfun` (`-begin`) so it takes precedence over any MATLAB Add-On installation, verifies `chebfunroot()`, checks basic `chebfun` numerical ops, and runs native Chebfun tests.
   - [run_chebfun_test.m](../../packages/matlab-oracle/matlab/run_chebfun_test.m): safely runs a Chebfun test in its directory with `onCleanup` state restoration (`pwd`, `chebfunpref`, `cheboppref`, warnings, `close all`) and returns flattened pass vectors, original shape, 1-based failing indices, timing, and crash details.
   - [engine.py](../../packages/matlab-oracle/src/matlab_oracle/engine.py) & [pytest_plugin.py](../../packages/matlab-oracle/src/matlab_oracle/pytest_plugin.py): session-scoped `matlab_oracle` / `matlab_engine` pytest fixtures launching a single `matlab.engine.start_matlab("-nodesktop -nosplash")` instance with `vendor/chebfun` prepended to path.
   - [discovery.py](../../packages/matlab-oracle/src/matlab_oracle/discovery.py) & [runner.py](../../packages/matlab-oracle/src/matlab_oracle/runner.py): discovers all 1,102 test files in `vendor/chebfun/tests/`, filters by category/test ID, and normalizes scalar/vector/2D MATLAB `pass` outputs into structured `ChebfunTestResult` assertions.

4. **Tests & CLI targeting**
   - [conftest.py](../../packages/matlab-oracle/tests/conftest.py) dynamically parametrizes [test_chebfun_oracle.py](../../packages/matlab-oracle/tests/test_chebfun_oracle.py) across a 10-test starter subset (`chebtech2/test_constructor`, `chebfun/test_constructor_basic`, plus core `chebtech2`/`chebfun` ops) and supports `--chebfun-category`, `--chebfun-test`, and `--chebfun-all`.
   - [test_discovery.py](../../packages/matlab-oracle/tests/test_discovery.py) and [test_smoke.py](../../packages/matlab-oracle/tests/test_smoke.py) verify discovery, pass/fail vector parsing, crash formatting, and live R2026a parity.

## Verification Results

- `uv sync --all-packages` — succeeded cleanly (`matlabengine==26.1.12` + `matlab-oracle==0.1.0` + dev tools installed).
- `uv run pytest packages/matlab-oracle -v` — **20 passed in 16.39s** (10 native Chebfun tests via MATLAB R2026a + 3 MATLAB smoke/parity tests + 7 pure-Python unit tests).
- `/Applications/MATLAB_R2026a.app/bin/matlab -batch "run('packages/matlab-oracle/matlab/smoke_chebfun.m')"` — passed natively against `vendor/chebfun`.
- `uv run ruff check packages/` — all checks passed.
- `uv run mypy packages/matlab-oracle` — strict mode passed with 0 issues across 10 source files.
