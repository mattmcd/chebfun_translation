#!/usr/bin/env python3
"""Compile & run the 100-example Exploring ODEs Appendix B corpus against MATLAB R2026a."""

from __future__ import annotations

import argparse
import json
import signal
import time
import traceback
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np


class _TimeoutError(TimeoutError):
    pass


def _alarm_handler(_signum: int, _frame: Any) -> None:
    raise _TimeoutError("Example exceeded per-example timeout")


@dataclass(frozen=True, slots=True)
class AppendixBExample:
    ex_id: str
    title: str
    category: str
    matlab_code: str
    rtol: float = 1e-6
    atol: float = 1e-6
    notes: str = ""


@dataclass(slots=True)
class AppendixBResult:
    ex_id: str
    title: str
    category: str
    python_status: str  # pass | error | timeout | compile_error
    python_values: list[float]
    python_duration_sec: float
    python_error: str = ""
    matlab_status: str = "not_run"  # pass | error | not_run
    matlab_values: list[float] = None  # type: ignore[assignment]
    matlab_duration_sec: float = 0.0
    matlab_error: str = ""
    parity_status: str = "not_checked"  # pass | mismatch | py_fail | ml_fail | not_checked
    max_abs_err: float | None = None
    max_rel_err: float | None = None

    def __post_init__(self) -> None:
        if self.matlab_values is None:
            self.matlab_values = []


def _build_symbol_context() -> tuple[Any, dict[str, Any]]:
    """Build symbol table & execution namespace wired to translated Chebfun v5 classes."""
    import chebfun_target.prefs as prefs
    import matlab_runtime_numpy as ml
    from matlab_backends.manifest import _build_symbol_registry, load_manifest
    from matlab_ir import MatlabSymbolTable

    repo_root = Path(__file__).resolve().parents[4]
    manifest = load_manifest(
        repo_root / "packages" / "matlab-backends" / "manifests" / "chebfun_m8.yaml",
        repo_root=repo_root,
    )
    table = MatlabSymbolTable.from_directories([manifest.source_root])
    sym_reg, _ = _build_symbol_registry(manifest)
    class_names = frozenset(manifest.classes) | frozenset(
        n for n, _, _ in manifest.external_symbols
    )
    external_func_names = frozenset(Path(f).stem for f in manifest.root_functions)

    ns: dict[str, Any] = {
        "ml": ml,
        "chebpref": prefs.chebpref,
        "chebfunpref": prefs.chebfunpref,
        "cheboppref": prefs.cheboppref,
    }
    for cls_name in manifest.classes:
        cls_mod = __import__(f"chebfun_target.translated.{cls_name}", fromlist=[cls_name])
        ns[cls_name] = getattr(cls_mod, cls_name)
    for fn_rel in manifest.root_functions:
        stem = Path(fn_rel).stem
        mod = __import__(f"chebfun_target.translated.{stem}", fromlist=[stem])
        ns[stem] = getattr(mod, stem)

    meta = {
        "table": table,
        "sym_reg": sym_reg,
        "class_names": class_names,
        "class_method_names": table._all_class_methods,
        "external_func_names": external_func_names,
    }
    return meta, ns


_WORKER_CACHE: tuple[dict[str, Any], dict[str, Any]] | None = None


def _get_worker_ctx() -> tuple[dict[str, Any], dict[str, Any]]:
    global _WORKER_CACHE
    if _WORKER_CACHE is None:
        _WORKER_CACHE = _build_symbol_context()
    return _WORKER_CACHE


def _compile_snippet_to_python(ex: AppendixBExample, meta: dict[str, Any]) -> str:
    """Compile a MATLAB snippet through the full ANTLR4 -> IR -> NumPy backend pipeline."""
    from matlab_backends.numpy_visitor import NumpyBackendVisitor
    from matlab_ir import lower_source

    wrapped = f"function out = run_{ex.ex_id}()\n{ex.matlab_code}\nend\n"
    mod = lower_source(wrapped, symbol_table=meta["table"], source_path=f"{ex.ex_id}.m")
    visitor = NumpyBackendVisitor(
        class_names=meta["class_names"],
        class_method_names=meta["class_method_names"],
        external_func_names=meta["external_func_names"],
    )
    return visitor.emit(mod)


def _flatten_numeric(val: Any) -> list[float]:
    import matlab_runtime_numpy as ml

    arr = np.asarray(ml.ml_array(val)).ravel(order="F")
    if np.iscomplexobj(arr):
        if np.all(np.abs(arr.imag) < 1e-10):
            arr = arr.real
        else:
            # Represent complex vector deterministically as interleaved [re, im]
            inter: list[float] = []
            for z in arr:
                inter.append(float(np.real(z)))
                inter.append(float(np.imag(z)))
            return inter
    return [float(x) for x in arr.astype(np.float64)]


def run_single_python(ex: AppendixBExample, timeout_sec: int = 30) -> AppendixBResult:
    from chebfun_target.prefs import chebfunpref, cheboppref

    meta, base_ns = _get_worker_ctx()
    chebfunpref.setDefaults("factory")
    cheboppref.setDefaults("factory")

    t0 = time.perf_counter()
    try:
        py_src = _compile_snippet_to_python(ex, meta)
        code_obj = compile(py_src, f"<{ex.ex_id}>", "exec")
    except Exception as exc:
        return AppendixBResult(
            ex_id=ex.ex_id,
            title=ex.title,
            category=ex.category,
            python_status="compile_error",
            python_values=[],
            python_duration_sec=round(time.perf_counter() - t0, 4),
            python_error=f"{type(exc).__name__}: {exc}",
        )

    has_alarm = hasattr(signal, "SIGALRM") and timeout_sec > 0
    if has_alarm:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(timeout_sec)
    try:
        exec_ns = dict(base_ns)
        exec(code_obj, exec_ns)  # noqa: S102
        fn = exec_ns[f"run_{ex.ex_id}"]
        raw = fn()
        if has_alarm:
            signal.alarm(0)
        vals = _flatten_numeric(raw)
        if not vals or not all(np.isfinite(vals)):
            return AppendixBResult(
                ex_id=ex.ex_id,
                title=ex.title,
                category=ex.category,
                python_status="error",
                python_values=vals,
                python_duration_sec=round(time.perf_counter() - t0, 4),
                python_error=f"Non-finite or empty output: {vals[:6]}",
            )
        return AppendixBResult(
            ex_id=ex.ex_id,
            title=ex.title,
            category=ex.category,
            python_status="pass",
            python_values=vals,
            python_duration_sec=round(time.perf_counter() - t0, 4),
        )
    except _TimeoutError as exc:
        if has_alarm:
            signal.alarm(0)
        return AppendixBResult(
            ex_id=ex.ex_id,
            title=ex.title,
            category=ex.category,
            python_status="timeout",
            python_values=[],
            python_duration_sec=round(time.perf_counter() - t0, 4),
            python_error=str(exc),
        )
    except Exception as exc:
        if has_alarm:
            signal.alarm(0)
        tb = traceback.extract_tb(exc.__traceback__)
        loc = f" @ {Path(tb[-1].filename).name}:{tb[-1].lineno}" if tb else ""
        return AppendixBResult(
            ex_id=ex.ex_id,
            title=ex.title,
            category=ex.category,
            python_status="error",
            python_values=[],
            python_duration_sec=round(time.perf_counter() - t0, 4),
            python_error=f"{type(exc).__name__}: {exc}{loc}",
        )


def _run_py_task(task: tuple[AppendixBExample, int]) -> AppendixBResult:
    return run_single_python(task[0], timeout_sec=task[1])


def attach_matlab_oracle(
    examples: list[AppendixBExample],
    results: list[AppendixBResult],
    chebfun_root: Path,
) -> None:
    """Execute each MATLAB snippet verbatim in live MATLAB R2026a and compare numerically."""
    from matlab_oracle import MatlabOracleSession

    ex_by_id = {e.ex_id: e for e in examples}
    with MatlabOracleSession(chebfun_root=chebfun_root) as oracle:
        eng = oracle.eng
        for res in results:
            ex = ex_by_id[res.ex_id]
            t0 = time.perf_counter()
            try:
                eng.eval(
                    "clearvars; chebfunpref.setDefaults('factory'); "
                    "cheboppref.setDefaults('factory');",
                    nargout=0,
                )
                eng.eval(ex.matlab_code, nargout=0)
                eng.eval(
                    "if isreal(out), out_vec__ = double(out(:)); "
                    "else, out_vec__ = reshape([real(out(:)).'; imag(out(:)).'], [], 1); end",
                    nargout=0,
                )
                raw_ml = eng.workspace["out_vec__"]
                ml_vals = [float(x) for x in np.asarray(raw_ml, dtype=np.float64).ravel()]
                res.matlab_status = "pass"
                res.matlab_values = ml_vals
                res.matlab_duration_sec = round(time.perf_counter() - t0, 4)
            except Exception as exc:
                res.matlab_status = "error"
                res.matlab_error = str(exc).splitlines()[0]
                res.matlab_duration_sec = round(time.perf_counter() - t0, 4)

            if res.matlab_status != "pass":
                res.parity_status = "ml_fail"
            elif res.python_status != "pass":
                res.parity_status = "py_fail"
            elif len(res.python_values) != len(res.matlab_values):
                res.parity_status = "mismatch"
            else:
                py_a = np.asarray(res.python_values, dtype=np.float64)
                ml_a = np.asarray(res.matlab_values, dtype=np.float64)
                abs_err = float(np.max(np.abs(py_a - ml_a))) if py_a.size else 0.0
                denom = np.maximum(np.abs(ml_a), 1e-15)
                rel_err = float(np.max(np.abs(py_a - ml_a) / denom)) if py_a.size else 0.0
                res.max_abs_err = abs_err
                res.max_rel_err = rel_err
                ok = bool(np.allclose(py_a, ml_a, rtol=ex.rtol, atol=ex.atol))
                res.parity_status = "pass" if ok else "mismatch"


def render_markdown(results: list[AppendixBResult], with_matlab: bool) -> str:
    total = len(results)
    if with_matlab:
        passed = sum(1 for r in results if r.parity_status == "pass")
        label = "MATLAB R2026a Parity Passing"
    else:
        passed = sum(1 for r in results if r.python_status == "pass")
        label = "Pure-Python Execution Passing"
    pct = 100.0 * passed / max(1, total)

    lines = [
        "# *Exploring ODEs* Appendix B ('100 More Examples') Benchmark Scoreboard",
        "",
        f"**Overall {label}:** **{passed} / {total} ({pct:.1f}%)**",
        "",
        "All 100 examples are authored as self-contained MATLAB/Chebfun snippets compiled through "
        "the full `matlab-antlr -> matlab-ir -> matlab-backends` pipeline and executed on our "
        "pure-Python NumPy/SciPy runtime (`chebfun_target.translated.*`).",
        "",
        "## Per-Category Summary",
        "",
    ]
    if with_matlab:
        lines.append(
            "| Category | Parity Pass | Pass Rate | Python OK "
            "| Mismatch | Python Fail | MATLAB Fail |"
        )
        lines.append("|---|---:|---:|---:|---:|---:|---:|")
    else:
        lines.append("| Category | Python Pass | Pass Rate | Error | Timeout | Compile Error |")
        lines.append("|---|---:|---:|---:|---:|---:|")

    cats = list(dict.fromkeys(r.category for r in results))
    for cat in cats:
        cr = [r for r in results if r.category == cat]
        n = len(cr)
        if with_matlab:
            p = sum(1 for r in cr if r.parity_status == "pass")
            py_ok = sum(1 for r in cr if r.python_status == "pass")
            mis = sum(1 for r in cr if r.parity_status == "mismatch")
            py_f = sum(1 for r in cr if r.parity_status == "py_fail")
            ml_f = sum(1 for r in cr if r.parity_status == "ml_fail")
            lines.append(
                f"| {cat} | {p} / {n} | {100.0 * p / n:.1f}% | {py_ok} | {mis} | {py_f} | {ml_f} |"
            )
        else:
            c = Counter(r.python_status for r in cr)
            p = c["pass"]
            lines.append(
                f"| {cat} | {p} / {n} | {100.0 * p / n:.1f}% "
                f"| {c['error']} | {c['timeout']} | {c['compile_error']} |"
            )

    # Full table
    lines.extend(["", "## Full 100-Example Matrix", ""])
    if with_matlab:
        lines.append(
            "| ID | Category | Title | Parity | Max Abs Err "
            "| Max Rel Err | Py Time | ML Time | Note |"
        )
        lines.append("|---|---|---|---|---:|---:|---:|---:|---|")
    else:
        lines.append("| ID | Category | Title | Python Status | Py Time | Note |")
        lines.append("|---|---|---|---|---:|---|")

    for r in results:
        note = r.python_error or r.matlab_error
        note_s = f"`{note[:90]}`" if note else ""
        if with_matlab:
            ae = f"{r.max_abs_err:.2e}" if r.max_abs_err is not None else "-"
            re_ = f"{r.max_rel_err:.2e}" if r.max_rel_err is not None else "-"
            lines.append(
                f"| `{r.ex_id}` | {r.category} | {r.title} | `{r.parity_status}` | {ae} | {re_} "
                f"| {r.python_duration_sec:.2f}s | {r.matlab_duration_sec:.2f}s | {note_s} |"
            )
        else:
            lines.append(
                f"| `{r.ex_id}` | {r.category} | {r.title} | `{r.python_status}` "
                f"| {r.python_duration_sec:.2f}s | {note_s} |"
            )

    return "\n".join(lines) + "\n"


def main() -> None:
    from .corpus import APPENDIX_B_EXAMPLES

    repo_root = Path(__file__).resolve().parents[4]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-matlab", action="store_true")
    parser.add_argument("--workers", "-j", type=int, default=6)
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument(
        "--out-md",
        type=Path,
        default=repo_root / "doc" / "llm" / "appendix_b_scoreboard.md",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=repo_root / "doc" / "llm" / "appendix_b_scoreboard.json",
    )
    args = parser.parse_args()

    examples = list(APPENDIX_B_EXAMPLES)
    tasks = [(ex, args.timeout) for ex in examples]
    results: list[AppendixBResult] = []
    workers = max(1, args.workers)
    if workers == 1:
        results = [_run_py_task(t) for t in tasks]
    else:
        from concurrent.futures import ProcessPoolExecutor, as_completed

        with ProcessPoolExecutor(max_workers=workers) as pool:
            futs = [pool.submit(_run_py_task, t) for t in tasks]
            for fut in as_completed(futs):
                results.append(fut.result())
        order = {ex.ex_id: idx for idx, ex in enumerate(examples)}
        results.sort(key=lambda r: order[r.ex_id])

    if args.with_matlab:
        print("Running MATLAB R2026a oracle across all examples ...")
        attach_matlab_oracle(examples, results, repo_root / "vendor" / "chebfun")

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    passed = (
        sum(1 for r in results if r.parity_status == "pass")
        if args.with_matlab
        else sum(1 for r in results if r.python_status == "pass")
    )
    payload = {
        "total": len(results),
        "passed": passed,
        "pass_rate_pct": round(100.0 * passed / max(1, len(results)), 2),
        "with_matlab": args.with_matlab,
        "results": [asdict(r) for r in results],
    }
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    args.out_md.write_text(render_markdown(results, with_matlab=args.with_matlab), encoding="utf-8")
    print(
        f"Appendix B scoreboard: {passed}/{len(results)} "
        f"({payload['pass_rate_pct']}%) -> {args.out_md}"
    )
    if args.with_matlab:
        print("Parity breakdown:", dict(Counter(r.parity_status for r in results)))
    else:
        print("Python breakdown:", dict(Counter(r.python_status for r in results)))


if __name__ == "__main__":
    main()
