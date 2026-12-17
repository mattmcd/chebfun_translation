#!/usr/bin/env python3
"""Automated Python-vs-MATLAB R2026a parity scoreboard for translated Chebfun test suites."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import signal
import time
import traceback
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from fnmatch import fnmatch
from pathlib import Path
from typing import Any

from matlab_backends import load_manifest, run_manifest


class _TestTimeoutError(TimeoutError):
    pass


def _alarm_handler(_signum: int, _frame: Any) -> None:
    msg = "Test exceeded per-file timeout"
    raise _TestTimeoutError(msg)


@dataclass(slots=True)
class TestParityRecord:
    suite: str
    test_name: str
    test_id: str
    python_status: str  # pass | numerical_mismatch | missing_builtin | runtime_error | compile_err
    python_passed_subtests: int
    python_total_subtests: int
    python_failed_indices: list[int]
    python_duration_sec: float
    python_error: str = ""
    matlab_status: str = "not_run"  # pass | fail | crash | not_run
    matlab_passed_subtests: int = 0
    matlab_total_subtests: int = 0
    matlab_duration_sec: float = 0.0


def _classify_exception(exc: BaseException) -> str:
    msg = str(exc)
    if isinstance(exc, (SyntaxError, IndentationError)):
        return "compile_error"
    if isinstance(exc, AttributeError) and "module 'matlab_runtime_numpy' has no attribute" in msg:
        return "missing_builtin"
    if isinstance(exc, NameError):
        return "missing_builtin"
    return "runtime_error"


def _run_python_test(
    py_path: Path, suite: str, test_name: str, timeout_sec: int = 30
) -> TestParityRecord:
    import matlab_runtime_numpy as ml
    from chebfun_target.prefs import chebfunpref, cheboppref

    test_id = f"{suite}/{test_name}"
    chebfunpref.setDefaults("factory")
    cheboppref.setDefaults("factory")
    t0 = time.perf_counter()
    has_alarm = hasattr(signal, "SIGALRM") and timeout_sec > 0
    if has_alarm:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(timeout_sec)
    try:
        spec = importlib.util.spec_from_file_location(f"parity_{suite}_{test_name}", py_path)
        assert spec is not None and spec.loader is not None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        fn = getattr(mod, test_name)
        raw_pass = fn()
        if has_alarm:
            signal.alarm(0)
        arr = ml.ml_array(raw_pass).ravel(order="F")
        pass_bools = [bool(v) for v in arr]
        total = len(pass_bools)
        passed = sum(1 for ok in pass_bools if ok)
        failed_idx = [i + 1 for i, ok in enumerate(pass_bools) if not ok]
        status = "pass" if (total > 0 and passed == total) else "numerical_mismatch"
        return TestParityRecord(
            suite=suite,
            test_name=test_name,
            test_id=test_id,
            python_status=status,
            python_passed_subtests=passed,
            python_total_subtests=total,
            python_failed_indices=failed_idx,
            python_duration_sec=round(time.perf_counter() - t0, 4),
        )
    except Exception as exc:
        if has_alarm:
            signal.alarm(0)
        tb_lines = traceback.format_exception_only(type(exc), exc)
        err_summary = tb_lines[-1].strip() if tb_lines else repr(exc)
        # Include failing file/line from traceback for diagnostics
        tb = traceback.extract_tb(exc.__traceback__)
        loc = f" @ {Path(tb[-1].filename).name}:{tb[-1].lineno}" if tb else ""
        return TestParityRecord(
            suite=suite,
            test_name=test_name,
            test_id=test_id,
            python_status=_classify_exception(exc),
            python_passed_subtests=0,
            python_total_subtests=0,
            python_failed_indices=[],
            python_duration_sec=round(time.perf_counter() - t0, 4),
            python_error=f"{err_summary}{loc}",
        )


def _attach_matlab_results(
    records: list[TestParityRecord],
    chebfun_root: Path,
    suites: list[str],
) -> None:
    from matlab_oracle import MatlabOracleSession, discover_chebfun_tests

    specs = discover_chebfun_tests(chebfun_root, categories=suites)
    spec_by_id = {s.test_id: s for s in specs}

    with MatlabOracleSession(chebfun_root=chebfun_root) as oracle:
        for rec in records:
            spec = spec_by_id.get(rec.test_id)
            if spec is None:
                continue
            res = oracle.run_test(spec)
            if res.crashed:
                rec.matlab_status = "crash"
            elif res.passed:
                rec.matlab_status = "pass"
            else:
                rec.matlab_status = "fail"
            rec.matlab_passed_subtests = res.passed_subtests
            rec.matlab_total_subtests = res.total_subtests
            rec.matlab_duration_sec = round(res.duration_sec, 4)


def _run_python_test_task(task: tuple[str, str, str, int]) -> TestParityRecord:
    py_path_str, suite, test_name, timeout_sec = task
    return _run_python_test(Path(py_path_str), suite, test_name, timeout_sec=timeout_sec)


def _render_markdown(
    records: list[TestParityRecord], with_matlab: bool, manifest_name: str = "chebfun"
) -> str:
    suites_order = sorted({r.suite for r in records})
    total_files = len(records)
    passed_files = sum(1 for r in records if r.python_status == "pass")
    total_sub = sum(r.python_total_subtests for r in records)
    passed_sub = sum(r.python_passed_subtests for r in records)
    pct_files = (100.0 * passed_files / total_files) if total_files else 0.0

    overall_line = (
        f"**Overall Pure-Python Test Files Passing:** "
        f"**{passed_files} / {total_files} ({pct_files:.1f}%)**  "
    )
    suite_hdr = (
        "| Suite | Python Pass | Pass Rate | Numerical Mismatch "
        "| Missing Builtin | Runtime Error | Compile Error |"
        + (" MATLAB R2026a Pass |" if with_matlab else "")
    )
    lines: list[str] = [
        f"# Chebfun Python-vs-MATLAB Parity Scoreboard ({manifest_name})",
        "",
        overall_line,
        f"**Subtests Passing (across completed files):** **{passed_sub} / {total_sub}**",
        "",
        "## Per-Suite Summary",
        "",
        suite_hdr,
        "|---|---:|---:|---:|---:|---:|---:|" + ("---:|" if with_matlab else ""),
    ]

    for suite in suites_order:
        s_recs = [r for r in records if r.suite == suite]
        counts = Counter(r.python_status for r in s_recs)
        s_pass = counts["pass"]
        s_tot = len(s_recs)
        s_pct = (100.0 * s_pass / s_tot) if s_tot else 0.0
        row = (
            f"| `{suite}` | {s_pass} / {s_tot} | {s_pct:.1f}% "
            f"| {counts['numerical_mismatch']} | {counts['missing_builtin']} "
            f"| {counts['runtime_error']} | {counts['compile_error']} |"
        )
        if with_matlab:
            m_pass = sum(1 for r in s_recs if r.matlab_status == "pass")
            row += f" {m_pass} / {s_tot} |"
        lines.append(row)

    # Failure category breakdown
    failing = [r for r in records if r.python_status != "pass"]
    if failing:
        lines.extend(["", "## Remaining Failures by Category", ""])
        for status in ("numerical_mismatch", "missing_builtin", "runtime_error", "compile_error"):
            bucket = [r for r in failing if r.python_status == status]
            if not bucket:
                continue
            lines.append(f"### `{status}` ({len(bucket)})")
            lines.append("")
            for r in bucket:
                if status == "numerical_mismatch":
                    sub_ratio = f"{r.python_passed_subtests}/{r.python_total_subtests}"
                    lines.append(
                        f"- `{r.test_id}`: {sub_ratio} subtests passed "
                        f"(failed indices: `{r.python_failed_indices[:10]}`)"
                    )
                else:
                    lines.append(f"- `{r.test_id}`: `{r.python_error}`")
            lines.append("")

    # Full per-test table
    lines.extend(["## Full Test Matrix", ""])
    hdr = "| Test | Python Status | Python Subtests | Python Time |"
    sep = "|---|---|---:|---:|"
    if with_matlab:
        hdr += " MATLAB R2026a | MATLAB Subtests |"
        sep += "---|---:|"
    lines.extend([hdr, sep])
    for r in records:
        py_sub = (
            f"{r.python_passed_subtests}/{r.python_total_subtests}"
            if r.python_total_subtests
            else "-"
        )
        row = f"| `{r.test_id}` | `{r.python_status}` | {py_sub} | {r.python_duration_sec:.3f}s |"
        if with_matlab:
            m_sub = (
                f"{r.matlab_passed_subtests}/{r.matlab_total_subtests}"
                if r.matlab_total_subtests
                else "-"
            )
            row += f" `{r.matlab_status}` | {m_sub} |"
        lines.append(row)

    return "\n".join(lines) + "\n"


def main() -> None:
    repo_root = Path(__file__).resolve().parents[3]
    default_manifest = repo_root / "packages" / "matlab-backends" / "manifests" / "chebfun_m7.yaml"

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=default_manifest)
    parser.add_argument("--skip-translate", action="store_true")
    parser.add_argument("--with-matlab", action="store_true")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--workers", "-j", type=int, default=1)
    parser.add_argument("--suites", nargs="*", default=None)
    parser.add_argument("--filter", type=str, default=None, help="fnmatch pattern on test_name")
    parser.add_argument(
        "--out-md",
        type=Path,
        default=repo_root / "doc" / "llm" / "parity_scoreboard.md",
    )
    parser.add_argument(
        "--out-json",
        type=Path,
        default=repo_root / "doc" / "llm" / "parity_scoreboard.json",
    )
    args = parser.parse_args()

    manifest = load_manifest(args.manifest, repo_root=repo_root)
    if not args.skip_translate:
        print(f"Translating manifest '{manifest.name}' ...")
        run_manifest(manifest, translate_tests=True, verbose=False)

    assert manifest.output_tests_root is not None
    suites = args.suites if args.suites else [Path(s).name for s in manifest.test_suites]
    tasks: list[tuple[str, str, str, int]] = []
    for suite in suites:
        suite_dir = manifest.output_tests_root / suite
        if not suite_dir.exists():
            continue
        for py_path in sorted(suite_dir.glob("test_*.py")):
            if args.filter and not fnmatch(py_path.stem, args.filter):
                continue
            tasks.append((str(py_path), suite, py_path.stem, args.timeout))

    records: list[TestParityRecord] = []
    workers = max(1, args.workers if args.workers > 0 else (os.cpu_count() or 1))
    if workers == 1:
        for task in tasks:
            records.append(_run_python_test_task(task))
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futs = [pool.submit(_run_python_test_task, task) for task in tasks]
            for fut in as_completed(futs):
                records.append(fut.result())
        records.sort(key=lambda r: (r.suite, r.test_name))

    if args.with_matlab:
        print("Running MATLAB R2026a oracle across suites ...")
        _attach_matlab_results(records, manifest.source_root, suites)

    # Write JSON and Markdown reports
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    summary: dict[str, Any] = {
        "manifest": manifest.name,
        "total_files": len(records),
        "passed_files": sum(1 for r in records if r.python_status == "pass"),
        "pass_rate_pct": round(
            100.0 * sum(1 for r in records if r.python_status == "pass") / max(1, len(records)),
            2,
        ),
        "records": [asdict(r) for r in records],
    }
    args.out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    md = _render_markdown(records, with_matlab=args.with_matlab, manifest_name=manifest.name)
    args.out_md.write_text(md, encoding="utf-8")

    print(
        f"Scoreboard written: {summary['passed_files']}/{summary['total_files']} "
        f"({summary['pass_rate_pct']}%) passing -> {args.out_md}"
    )
    counts = Counter(r.python_status for r in records)
    print("Breakdown:", dict(counts))


if __name__ == "__main__":
    main()
