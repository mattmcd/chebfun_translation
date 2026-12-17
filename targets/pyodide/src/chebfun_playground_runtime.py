"""In-browser / Pyodide MATLAB & YAML Chebfun playground execution engine."""

from __future__ import annotations

import base64
import contextlib
import importlib
import io
import json
import time
import traceback
import zipfile
from dataclasses import replace
from typing import Any

import numpy as np

import chebfun_target as cb
import matlab_runtime_numpy as ml
from chebfun_dsl import SpectralSolve, load_ode_yaml
from chebfun_target import (
    Chebfun,
    Chebop,
    aaa,
    chebfun,
    chebfunpref,
    chebop,
    cheboppref,
    chebtech,
    chebtech2,
    eigs,
    expm,
    has_full_chebop,
    reset_v5_cache,
    standardChop,
)
from matlab_backends import emit_module
from matlab_ir import (
    Call,
    ExprStmt,
    Identifier,
    MatlabSymbolTable,
    Module,
    lower_source,
)

_PLOT_COLORS: dict[str, str] = {
    "b": "#2563eb",
    "r": "#dc2626",
    "g": "#16a34a",
    "k": "#111827",
    "m": "#9333ea",
    "c": "#0891b2",
    "y": "#ca8a04",
}

_DEFAULT_PALETTE: tuple[str, ...] = (
    "#2563eb",
    "#dc2626",
    "#16a34a",
    "#9333ea",
    "#ea580c",
    "#0891b2",
)

_MARKER_SYMBOLS: dict[str, str] = {
    "o": "circle",
    "s": "square",
    "^": "triangle-up",
    "v": "triangle-down",
    "d": "diamond",
    "*": "star",
    "+": "cross",
    "x": "x",
    ".": "circle",
}

_SILENT_VOID_CALLS: frozenset[str] = frozenset(
    {
        "plot",
        "plotcoeffs",
        "semilogy",
        "hold",
        "title",
        "xlabel",
        "ylabel",
        "legend",
        "grid",
        "xlim",
        "ylim",
        "clf",
        "figure",
        "disp",
        "fprintf",
        "warning",
    }
)


def get_loaded_profile() -> str:
    """Return ``'full1d'`` if the full translated Chebfun v5 stack is available, else ``'lite'``."""
    return "full1d" if has_full_chebop() else "lite"


def load_full1d_overlay(zip_b64: str, target_dir: str = "/workspace") -> str:
    """Extract a base64-encoded ``full1d`` overlay archive into *target_dir* and refresh caches."""
    try:
        raw = base64.b64decode(zip_b64)
        with zipfile.ZipFile(io.BytesIO(raw)) as zf:
            names = zf.namelist()
            zf.extractall(target_dir)
        importlib.invalidate_caches()
        reset_v5_cache()
        import chebfun_target.translated as _tr

        if hasattr(_tr, "refresh_exports"):
            _tr.refresh_exports()
        return json.dumps(
            {
                "ok": True,
                "profile": get_loaded_profile(),
                "files_extracted": len(names),
                "error": "",
            }
        )
    except Exception as exc:
        return json.dumps(
            {
                "ok": False,
                "profile": get_loaded_profile(),
                "files_extracted": 0,
                "error": f"{type(exc).__name__}: {exc}",
            }
        )


def _is_chebfun_like(obj: Any) -> bool:
    if isinstance(obj, Chebfun):
        return True
    cls_name = type(obj).__name__
    return cls_name == "chebfun" and hasattr(obj, "feval")


def _parse_fmt_spec(fmt: str) -> dict[str, Any]:
    """Parse a MATLAB line/marker format string like ``'ro'``, ``'b--'``, ``'.-'``."""
    color: str | None = None
    dash: str | None = None
    marker: str | None = None

    s = fmt.strip()
    for code, hex_col in _PLOT_COLORS.items():
        if code in s:
            color = hex_col
            s = s.replace(code, "", 1)
            break

    if "--" in s:
        dash = "dash"
        s = s.replace("--", "", 1)
    elif "-." in s:
        dash = "dashdot"
        s = s.replace("-.", "", 1)
    elif ":" in s:
        dash = "dot"
        s = s.replace(":", "", 1)
    elif "-" in s:
        dash = "solid"
        s = s.replace("-", "", 1)

    for code, sym in _MARKER_SYMBOLS.items():
        if code in s:
            marker = sym
            break

    if marker and dash:
        mode = "lines+markers"
    elif marker:
        mode = "markers"
    else:
        mode = "lines"

    return {
        "color": color,
        "dash": dash,
        "marker": marker,
        "marker_size": 5 if fmt.strip().startswith(".") else 8,
        "mode": mode,
    }


def _to_float_list(arr: Any) -> list[float]:
    a = np.asarray(ml.ml_array(arr))
    if np.iscomplexobj(a):
        a = np.real(a)
    flat = np.asarray(a, dtype=np.float64).ravel(order="F")
    return [float(v) if np.isfinite(v) else float("nan") for v in flat]


def _format_matlab_value(val: Any) -> str:
    if _is_chebfun_like(val):
        return repr(val)
    if isinstance(val, np.ndarray):
        if val.size == 0:
            return "[]"
        if val.size == 1:
            s = val.reshape(-1)[0]
            if isinstance(s, (bool, np.bool_)):
                return "true" if bool(s) else "false"
            if np.iscomplexobj(s):
                return f"{complex(s):.6g}"
            return f"{float(s):.12g}"
        if val.size <= 12:
            flat = [f"{float(v):.6g}" for v in np.real(val).ravel(order="F")]
            return "[" + ", ".join(flat) + "]"
        return f"array {val.shape[0]}x{val.shape[1]}"
    if isinstance(val, (int, float)):
        return f"{val:.12g}"
    return str(val)


class PlotSession:
    """Collects MATLAB plotting calls into Plotly.js-compatible figure dictionaries."""

    def __init__(self) -> None:
        self.traces: list[dict[str, Any]] = []
        self.layout: dict[str, Any] = {
            "margin": {"l": 48, "r": 18, "t": 38, "b": 42},
            "xaxis": {"showgrid": True, "zeroline": True},
            "yaxis": {"showgrid": True, "zeroline": True},
            "showlegend": False,
        }
        self.hold_on: bool = False

    def _maybe_clear(self) -> None:
        if not self.hold_on:
            self.traces = []
            self.layout["yaxis"] = {"showgrid": True, "zeroline": True}

    def _next_color(self) -> str:
        return _DEFAULT_PALETTE[len(self.traces) % len(_DEFAULT_PALETTE)]

    def _add_trace(
        self,
        xs: list[float],
        ys: list[float],
        *,
        fmt: str | None = None,
        name: str | None = None,
        props: dict[str, Any] | None = None,
    ) -> None:
        spec: dict[str, Any] = (
            _parse_fmt_spec(fmt)
            if fmt
            else {
                "color": None,
                "dash": "solid",
                "marker": None,
                "marker_size": 7,
                "mode": "lines",
            }
        )
        mode_str = str(spec["mode"])
        color = spec["color"] or self._next_color()
        trace: dict[str, Any] = {
            "type": "scatter",
            "mode": mode_str,
            "x": xs,
            "y": ys,
            "name": name or f"curve {len(self.traces) + 1}",
        }
        if "lines" in mode_str:
            line_cfg: dict[str, Any] = {"color": color, "width": 2.2}
            if spec["dash"] and spec["dash"] != "solid":
                line_cfg["dash"] = spec["dash"]
            trace["line"] = line_cfg
        if "markers" in mode_str:
            trace["marker"] = {
                "color": color,
                "symbol": spec["marker"] or "circle",
                "size": spec["marker_size"],
            }
        if props:
            for k, v in props.items():
                kl = k.lower()
                if kl == "linewidth":
                    trace.setdefault("line", {})["width"] = float(ml.ml_scalar(v))
                elif kl == "markersize":
                    trace.setdefault("marker", {})["size"] = float(ml.ml_scalar(v))
                elif kl == "displayname":
                    trace["name"] = str(v)
                    self.layout["showlegend"] = True
        self.traces.append(trace)

    def _sample_chebfun_cols(
        self, f: Any, n_pts: int = 400
    ) -> tuple[list[float], list[list[float]]]:
        dom_raw = f.domain if isinstance(f, Chebfun) else ml.ml_getfield(f, "domain")
        dom = np.asarray(dom_raw, dtype=np.float64).ravel()
        a, b = float(dom[0]), float(dom[-1])
        if not np.isfinite(a):
            a = -10.0
        if not np.isfinite(b):
            b = 10.0
        xx = np.linspace(a, b, n_pts).reshape((-1, 1))
        yy_raw = f(xx) if isinstance(f, Chebfun) else f.feval(xx)
        yy = np.asarray(yy_raw)
        if np.iscomplexobj(yy):
            yy = np.real(yy)
        yy_f = np.asarray(yy, dtype=np.float64)
        if yy_f.ndim == 1:
            yy_f = yy_f.reshape((-1, 1))
        elif yy_f.shape[0] != n_pts and yy_f.shape[1] == n_pts:
            yy_f = yy_f.T
        xs = [float(v) for v in xx.ravel()]
        cols = [
            [float(v) if np.isfinite(v) else float("nan") for v in yy_f[:, j]]
            for j in range(yy_f.shape[1])
        ]
        return xs, cols

    def plot(self, *args: Any) -> None:
        self._maybe_clear()
        if not args:
            return

        # Extract trailing Name-Value pairs like 'LineWidth', 2
        idx = 0
        items = list(args)
        props: dict[str, Any] = {}
        while len(items) >= 2 and isinstance(items[-2], str) and items[-2].lower() in (
            "linewidth",
            "markersize",
            "displayname",
        ):
            val = items.pop()
            key = items.pop()
            props[key] = val

        while idx < len(items):
            cur = items[idx]
            if _is_chebfun_like(cur):
                xs, cols = self._sample_chebfun_cols(cur)
                fmt = None
                if idx + 1 < len(items) and isinstance(items[idx + 1], str):
                    fmt = items[idx + 1]
                    idx += 2
                else:
                    idx += 1
                for col_idx, ys in enumerate(cols):
                    lbl = f"mode {col_idx + 1}" if len(cols) > 1 else None
                    self._add_trace(xs, ys, fmt=fmt, name=lbl, props=props)
                if len(cols) > 1:
                    self.layout["showlegend"] = True
            elif isinstance(cur, list) and cur and all(_is_chebfun_like(c) for c in cur):
                fmt = None
                if idx + 1 < len(items) and isinstance(items[idx + 1], str):
                    fmt = items[idx + 1]
                    idx += 2
                else:
                    idx += 1
                for j, cf_item in enumerate(cur):
                    xs, cols = self._sample_chebfun_cols(cf_item)
                    for ys in cols:
                        self._add_trace(xs, ys, fmt=fmt, name=f"mode {j + 1}", props=props)
                self.layout["showlegend"] = True
            elif type(cur).__name__ == "chebmatrix":
                fmt = None
                if idx + 1 < len(items) and isinstance(items[idx + 1], str):
                    fmt = items[idx + 1]
                    idx += 2
                else:
                    idx += 1
                blocks = ml.ml_getfield(cur, "blocks")
                comp_idx = 0
                if isinstance(blocks, list):
                    for row in blocks:
                        row_items = row if isinstance(row, list) else [row]
                        for item in row_items:
                            if _is_chebfun_like(item):
                                comp_idx += 1
                                xs, cols = self._sample_chebfun_cols(item)
                                for ys in cols:
                                    self._add_trace(
                                        xs, ys, fmt=fmt, name=f"u_{comp_idx}", props=props
                                    )
                if comp_idx > 1:
                    self.layout["showlegend"] = True
            else:
                if idx + 1 < len(items) and not isinstance(items[idx + 1], str):
                    xs = _to_float_list(cur)
                    ys = _to_float_list(items[idx + 1])
                    fmt = None
                    if idx + 2 < len(items) and isinstance(items[idx + 2], str):
                        fmt = items[idx + 2]
                        idx += 3
                    else:
                        idx += 2
                    self._add_trace(xs, ys, fmt=fmt, props=props)
                else:
                    ys = _to_float_list(cur)
                    xs = [float(i + 1) for i in range(len(ys))]
                    fmt = None
                    if idx + 1 < len(items) and isinstance(items[idx + 1], str):
                        fmt = items[idx + 1]
                        idx += 2
                    else:
                        idx += 1
                    self._add_trace(xs, ys, fmt=fmt, props=props)

    def semilogy(self, *args: Any) -> None:
        self.plot(*args)
        self.layout.setdefault("yaxis", {})["type"] = "log"

    def plotcoeffs(self, f: Any, fmt: str = ".-") -> None:
        self._maybe_clear()
        if isinstance(f, Chebfun):
            coeffs = np.asarray(f.chebcoeffs()).ravel(order="F")
        elif _is_chebfun_like(f):
            # Support both Chebyshev and trigtech Fourier chebfuns
            try:
                is_trig = bool(ml.ml_bool(ml.ml_dispatch("isPeriodicTech", f)))
            except Exception:
                is_trig = False
            if is_trig:
                coeffs = np.asarray(ml.ml_dispatch("trigcoeffs", f)).ravel(order="F")
            else:
                coeffs = np.asarray(ml.ml_dispatch("chebcoeffs", f)).ravel(order="F")
        else:
            coeffs = np.asarray(ml.ml_array(f)).ravel(order="F")
        mags = np.maximum(np.abs(coeffs), 1e-17)
        xs = [float(k) for k in range(mags.size)]
        ys = [float(v) for v in mags]
        self._add_trace(xs, ys, fmt=fmt, name="|c_k|")
        self.layout["yaxis"] = {"type": "log", "showgrid": True, "title": {"text": "|c_k|"}}
        self.layout["xaxis"] = {"showgrid": True, "title": {"text": "Degree / Mode k"}}
        if "title" not in self.layout:
            self.layout["title"] = {"text": "Spectral Coefficient Decay"}

    def hold(self, mode: str = "on") -> None:
        m = str(mode).strip().lower()
        if m == "on":
            self.hold_on = True
        elif m == "off":
            self.hold_on = False
        else:
            self.hold_on = not self.hold_on

    def title(self, text: Any) -> None:
        self.layout["title"] = {"text": str(text)}

    def xlabel(self, text: Any) -> None:
        self.layout.setdefault("xaxis", {})["title"] = {"text": str(text)}

    def ylabel(self, text: Any) -> None:
        self.layout.setdefault("yaxis", {})["title"] = {"text": str(text)}

    def legend(self, *labels: Any) -> None:
        for i, lbl in enumerate(labels):
            if i < len(self.traces):
                self.traces[i]["name"] = str(lbl)
        self.layout["showlegend"] = True

    def grid(self, mode: str = "on") -> None:
        show = str(mode).strip().lower() != "off"
        self.layout.setdefault("xaxis", {})["showgrid"] = show
        self.layout.setdefault("yaxis", {})["showgrid"] = show

    def xlim(self, bounds: Any) -> None:
        vals = _to_float_list(bounds)
        if len(vals) == 2:
            self.layout.setdefault("xaxis", {})["range"] = vals

    def ylim(self, bounds: Any) -> None:
        vals = _to_float_list(bounds)
        if len(vals) == 2:
            self.layout.setdefault("yaxis", {})["range"] = vals

    def clf(self) -> None:
        self.traces = []
        self.hold_on = False

    def to_figures(self) -> list[dict[str, Any]]:
        if not self.traces:
            return []
        return [{"data": self.traces, "layout": self.layout}]


def _solvebvp_wrapper(L: Any, *args: Any) -> Any:
    if isinstance(L, Chebop):
        v5 = L._get_v5()
        if v5 is not None:
            return ml.ml_dispatch("solvebvp", v5, *args)
        rhs = args[0] if args else 0.0
        return L.solve(rhs)
    return ml.ml_dispatch("solvebvp", L, *args)


def _solveivp_wrapper(L: Any, *args: Any) -> Any:
    if isinstance(L, Chebop):
        v5 = L._get_v5()
        if v5 is not None:
            return ml.ml_dispatch("solveivp", v5, *args)
        msg = "solveivp requires the 'full1d' bundle."
        raise RuntimeError(msg)
    return ml.ml_dispatch("solveivp", L, *args)


def _lazy_target_callable(attr_name: str) -> Any:
    def _proxy(*args: Any, **kwargs: Any) -> Any:
        fn = getattr(cb, attr_name)
        return fn(*args, **kwargs)

    _proxy.__name__ = attr_name
    return _proxy


def _build_playground_symbol_table() -> MatlabSymbolTable:
    extra_funcs = {
        "chebfun",
        "chebop",
        "cheboppref",
        "chebfunpref",
        "standardChop",
        "aaa",
        "aaatrig",
        "bary",
        "baryWeights",
        "diffmat",
        "chebpts",
        "legpts",
        "padeapprox",
        "minimax",
        "eigs",
        "expm",
        "solvebvp",
        "solveivp",
        "ultraS",
        "chebcolloc2",
        "trigcolloc",
        "trigspec",
        "plot",
        "plotcoeffs",
        "semilogy",
        "hold",
        "title",
        "xlabel",
        "ylabel",
        "legend",
        "grid",
        "xlim",
        "ylim",
        "clf",
        "roots",
        "minandmax",
        "chebcoeffs",
        "trigcoeffs",
        "mean",
        "disp",
        "feval",
    }
    return MatlabSymbolTable(workspace_functions=extra_funcs)


def _instrument_unsuppressed_outputs(mod: Module) -> Module:
    """Wrap unsuppressed top-level expression statements so REPL prints ``ans = ...``."""
    new_stmts: list[Any] = []
    for stmt in mod.statements:
        if isinstance(stmt, ExprStmt) and not stmt.suppressed:
            expr = stmt.expr
            if (
                isinstance(expr, Call)
                and isinstance(expr.target, Identifier)
                and expr.target.name in _SILENT_VOID_CALLS
            ):
                new_stmts.append(stmt)
                continue
            wrapped = ExprStmt(
                expr=Call(
                    target=Identifier("_ml_show"),
                    args=(expr,),
                    resolution="workspace_function",
                ),
                suppressed=True,
                span=stmt.span,
            )
            new_stmts.append(wrapped)
        else:
            new_stmts.append(stmt)
    return replace(mod, statements=tuple(new_stmts))


def run_matlab(code: str) -> str:
    """Compile MATLAB source via ``matlab-antlr -> matlab-ir -> matlab-backends`` and execute it."""
    t0 = time.perf_counter()
    stdout_buf = io.StringIO()
    plotter = PlotSession()
    metrics: list[dict[str, str]] = []
    generated_python = ""
    ir_summary = ""

    def _ml_show(val: Any) -> Any:
        formatted = _format_matlab_value(val)
        print(f"ans = {formatted}")
        metrics.append({"label": "ans", "value": formatted})
        return val

    try:
        symbol_table = _build_playground_symbol_table()
        mod = lower_source(code, module_name="playground", symbol_table=symbol_table)
        ir_summary = (
            f"Module(kind={mod.kind!r}, statements={len(mod.statements)}, "
            f"functions={len(mod.functions)})"
        )
        mod_display = _instrument_unsuppressed_outputs(mod)
        alias_names = (
            "chebfun",
            "chebop",
            "cheboppref",
            "chebfunpref",
            "chebtech",
            "chebtech2",
            "standardChop",
            "aaa",
            "aaatrig",
            "bary",
            "baryWeights",
            "diffmat",
            "chebpts",
            "legpts",
            "padeapprox",
            "minimax",
            "eigs",
            "expm",
            "solvebvp",
            "solveivp",
            "ultraS",
            "chebcolloc2",
            "trigcolloc",
            "trigspec",
            "plot",
            "plotcoeffs",
            "semilogy",
            "hold",
            "title",
            "xlabel",
            "ylabel",
            "legend",
            "grid",
            "xlim",
            "ylim",
            "clf",
            "_ml_show",
        )
        generated_python = emit_module(
            mod_display,
            symbol_aliases={name: name for name in alias_names},
        )

        # Resolve optional full1d class handles directly if available so `@ultraS` passes the class
        ultraS_sym: Any = cb.ultraS if has_full_chebop() else _lazy_target_callable("ultraS")
        chebcolloc2_sym: Any = (
            cb.chebcolloc2 if has_full_chebop() else _lazy_target_callable("chebcolloc2")
        )
        trigcolloc_sym: Any = (
            cb.trigcolloc if has_full_chebop() else _lazy_target_callable("trigcolloc")
        )
        trigspec_sym: Any = (
            cb.trigspec if has_full_chebop() else _lazy_target_callable("trigspec")
        )

        exec_ns: dict[str, Any] = {
            "ml": ml,
            "chebfun": chebfun,
            "chebop": chebop,
            "cheboppref": cheboppref,
            "chebfunpref": chebfunpref,
            "chebtech": chebtech,
            "chebtech2": chebtech2,
            "standardChop": standardChop,
            "aaa": aaa,
            "aaatrig": _lazy_target_callable("aaatrig"),
            "bary": _lazy_target_callable("bary"),
            "baryWeights": _lazy_target_callable("baryWeights"),
            "diffmat": _lazy_target_callable("diffmat"),
            "chebpts": chebtech2.chebpts,
            "legpts": _lazy_target_callable("legpts"),
            "padeapprox": _lazy_target_callable("padeapprox"),
            "minimax": _lazy_target_callable("minimax"),
            "eigs": eigs,
            "expm": expm,
            "solvebvp": _solvebvp_wrapper,
            "solveivp": _solveivp_wrapper,
            "ultraS": ultraS_sym,
            "chebcolloc2": chebcolloc2_sym,
            "trigcolloc": trigcolloc_sym,
            "trigspec": trigspec_sym,
            "plot": plotter.plot,
            "plotcoeffs": plotter.plotcoeffs,
            "semilogy": plotter.semilogy,
            "hold": plotter.hold,
            "title": plotter.title,
            "xlabel": plotter.xlabel,
            "ylabel": plotter.ylabel,
            "legend": plotter.legend,
            "grid": plotter.grid,
            "xlim": plotter.xlim,
            "ylim": plotter.ylim,
            "clf": plotter.clf,
            "_ml_show": _ml_show,
        }

        with contextlib.redirect_stdout(stdout_buf):
            exec(compile(generated_python, "<playground.m>", "exec"), exec_ns)

        # Summarize notable Chebfun variables in compact badges if space remains
        for var_name, val in exec_ns.items():
            if var_name.startswith("_") or var_name in ("x", "chebfun", "chebop"):
                continue
            if isinstance(val, Chebfun) and not val.isempty():
                metrics.append({"label": f"length({var_name})", "value": str(val.length())})
                metrics.append(
                    {
                        "label": f"sum({var_name})",
                        "value": f"{float(ml.ml_scalar(val.sum())):.8g}",
                    }
                )
            elif _is_chebfun_like(val):
                try:
                    n_len = ml.ml_int(ml.length(val))
                    metrics.append({"label": f"length({var_name})", "value": str(n_len)})
                except Exception:
                    pass

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return json.dumps(
            {
                "ok": True,
                "profile": get_loaded_profile(),
                "stdout": stdout_buf.getvalue(),
                "figures": plotter.to_figures(),
                "metrics": metrics[:6],
                "generated_python": generated_python,
                "ir_summary": ir_summary,
                "error": "",
                "elapsed_ms": round(elapsed_ms, 1),
            }
        )
    except Exception as exc:
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return json.dumps(
            {
                "ok": False,
                "profile": get_loaded_profile(),
                "stdout": stdout_buf.getvalue(),
                "figures": plotter.to_figures(),
                "metrics": metrics[:6],
                "generated_python": generated_python,
                "ir_summary": ir_summary,
                "error": f"{type(exc).__name__}: {exc}\n{traceback.format_exc()}",
                "elapsed_ms": round(elapsed_ms, 1),
            }
        )


def run_yaml_ode(yaml_text: str) -> str:
    """Solve a declarative YAML ODE/BVP/Eigenvalue specification via ``chebfun_dsl``."""
    t0 = time.perf_counter()
    plotter = PlotSession()
    try:
        prob: Any = load_ode_yaml(yaml_text)
        sol: Any = SpectralSolve(prob, backend="numpy")

        # Handle eigenvalue solutions vs BVP solutions cleanly
        if hasattr(sol, "eigenvalues"):
            eigs_arr = np.asarray(sol.eigenvalues, dtype=np.float64).ravel()
            for j, ef in enumerate(sol.eigenfunctions[: min(4, len(sol.eigenfunctions))]):
                plotter.plot(ef)
                plotter.hold("on")
                plotter.traces[-1]["name"] = f"mode {j + 1} (lam={eigs_arr[j]:.4g})"
            plotter.layout["showlegend"] = True
            plotter.title(f"YAML DSL Eigenmodes: {prob.name}")
            plotter.xlabel("x")
            plotter.ylabel("u_k(x)")
            plotter.grid("on")
            metrics = [
                {"label": f"lam_{j + 1}", "value": f"{eigs_arr[j]:.8g}"}
                for j in range(min(4, eigs_arr.size))
            ]
            stdout_lines = [
                f"Solved eigenvalue problem '{prob.name}' "
                f"on [{prob.domain.a:g}, {prob.domain.b:g}] (N = {sol.n})"
            ]
            for j, lv in enumerate(eigs_arr):
                stdout_lines.append(f"  lambda_{j + 1} = {lv:.12g}")
            stdout = "\n".join(stdout_lines) + "\n"
            gen_py = (
                "# Executed directly via chebfun_dsl.load_ode_yaml + SpectralSolve (Eigenvalue)\n"
                f"# Problem: {prob.name!r} on [{prob.domain.a}, {prob.domain.b}], k={prob.k}\n"
            )
            ir_summary = f"EigenvalueProblem(name={prob.name!r}, k={prob.k})"
        else:
            assert sol.chebfun is not None
            plotter.plot(sol.chebfun)
            plotter.title(f"YAML DSL: {prob.name}")
            plotter.xlabel("x")
            plotter.ylabel("u(x)")
            plotter.grid("on")

            integral_val = float(sol.integral())
            with ml.nargout_context(2):
                mm_vals, _ = sol.chebfun.minandmax()
            metrics = [
                {"label": "N (degree+1)", "value": str(sol.n)},
                {"label": "integral", "value": f"{integral_val:.10g}"},
                {"label": "min(u)", "value": f"{float(mm_vals[0, 0]):.6g}"},
                {"label": "max(u)", "value": f"{float(mm_vals[1, 0]):.6g}"},
            ]
            stdout = (
                f"Solved '{prob.name}' on [{prob.domain.a:g}, {prob.domain.b:g}] "
                f"(N = {sol.n})\n"
                f"  integral = {integral_val:.12g}\n"
                f"  min(u)   = {float(mm_vals[0, 0]):.10g}\n"
                f"  max(u)   = {float(mm_vals[1, 0]):.10g}\n"
            )
            if hasattr(prob, "operator"):
                gen_py = (
                    "# Executed directly via chebfun_dsl.load_ode_yaml + SpectralSolve\n"
                    f"# Problem: {prob.name!r} on [{prob.domain.a}, {prob.domain.b}]\n"
                    f"# Operator terms: {[(t.order, t.coeff) for t in prob.operator.terms]}\n"
                    f"# BCs: {[(bc.at, bc.kind, bc.value) for bc in prob.bcs]}\n"
                )
                ir_summary = f"ODEProblem(name={prob.name!r}, max_order={prob.operator.max_order})"
            else:
                gen_py = (
                    "# Executed directly via chebfun_dsl.load_ode_yaml "
                    "+ SpectralSolve (Nonlinear)\n"
                    f"# Problem: {prob.name!r} on [{prob.domain.a}, {prob.domain.b}]\n"
                    f"# BCs: {[(bc.at, bc.kind, bc.value) for bc in prob.bcs]}\n"
                )
                ir_summary = f"NonlinearODEProblem(name={prob.name!r})"

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return json.dumps(
            {
                "ok": True,
                "profile": get_loaded_profile(),
                "stdout": stdout,
                "figures": plotter.to_figures(),
                "metrics": metrics,
                "generated_python": gen_py,
                "ir_summary": ir_summary,
                "error": "",
                "elapsed_ms": round(elapsed_ms, 1),
            }
        )
    except Exception as exc:
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return json.dumps(
            {
                "ok": False,
                "profile": get_loaded_profile(),
                "stdout": "",
                "figures": [],
                "metrics": [],
                "generated_python": "",
                "ir_summary": "",
                "error": f"{type(exc).__name__}: {exc}\n{traceback.format_exc()}",
                "elapsed_ms": round(elapsed_ms, 1),
            }
        )
