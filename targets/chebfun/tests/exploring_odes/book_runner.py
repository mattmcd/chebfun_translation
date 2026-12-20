#!/usr/bin/env python3
"""Run extracted *Exploring ODEs* chapter snippets and generate a chapter scoreboard.

Reads the local gitignored corpus JSON produced by
``scripts/extract_exploring_odes_pdf.py`` and executes each snippet through the
full ``matlab-antlr -> matlab-ir -> matlab-backends`` pipeline using either:

- ``--engine v5``: translated Chebfun v5 classes (``@chebfun``, ``@chebop``, etc.)
  with argument-evaluating no-op plotting stubs (isolates compiler & numerical engine).
- ``--engine playground``: ``chebfun_playground_runtime.run_matlab`` (tests the live
  browser playground compiler, facade/v5 bridge, and ``PlotSession`` end-to-end).

Writes an aggregate, copyright-clean chapter-by-chapter scoreboard (no textbook
code excerpts) to ``doc/llm/exploring_odes_book_scoreboard.md``.
"""

from __future__ import annotations

import argparse
import json
import signal
import sys
import time
import traceback
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

_PLOT_NOOP_NAMES: tuple[str, ...] = (
    "plot",
    "plot3",
    "arrowplot",
    "quiver",
    "semilogy",
    "semilogx",
    "loglog",
    "subplot",
    "figure",
    "clf",
    "hold",
    "grid",
    "axis",
    "xlim",
    "ylim",
    "zlim",
    "title",
    "xlabel",
    "ylabel",
    "zlabel",
    "legend",
    "view",
    "contour",
    "surf",
    "mesh",
    "waterfall",
    "comet",
    "fill",
    "text",
    "shg",
    "drawnow",
    "pause",
    "format",
    "close",
    "clear",
    "clearvars",
    "tic",
    "toc",
    "plotcoeffs",
    "spy",
    "ishold",
)


class _TimeoutError(BaseException):
    pass


def _alarm_handler(_signum: int, _frame: Any) -> None:
    raise _TimeoutError("Snippet exceeded timeout")


@dataclass(slots=True)
class SnippetResult:
    snippet_id: str
    chapter_num: int
    chapter_name: str
    tier: str
    status: str  # pass | error | compile_error | timeout | out_of_scope
    duration_sec: float
    error_class: str = ""
    error_detail: str = ""


_V5_CTX: tuple[dict[str, Any], dict[str, Any]] | None = None


def _noop(*_args: Any, **_kwargs: Any) -> None:
    return None


def _get_v5_ctx() -> tuple[dict[str, Any], dict[str, Any]]:
    global _V5_CTX
    if _V5_CTX is not None:
        return _V5_CTX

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
    # Add plotting & script utility stubs as workspace functions so command syntax parses & resolves
    for name in _PLOT_NOOP_NAMES:
        table.workspace_functions.add(name)

    sym_reg, _ = _build_symbol_registry(manifest)
    class_names = frozenset(manifest.classes) | frozenset(
        n for n, _, _ in manifest.external_symbols
    )
    external_func_names = frozenset(Path(f).stem for f in manifest.root_functions) | frozenset(
        _PLOT_NOOP_NAMES
    )

    ns: dict[str, Any] = {
        "ml": ml,
        "chebpref": prefs.chebpref,
        "chebfunpref": prefs.chebfunpref,
        "cheboppref": prefs.cheboppref,
    }
    for name in _PLOT_NOOP_NAMES:
        ns[name] = (lambda: ml.false) if name == "ishold" else _noop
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
        "symbol_aliases": {name: name for name in _PLOT_NOOP_NAMES},
    }
    _V5_CTX = (meta, ns)
    return _V5_CTX


def _classify_error(exc_type: str, msg: str, loc: str) -> str:
    """Normalize an exception into a compact, copyright-clean error bucket."""
    if exc_type == "TimeoutError" or exc_type == "_TimeoutError":
        return "timeout"
    if loc.startswith("<") and ">:" in loc:
        loc = "<snippet>"
    if "NameError" in exc_type:
        return f"NameError: {msg[:60]}"
    if "AttributeError" in exc_type:
        return f"AttributeError: {msg[:60]} ({loc})"
    if "Dimension mismatch" in msg:
        return f"DimensionMismatch ({loc})"
    if "NotImplemented" in exc_type or "NotImplementedError" in exc_type:
        return f"NotImplemented: {msg[:60]}"
    return f"{exc_type}: {msg[:60]} ({loc})"


def run_snippet_v5(item: dict[str, Any], timeout_sec: int = 15) -> SnippetResult:
    from chebfun_target.prefs import chebfunpref, cheboppref
    from matlab_backends.numpy_visitor import NumpyBackendVisitor
    from matlab_ir import lower_source

    sid = str(item["snippet_id"])
    ch_num = int(item["chapter_num"])
    ch_name = str(item["chapter_name"])
    tier = str(item["tier"])
    code = str(item["matlab_code"])

    if tier.startswith("tier3_"):
        return SnippetResult(sid, ch_num, ch_name, tier, "out_of_scope", 0.0, tier)

    meta, base_ns = _get_v5_ctx()
    chebfunpref.setDefaults("factory")
    cheboppref.setDefaults("factory")

    t0 = time.perf_counter()
    try:
        mod = lower_source(code, symbol_table=meta["table"], source_path=f"{sid}.m")
        visitor = NumpyBackendVisitor(
            class_names=meta["class_names"],
            class_method_names=meta["class_method_names"],
            external_func_names=meta["external_func_names"],
            symbol_aliases=meta["symbol_aliases"],
        )
        py_src = visitor.emit(mod)
        code_obj = compile(py_src, f"<{sid}>", "exec")
    except Exception as exc:
        dt = round(time.perf_counter() - t0, 3)
        msg = str(exc).splitlines()[0] if str(exc) else ""
        return SnippetResult(
            sid,
            ch_num,
            ch_name,
            tier,
            "compile_error",
            dt,
            f"Compile:{type(exc).__name__}: {msg[:60]}",
            f"{type(exc).__name__}: {msg[:160]}",
        )

    has_alarm = hasattr(signal, "SIGALRM") and timeout_sec > 0
    if has_alarm:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(timeout_sec)
    try:
        exec_ns = dict(base_ns)
        exec(code_obj, exec_ns)  # noqa: S102
        if has_alarm:
            signal.alarm(0)
        return SnippetResult(sid, ch_num, ch_name, tier, "pass", round(time.perf_counter() - t0, 3))
    except _TimeoutError:
        if has_alarm:
            signal.alarm(0)
        return SnippetResult(
            sid, ch_num, ch_name, tier, "timeout", round(time.perf_counter() - t0, 3), "timeout"
        )
    except Exception as exc:
        if has_alarm:
            signal.alarm(0)
        dt = round(time.perf_counter() - t0, 3)
        tb = traceback.extract_tb(exc.__traceback__)
        loc = f"{Path(tb[-1].filename).name}:{tb[-1].lineno}" if tb else "?"
        msg = str(exc).splitlines()[0] if str(exc) else ""
        return SnippetResult(
            sid,
            ch_num,
            ch_name,
            tier,
            "error",
            dt,
            _classify_error(type(exc).__name__, msg, loc),
            f"{type(exc).__name__}: {msg[:160]} @ {loc}",
        )


def run_snippet_playground(item: dict[str, Any], timeout_sec: int = 15) -> SnippetResult:
    repo_root = Path(__file__).resolve().parents[4]
    pyodide_src = str(repo_root / "targets" / "pyodide" / "src")
    if pyodide_src not in sys.path:
        sys.path.insert(0, pyodide_src)

    import chebfun_playground_runtime as pr  # type: ignore[import-not-found]
    from chebfun_target.prefs import chebfunpref, cheboppref

    sid = str(item["snippet_id"])
    ch_num = int(item["chapter_num"])
    ch_name = str(item["chapter_name"])
    tier = str(item["tier"])
    code = str(item["matlab_code"])

    if tier.startswith("tier3_"):
        return SnippetResult(sid, ch_num, ch_name, tier, "out_of_scope", 0.0, tier)

    chebfunpref.setDefaults("factory")
    cheboppref.setDefaults("factory")

    t0 = time.perf_counter()
    has_alarm = hasattr(signal, "SIGALRM") and timeout_sec > 0
    if has_alarm:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.alarm(timeout_sec)
    try:
        raw = pr.run_matlab(code)
        if has_alarm:
            signal.alarm(0)
        res = json.loads(raw)
        dt = round(time.perf_counter() - t0, 3)
        if res.get("ok"):
            return SnippetResult(sid, ch_num, ch_name, tier, "pass", dt)
        err_text = str(res.get("error", ""))
        first_line = err_text.splitlines()[0] if err_text else "Unknown error"
        exc_type, _, msg = first_line.partition(": ")
        return SnippetResult(
            sid,
            ch_num,
            ch_name,
            tier,
            "error",
            dt,
            _classify_error(exc_type, msg, "playground"),
            first_line[:180],
        )
    except _TimeoutError:
        if has_alarm:
            signal.alarm(0)
        return SnippetResult(
            sid, ch_num, ch_name, tier, "timeout", round(time.perf_counter() - t0, 3), "timeout"
        )
    except Exception as exc:
        if has_alarm:
            signal.alarm(0)
        dt = round(time.perf_counter() - t0, 3)
        msg = str(exc).splitlines()[0] if str(exc) else ""
        return SnippetResult(
            sid,
            ch_num,
            ch_name,
            tier,
            "error",
            dt,
            _classify_error(type(exc).__name__, msg, "playground"),
            f"{type(exc).__name__}: {msg[:160]}",
        )


def _worker_task(args: tuple[dict[str, Any], str, int]) -> SnippetResult:
    item, engine, timeout_sec = args
    if engine == "playground":
        return run_snippet_playground(item, timeout_sec=timeout_sec)
    return run_snippet_v5(item, timeout_sec=timeout_sec)


def render_scoreboard_md(results: list[SnippetResult], engine: str, timeout_sec: int) -> str:
    """Render an aggregate chapter-by-chapter scoreboard (no textbook code excerpts)."""
    in_scope = [r for r in results if r.status != "out_of_scope"]
    out_scope = [r for r in results if r.status == "out_of_scope"]
    passed = [r for r in in_scope if r.status == "pass"]
    pct = (100.0 * len(passed) / len(in_scope)) if in_scope else 0.0

    by_ch: dict[tuple[int, str], list[SnippetResult]] = defaultdict(list)
    for r in results:
        by_ch[(r.chapter_num, r.chapter_name)].append(r)

    lines = [
        f"# *Exploring ODEs* Full-Book Test Scoreboard (`engine={engine}`)",
        "",
        "> Automatically generated by `targets/chebfun/tests/exploring_odes/book_runner.py`",
        "> from locally extracted Poppler XML snippets "
        "(aggregate metrics only; no copyrighted textbook code).",
        "",
        "## Headline Summary",
        "",
        f"- **In-scope (Tier 1 + Tier 2) pass rate:** "
        f"**{len(passed)} / {len(in_scope)} ({pct:.1f}%)**",
        f"- **Compile errors:** {sum(1 for r in in_scope if r.status == 'compile_error')}",
        f"- **Runtime errors:** {sum(1 for r in in_scope if r.status == 'error')}",
        f"- **Timeouts (>{timeout_sec}s):** {sum(1 for r in in_scope if r.status == 'timeout')}",
        f"- **Out-of-scope (Tier 3: `followpath`, `spin`/`@spinop` PDEs):** {len(out_scope)}",
        "",
        "## Chapter-by-Chapter Breakdown",
        "",
        "| Chapter | In-Scope | Pass | Pass % | Compile Err "
        "| Runtime Err | Timeout | Out-of-Scope |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for (_ch_num, ch_name), group in sorted(by_ch.items()):
        g_in = [r for r in group if r.status != "out_of_scope"]
        g_oos = len(group) - len(g_in)
        g_pass = sum(1 for r in g_in if r.status == "pass")
        g_comp = sum(1 for r in g_in if r.status == "compile_error")
        g_err = sum(1 for r in g_in if r.status == "error")
        g_to = sum(1 for r in g_in if r.status == "timeout")
        g_pct = f"{100.0 * g_pass / len(g_in):.1f}%" if g_in else "—"
        row = (
            f"| {ch_name} | {len(g_in)} | {g_pass} | {g_pct} "
            f"| {g_comp} | {g_err} | {g_to} | {g_oos} |"
        )
        lines.append(row)

    err_counts = Counter(r.error_class for r in in_scope if r.status != "pass")
    lines.extend(
        [
            "",
            "## Top Failure Clusters (In-Scope)",
            "",
            "| Count | Error Cluster | Sample Snippet IDs |",
            "|---:|---|---|",
        ]
    )
    by_err: dict[str, list[str]] = defaultdict(list)
    for r in in_scope:
        if r.status != "pass":
            by_err[r.error_class].append(r.snippet_id)
    for err_cls, cnt in err_counts.most_common(30):
        samples = ", ".join(by_err[err_cls][:6])
        safe_cls = err_cls.replace("|", "\\|")
        lines.append(f"| {cnt} | `{safe_cls}` | {samples} |")

    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Exploring ODEs extracted chapter snippets")
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path("targets/chebfun/tests/exploring_odes/.book_corpus_local.json"),
        help="Path to locally extracted corpus JSON",
    )
    parser.add_argument("--engine", choices=("v5", "playground"), default="v5")
    parser.add_argument(
        "--chapters",
        type=str,
        default="all",
        help="Comma-separated chapter numbers (1-24, where 23=App A, 24=App B) or 'all'",
    )
    parser.add_argument("--timeout", type=int, default=15)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument(
        "--scoreboard",
        type=Path,
        default=Path("doc/llm/exploring_odes_book_scoreboard.md"),
        help="Output path for aggregate Markdown scoreboard (pass '' to skip writing)",
    )
    parser.add_argument(
        "--json-out",
        type=Path,
        default=None,
        help="Optional local JSON details path (gitignored if under .book_corpus_local*)",
    )
    args = parser.parse_args()

    if not args.corpus.is_file():
        print(
            f"Corpus file not found: {args.corpus}\n"
            "Run: uv run python scripts/extract_exploring_odes_pdf.py "
            "--pdf '/path/to/Exploring ODEs.pdf'",
            file=sys.stderr,
        )
        sys.exit(2)

    data = json.loads(args.corpus.read_text(encoding="utf-8"))
    snippets: list[dict[str, Any]] = data["snippets"]
    if args.chapters != "all":
        want = {int(c.strip()) for c in args.chapters.split(",") if c.strip()}
        snippets = [s for s in snippets if int(s["chapter_num"]) in want]

    t0 = time.perf_counter()
    results: list[SnippetResult] = []
    if args.workers <= 1:
        for s in snippets:
            results.append(_worker_task((s, args.engine, args.timeout)))
    else:
        tasks = [(s, args.engine, args.timeout) for s in snippets]
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            futs = [pool.submit(_worker_task, t) for t in tasks]
            for fut in as_completed(futs):
                results.append(fut.result())

    results.sort(key=lambda r: (r.chapter_num, r.snippet_id))
    elapsed = time.perf_counter() - t0

    in_scope = [r for r in results if r.status != "out_of_scope"]
    passed = [r for r in in_scope if r.status == "pass"]
    pct = (100.0 * len(passed) / len(in_scope)) if in_scope else 0.0
    print(
        f"[{args.engine}] Completed {len(results)} snippets in {elapsed:.1f}s — "
        f"In-scope PASS: {len(passed)}/{len(in_scope)} ({pct:.1f}%)"
    )

    if args.scoreboard and str(args.scoreboard) != ".":
        md = render_scoreboard_md(results, args.engine, args.timeout)
        args.scoreboard.parent.mkdir(parents=True, exist_ok=True)
        args.scoreboard.write_text(md, encoding="utf-8")
        print(f"Wrote scoreboard -> {args.scoreboard}")

    if args.json_out is not None:
        args.json_out.write_text(
            json.dumps([asdict(r) for r in results], indent=2), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
