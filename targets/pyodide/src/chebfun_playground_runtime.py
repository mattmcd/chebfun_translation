"""In-browser / Pyodide MATLAB & YAML Chebfun playground execution engine."""

from __future__ import annotations

import base64
import contextlib
import importlib
import importlib.util
import io
import json
import math
import time
import traceback
import zipfile
from collections.abc import Sequence
from dataclasses import replace
from typing import TYPE_CHECKING, Any

import numpy as np

if TYPE_CHECKING:
    from numpy.typing import NDArray

import chebfun_target as cb
import matlab_runtime_numpy as ml
from chebfun_dsl import SpectralSolve, load_ode_yaml
from chebfun_target import (
    Chebfun,
    Chebop,
    Full1DRequiredError,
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

__version__: str = "0.10.0"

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
        "plot3",
        "arrowplot",
        "quiver",
        "quiver3",
        "surf",
        "mesh",
        "contour",
        "contourf",
        "pcolor",
        "imagesc",
        "slice",
        "isosurface",
        "colorbar",
        "colormap",
        "shading",
        "caxis",
        "clim",
        "zlim",
        "fill",
        "plotcoeffs",
        "semilogy",
        "semilogx",
        "loglog",
        "subplot",
        "hold",
        "title",
        "xlabel",
        "ylabel",
        "zlabel",
        "legend",
        "grid",
        "axis",
        "xlim",
        "ylim",
        "clf",
        "figure",
        "shg",
        "drawnow",
        "box",
        "view",
        "text",
        "set",
        "format",
        "disp",
        "fprintf",
        "warning",
    }
)

_ND_SCALAR_2D_CLASSES: frozenset[str] = frozenset({"chebfun2", "spherefun", "diskfun"})
_ND_VECTOR_2D_CLASSES: frozenset[str] = frozenset({"chebfun2v", "diskfunv"})
_ND_SCALAR_3D_CLASSES: frozenset[str] = frozenset({"chebfun3", "chebfun3t", "ballfun"})
_ND_VECTOR_3D_CLASSES: frozenset[str] = frozenset({"spherefunv", "chebfun3v", "ballfunv"})
_ND_ALL_CLASSES: frozenset[str] = (
    _ND_SCALAR_2D_CLASSES
    | _ND_VECTOR_2D_CLASSES
    | _ND_SCALAR_3D_CLASSES
    | _ND_VECTOR_3D_CLASSES
)

_COLORSCALE_MAP: dict[str, str] = {
    "parula": "Viridis",
    "viridis": "Viridis",
    "jet": "Jet",
    "turbo": "Turbo",
    "hot": "Hot",
    "cool": "Electric",
    "gray": "Greys",
    "grey": "Greys",
    "bone": "Greys",
    "copper": "YlOrBr",
    "hsv": "HSV",
    "plasma": "Plasma",
    "inferno": "Inferno",
    "magma": "Magma",
    "cividis": "Cividis",
    "rdbu": "RdBu",
    "picnic": "Picnic",
    "portland": "Portland",
    "earth": "Earth",
}


def has_nd_overlay() -> bool:
    """Return True if the translated 2D/3D/spin ``chebfun_nd`` overlay is mounted."""
    try:
        return importlib.util.find_spec("chebfun_nd.translated.chebfun2") is not None
    except Exception:
        return False


def get_loaded_profile() -> str:
    """Return ``'full1d'`` if the full translated Chebfun v5 stack is available, else ``'lite'``."""
    return "full1d" if has_full_chebop() else "lite"


def get_component_versions() -> dict[str, str]:
    """Return SemVer strings for all currently mounted workspace components."""
    versions: dict[str, str] = {"chebfun-pyodide-runner": __version__}
    pkg_map = (
        ("matlab-antlr", "matlab_antlr"),
        ("matlab-ir", "matlab_ir"),
        ("matlab-backends", "matlab_backends"),
        ("matlab-runtime-numpy", "matlab_runtime_numpy"),
        ("chebfun-dsl", "chebfun_dsl"),
        ("chebfun-target", "chebfun_target"),
        ("chebfun-nd", "chebfun_nd"),
    )
    for dist_name, mod_name in pkg_map:
        try:
            mod = importlib.import_module(mod_name)
        except Exception:
            continue
        ver = getattr(mod, "__version__", None)
        if isinstance(ver, str):
            versions[dist_name] = ver
    return versions


def get_component_versions_json() -> str:
    """Return JSON-encoded component version map for the browser UI."""
    return json.dumps(get_component_versions())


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
                "nd_loaded": has_nd_overlay(),
                "versions": get_component_versions(),
                "files_extracted": len(names),
                "error": "",
            }
        )
    except Exception as exc:
        return json.dumps(
            {
                "ok": False,
                "profile": get_loaded_profile(),
                "nd_loaded": has_nd_overlay(),
                "versions": get_component_versions(),
                "files_extracted": 0,
                "error": f"{type(exc).__name__}: {exc}",
            }
        )


def load_nd_overlay(zip_b64: str, target_dir: str = "/workspace") -> str:
    """Extract a base64-encoded 2D/3D/spin ``chebfun_nd`` overlay archive into *target_dir*."""
    try:
        raw = base64.b64decode(zip_b64)
        with zipfile.ZipFile(io.BytesIO(raw)) as zf:
            names = zf.namelist()
            zf.extractall(target_dir)
        importlib.invalidate_caches()
        try:
            import chebfun_nd.translated as _nd_tr

            if hasattr(_nd_tr, "refresh_exports"):
                _nd_tr.refresh_exports()
        except Exception:
            pass
        try:
            import chebfun_target.translated as _tr

            if hasattr(_tr, "refresh_exports"):
                _tr.refresh_exports()
        except Exception:
            pass
        return json.dumps(
            {
                "ok": True,
                "profile": get_loaded_profile(),
                "nd_loaded": has_nd_overlay(),
                "versions": get_component_versions(),
                "files_extracted": len(names),
                "error": "",
            }
        )
    except Exception as exc:
        return json.dumps(
            {
                "ok": False,
                "profile": get_loaded_profile(),
                "nd_loaded": has_nd_overlay(),
                "versions": get_component_versions(),
                "files_extracted": 0,
                "error": f"{type(exc).__name__}: {exc}",
            }
        )


def _is_chebfun_like(obj: Any) -> bool:
    if isinstance(obj, Chebfun):
        return True
    cls_name = type(obj).__name__
    return cls_name == "chebfun" and hasattr(obj, "feval")


def _nd_class_name(obj: Any) -> str | None:
    name = type(obj).__name__
    return name if name in _ND_ALL_CLASSES else None


def _to_2d_float_grid(arr: Any) -> list[list[float | None]]:
    a = np.asarray(ml.ml_array(arr))
    if np.iscomplexobj(a):
        a = np.real(a)
    a2 = np.asarray(a, dtype=np.float64)
    if a2.ndim == 1:
        a2 = a2.reshape((1, -1))
    rows: list[list[float | None]] = []
    for i in range(a2.shape[0]):
        rows.append([float(v) if np.isfinite(v) else None for v in a2[i, :]])
    return rows


def _to_1d_float_list(arr: Any) -> list[float | None]:
    a = np.asarray(arr)
    if np.iscomplexobj(a):
        a = np.real(a)
    flat = np.asarray(a, dtype=np.float64).ravel()
    return [float(v) if np.isfinite(v) else None for v in flat]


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


def _to_float_list(arr: Any) -> list[float | None]:
    a = np.asarray(ml.ml_array(arr))
    if np.iscomplexobj(a):
        a = np.real(a)
    flat = np.asarray(a, dtype=np.float64).ravel(order="F")
    return [float(v) if np.isfinite(v) else None for v in flat]


def _format_matlab_value(val: Any) -> str:
    if _is_chebfun_like(val):
        return repr(val)
    nd_cls = _nd_class_name(val)
    if nd_cls is not None:
        parts = [nd_cls]
        try:
            dom = np.asarray(ml.ml_getfield(val, "domain"), dtype=np.float64).ravel()
            if dom.size in (4, 6):
                dom_s = ", ".join(f"{float(v):.4g}" for v in dom)
                parts.append(f"domain=[{dom_s}]")
        except Exception:
            pass
        if nd_cls in ("chebfun2", "spherefun", "diskfun"):
            try:
                rk = ml.ml_int(ml.ml_dispatch("rank", val))
                parts.append(f"rank={rk}")
            except Exception:
                pass
        return f"<{' '.join(parts)}>"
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

    def __init__(self, *, enable_3d: bool = False) -> None:
        self.enable_3d: bool = enable_3d
        self.traces: list[dict[str, Any]] = []
        self.layout: dict[str, Any] = {
            "margin": {"l": 48, "r": 18, "t": 38, "b": 42},
            "xaxis": {"showgrid": True, "zeroline": True},
            "yaxis": {"showgrid": True, "zeroline": True},
            "showlegend": False,
        }
        self.hold_on: bool = False
        self.subplot_grid: tuple[int, int] = (1, 1)
        self.active_subplot: int = 1
        self._subplot_has_traces: set[int] = set()
        self._colorscale: str = "Viridis"
        self._showscale: bool = True
        self._cmin: float | None = None
        self._cmax: float | None = None

    def _axis_suffix(self) -> str:
        return "" if self.active_subplot <= 1 else str(self.active_subplot)

    def _axis_keys(self) -> tuple[str, str]:
        sfx = self._axis_suffix()
        return f"xaxis{sfx}", f"yaxis{sfx}"

    def _maybe_clear(self) -> None:
        if not self.hold_on:
            if self.subplot_grid == (1, 1):
                self.traces = []
                self.layout["yaxis"] = {"showgrid": True, "zeroline": True}
            else:
                x_ref = "x" + self._axis_suffix()
                self.traces = [t for t in self.traces if t.get("xaxis", "x") != x_ref]

    def subplot(self, nrows: Any, ncols: Any = 1, idx: Any = 1) -> None:
        r = ml.ml_int(nrows)
        c = ml.ml_int(ncols)
        k = ml.ml_int(idx)
        if r >= 100 and ncols == 1 and idx == 1:
            k = r % 10
            c = (r // 10) % 10
            r = r // 100
        self.subplot_grid = (max(1, r), max(1, c))
        self.active_subplot = max(1, k)
        self.hold_on = False
        if self.subplot_grid != (1, 1):
            nr, nc = self.subplot_grid
            gap_x = 0.08 if nc > 1 else 0.0
            gap_y = 0.12 if nr > 1 else 0.0
            w = (1.0 - gap_x * (nc - 1)) / nc
            h = (1.0 - gap_y * (nr - 1)) / nr
            for p_idx in range(1, nr * nc + 1):
                row_i = (p_idx - 1) // nc
                col_i = (p_idx - 1) % nc
                x0 = col_i * (w + gap_x)
                y1 = 1.0 - row_i * (h + gap_y)
                y0 = max(0.0, y1 - h)
                sfx = "" if p_idx == 1 else str(p_idx)
                self.layout.setdefault(f"xaxis{sfx}", {"showgrid": True, "zeroline": True})[
                    "domain"
                ] = [round(x0, 4), round(min(1.0, x0 + w), 4)]
                self.layout[f"xaxis{sfx}"]["anchor"] = f"y{sfx}"
                self.layout.setdefault(f"yaxis{sfx}", {"showgrid": True, "zeroline": True})[
                    "domain"
                ] = [round(y0, 4), round(min(1.0, y1), 4)]
                self.layout[f"yaxis{sfx}"]["anchor"] = f"x{sfx}"

    def _next_color(self) -> str:
        return _DEFAULT_PALETTE[len(self.traces) % len(_DEFAULT_PALETTE)]

    def _add_trace(
        self,
        xs: Sequence[float | None],
        ys: Sequence[float | None],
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
            "x": list(xs),
            "y": list(ys),
            "name": name or f"curve {len(self.traces) + 1}",
        }
        if self.subplot_grid != (1, 1):
            sfx = self._axis_suffix()
            trace["xaxis"] = f"x{sfx}"
            trace["yaxis"] = f"y{sfx}"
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
                elif kl == "color":
                    if isinstance(v, str):
                        c_str = _PLOT_COLORS.get(v.strip(), v.strip())
                    else:
                        rgb = _to_float_list(v)
                        if len(rgb) == 3 and all(c is not None for c in rgb):
                            r_c, g_c, b_c = (
                                int(round(max(0.0, min(1.0, float(c))) * 255))
                                for c in rgb
                                if c is not None
                            )
                            c_str = f"rgb({r_c},{g_c},{b_c})"
                        else:
                            c_str = color
                    if "line" in trace:
                        trace["line"]["color"] = c_str
                    if "marker" in trace:
                        trace["marker"]["color"] = c_str
        self.traces.append(trace)

    def _eval_chebfun_on_grid(self, f: Any, xx: NDArray[np.float64]) -> NDArray[Any]:
        yy_raw = f(xx) if isinstance(f, Chebfun) else ml.feval(f, xx)
        yy = np.asarray(yy_raw)
        if yy.ndim == 1:
            yy = yy.reshape((-1, 1))
        elif yy.shape[0] != xx.size and yy.shape[1] == xx.size:
            yy = yy.T
        return yy

    def _sample_chebfun_cols(
        self, f: Any, n_pts: int = 400
    ) -> tuple[list[float | None], list[list[float | None]], bool]:
        """Sample *f* cleanly across smooth or multi-piece domains (with null jump breaks)."""
        dom_raw = f.domain if isinstance(f, Chebfun) else ml.ml_getfield(f, "domain")
        dom = np.asarray(dom_raw, dtype=np.float64).ravel()
        a, b = float(dom[0]), float(dom[-1])
        if not np.isfinite(a):
            a = -10.0
        if not np.isfinite(b):
            b = 10.0

        # Sample piecewise domains per-piece with 1-ULP inward endpoints so jumps render sharply
        if dom.size > 2 and np.all(np.isfinite(dom)):
            n_pieces = dom.size - 1
            pts_per = max(16, min(120, n_pts // max(1, n_pieces)))
            xs_out: list[float | None] = []
            col_chunks: list[NDArray[Any]] = []
            x_chunks: list[NDArray[np.float64]] = []
            for k in range(n_pieces):
                ak, bk = float(dom[k]), float(dom[k + 1])
                if bk <= ak:
                    continue
                ak_in = float(np.nextafter(ak, bk))
                bk_in = float(np.nextafter(bk, ak))
                xk = np.linspace(ak_in, bk_in, pts_per).reshape((-1, 1))
                yk = self._eval_chebfun_on_grid(f, xk)
                x_chunks.append(xk.ravel())
                col_chunks.append(yk)
            if not col_chunks:
                return [], [], False
            ncols = col_chunks[0].shape[1]
            is_cplx = any(
                np.iscomplexobj(yc) and float(np.nanmax(np.abs(np.imag(yc)))) > 1e-12
                for yc in col_chunks
            )
            if is_cplx and ncols == 1:
                rx: list[float | None] = []
                ry: list[float | None] = []
                for yc in col_chunks:
                    if rx:
                        rx.append(None)
                        ry.append(None)
                    for z in yc[:, 0]:
                        rx.append(float(np.real(z)) if np.isfinite(z) else None)
                        ry.append(float(np.imag(z)) if np.isfinite(z) else None)
                return rx, [ry], True
            all_vals = np.concatenate([np.real(yc).ravel() for yc in col_chunks])
            fin = all_vals[np.isfinite(all_vals)]
            scale = max(1.0, float(np.max(np.abs(fin)))) if fin.size else 1.0
            cols_out: list[list[float | None]] = [[] for _ in range(ncols)]
            for idx_p, (xk_1d, yc) in enumerate(zip(x_chunks, col_chunks, strict=True)):
                yc_r = np.asarray(np.real(yc), dtype=np.float64)
                if idx_p > 0:
                    prev_r = np.asarray(np.real(col_chunks[idx_p - 1]), dtype=np.float64)
                    has_jump = any(
                        np.isfinite(prev_r[-1, j])
                        and np.isfinite(yc_r[0, j])
                        and abs(float(prev_r[-1, j]) - float(yc_r[0, j])) > 1e-3 * scale
                        for j in range(ncols)
                    )
                    if has_jump:
                        xs_out.append(None)
                        for j in range(ncols):
                            cols_out[j].append(None)
                xs_out.extend(float(v) for v in xk_1d)
                for j in range(ncols):
                    cols_out[j].extend(
                        float(v) if np.isfinite(v) else None for v in yc_r[:, j]
                    )
            return xs_out, cols_out, False

        n_eff = n_pts
        try:
            f_len = f.length() if isinstance(f, Chebfun) else ml.ml_int(ml.length(f))
            if f_len > n_eff:
                n_eff = min(1500, max(n_eff, f_len))
        except Exception:
            pass
        xx = np.linspace(a, b, n_eff).reshape((-1, 1))
        yy = self._eval_chebfun_on_grid(f, xx)
        is_cplx = np.iscomplexobj(yy) and float(np.nanmax(np.abs(np.imag(yy)))) > 1e-12
        if is_cplx and yy.shape[1] == 1:
            xs_c: list[float | None] = [
                float(np.real(z)) if np.isfinite(z) else None for z in yy[:, 0]
            ]
            ys_c: list[float | None] = [
                float(np.imag(z)) if np.isfinite(z) else None for z in yy[:, 0]
            ]
            return xs_c, [ys_c], True
        yy_f = np.asarray(np.real(yy), dtype=np.float64)
        xs: list[float | None] = [float(v) for v in xx.ravel()]
        cols: list[list[float | None]] = [
            [float(v) if np.isfinite(v) else None for v in yy_f[:, j]]
            for j in range(yy_f.shape[1])
        ]
        return xs, cols, False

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
            "color",
        ):
            val = items.pop()
            key = items.pop()
            props[key] = val

        while idx < len(items):
            cur = items[idx]
            nd_cls = _nd_class_name(cur)
            if nd_cls is not None:
                if nd_cls in _ND_SCALAR_2D_CLASSES:
                    self.surf(cur)
                elif nd_cls in _ND_VECTOR_2D_CLASSES:
                    self.quiver(cur)
                elif nd_cls in _ND_VECTOR_3D_CLASSES:
                    self.quiver3(cur)
                elif nd_cls in _ND_SCALAR_3D_CLASSES:
                    self.slice(cur)
                idx += 1
                continue
            if (
                _is_chebfun_like(cur)
                and idx + 1 < len(items)
                and _is_chebfun_like(items[idx + 1])
            ):
                # Parametric phase-plane plot(u, v[, fmt])
                u_cf = cur
                v_cf = items[idx + 1]
                fmt = None
                if idx + 2 < len(items) and isinstance(items[idx + 2], str):
                    fmt = items[idx + 2]
                    idx += 3
                else:
                    idx += 2
                dom_raw = (
                    u_cf.domain if isinstance(u_cf, Chebfun) else ml.ml_getfield(u_cf, "domain")
                )
                dom = np.asarray(dom_raw, dtype=np.float64).ravel()
                a, b = float(dom[0]), float(dom[-1])
                if not np.isfinite(a):
                    a = -10.0
                if not np.isfinite(b):
                    b = 10.0
                tt = np.linspace(a, b, 500).reshape((-1, 1))
                u_vals = np.asarray(np.real(self._eval_chebfun_on_grid(u_cf, tt)), dtype=np.float64)
                v_vals = np.asarray(np.real(self._eval_chebfun_on_grid(v_cf, tt)), dtype=np.float64)
                n_cols = max(u_vals.shape[1], v_vals.shape[1])
                for j in range(n_cols):
                    uj = u_vals[:, min(j, u_vals.shape[1] - 1)]
                    vj = v_vals[:, min(j, v_vals.shape[1] - 1)]
                    xs_p: list[float | None] = [
                        float(val) if np.isfinite(val) else None for val in uj
                    ]
                    ys_p: list[float | None] = [
                        float(val) if np.isfinite(val) else None for val in vj
                    ]
                    self._add_trace(xs_p, ys_p, fmt=fmt, props=props)
            elif _is_chebfun_like(cur):
                xs, cols, is_cplx = self._sample_chebfun_cols(cur)
                fmt = None
                if idx + 1 < len(items) and isinstance(items[idx + 1], str):
                    fmt = items[idx + 1]
                    idx += 2
                else:
                    idx += 1
                for col_idx, ys in enumerate(cols):
                    lbl = f"mode {col_idx + 1}" if len(cols) > 1 else None
                    self._add_trace(xs, ys, fmt=fmt, name=lbl, props=props)
                if is_cplx:
                    xk, yk = self._axis_keys()
                    self.layout.setdefault(xk, {})["title"] = {"text": "Re"}
                    self.layout.setdefault(yk, {})["title"] = {"text": "Im"}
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
                    xs, cols, _ = self._sample_chebfun_cols(cf_item)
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
                nd_items: list[Any] = []
                if isinstance(blocks, list):
                    for row in blocks:
                        row_items = row if isinstance(row, list) else [row]
                        for item in row_items:
                            if _is_chebfun_like(item):
                                comp_idx += 1
                                xs, cols, _ = self._sample_chebfun_cols(item)
                                for ys in cols:
                                    self._add_trace(
                                        xs, ys, fmt=fmt, name=f"u_{comp_idx}", props=props
                                    )
                            elif _nd_class_name(item) is not None:
                                nd_items.append(item)
                if nd_items and comp_idx == 0:
                    first_nd = nd_items[0]
                    first_cls = _nd_class_name(first_nd)
                    if first_cls in _ND_SCALAR_2D_CLASSES:
                        self.surf(first_nd)
                    elif first_cls in _ND_SCALAR_3D_CLASSES:
                        self.slice(first_nd)
                    elif first_cls in _ND_VECTOR_2D_CLASSES:
                        self.quiver(first_nd)
                    elif first_cls in _ND_VECTOR_3D_CLASSES:
                        self.quiver3(first_nd)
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
                    arr_c = np.asarray(ml.ml_array(cur))
                    if np.iscomplexobj(arr_c) and float(np.nanmax(np.abs(np.imag(arr_c)))) > 1e-12:
                        flat_c = arr_c.ravel(order="F")
                        xs = [float(np.real(z)) if np.isfinite(z) else None for z in flat_c]
                        ys = [float(np.imag(z)) if np.isfinite(z) else None for z in flat_c]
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

    def _ensure_scene(self, *, aspectmode: str | None = None) -> dict[str, Any]:
        scene: dict[str, Any] = self.layout.setdefault(
            "scene",
            {
                "xaxis": {"title": {"text": "x"}},
                "yaxis": {"title": {"text": "y"}},
                "zaxis": {"title": {"text": "z"}},
                "aspectmode": "auto",
            },
        )
        if aspectmode is not None:
            scene["aspectmode"] = aspectmode
        return scene

    def _apply_color_settings(self, trace: dict[str, Any]) -> None:
        trace.setdefault("colorscale", self._colorscale)
        trace.setdefault("showscale", self._showscale)
        if self._cmin is not None:
            trace["cmin"] = self._cmin
        if self._cmax is not None:
            trace["cmax"] = self._cmax

    def _sample_2d_scalar(
        self, obj: Any, n: int = 55
    ) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
        cls_name = type(obj).__name__
        if cls_name == "diskfun":
            r = np.linspace(0.0, 1.0, max(16, n // 2))
            th = np.linspace(-np.pi, np.pi, max(37, n))
            rr, tt = np.meshgrid(r, th)
            xx = rr * np.cos(tt)
            yy = rr * np.sin(tt)
            zz = np.asarray(np.real(ml.feval(obj, xx, yy)), dtype=np.float64)
            return xx, yy, zz
        dom = np.asarray(ml.ml_getfield(obj, "domain"), dtype=np.float64).ravel()
        a, b, c, d = (
            (float(dom[0]), float(dom[1]), float(dom[2]), float(dom[3]))
            if dom.size >= 4
            else (-1.0, 1.0, -1.0, 1.0)
        )
        xv = np.linspace(a, b, n)
        yv = np.linspace(c, d, n)
        xx, yy = np.meshgrid(xv, yv)
        zz = np.asarray(np.real(ml.feval(obj, xx, yy)), dtype=np.float64)
        return xx, yy, zz

    def _sample_2d_cartesian_grid(
        self, obj: Any, n: int = 55
    ) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
        cls_name = type(obj).__name__
        if cls_name == "diskfun":
            xv = np.linspace(-1.0, 1.0, n)
            yv = np.linspace(-1.0, 1.0, n)
            xx, yy = np.meshgrid(xv, yv)
            mask = (xx * xx + yy * yy) <= 1.0 + 1e-12
            zz = np.full_like(xx, np.nan, dtype=np.float64)
            if np.any(mask):
                vals = np.asarray(np.real(ml.feval(obj, xx[mask], yy[mask])), dtype=np.float64)
                zz[mask] = vals.ravel()
            return xv, yv, zz
        dom = np.asarray(ml.ml_getfield(obj, "domain"), dtype=np.float64).ravel()
        a, b, c, d = (
            (float(dom[0]), float(dom[1]), float(dom[2]), float(dom[3]))
            if dom.size >= 4
            else (-1.0, 1.0, -1.0, 1.0)
        )
        xv = np.linspace(a, b, n)
        yv = np.linspace(c, d, n)
        xx, yy = np.meshgrid(xv, yv)
        zz = np.asarray(np.real(ml.feval(obj, xx, yy)), dtype=np.float64)
        return xv, yv, zz

    def _sample_sphere_surface(
        self, obj: Any, nlon: int = 65, nlat: int = 33
    ) -> tuple[
        NDArray[np.float64], NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]
    ]:
        lam = np.linspace(-np.pi, np.pi, nlon)
        th = np.linspace(0.0, np.pi, nlat)
        ll, tt = np.meshgrid(lam, th)
        xx = np.sin(tt) * np.cos(ll)
        yy = np.sin(tt) * np.sin(ll)
        zz = np.cos(tt)
        cc = np.asarray(np.real(ml.feval(obj, xx, yy, zz)), dtype=np.float64)
        return xx, yy, zz, cc

    def surf(self, *args: Any, wireframe: bool = False) -> None:
        """Render a 3D Plotly WebGL surface for chebfun2, diskfun, spherefun, or arrays."""
        self._maybe_clear()
        if not args:
            return
        cur = args[0]
        cls_name = type(cur).__name__
        if cls_name == "spherefun":
            xx, yy, zz, cc = self._sample_sphere_surface(cur)
            trace: dict[str, Any] = {
                "type": "surface",
                "x": _to_2d_float_grid(xx),
                "y": _to_2d_float_grid(yy),
                "z": _to_2d_float_grid(zz),
                "surfacecolor": _to_2d_float_grid(cc),
                "name": "spherefun",
            }
            self._apply_color_settings(trace)
            self._ensure_scene(aspectmode="data")
            self.traces.append(trace)
            return
        if cls_name in ("chebfun2", "diskfun"):
            xx, yy, zz = self._sample_2d_scalar(cur)
            trace = {
                "type": "surface",
                "x": _to_2d_float_grid(xx),
                "y": _to_2d_float_grid(yy),
                "z": _to_2d_float_grid(zz),
                "name": cls_name,
            }
            if wireframe:
                trace["opacity"] = 0.72
                trace["contours"] = {
                    "x": {"show": True, "color": "#1e293b", "width": 1},
                    "y": {"show": True, "color": "#1e293b", "width": 1},
                }
            self._apply_color_settings(trace)
            self._ensure_scene(aspectmode="auto")
            self.traces.append(trace)
            return
        if len(args) >= 3 and not isinstance(args[1], str):
            xx_a = np.asarray(np.real(ml.ml_array(args[0])), dtype=np.float64)
            yy_a = np.asarray(np.real(ml.ml_array(args[1])), dtype=np.float64)
            zz_a = np.asarray(np.real(ml.ml_array(args[2])), dtype=np.float64)
            trace = {
                "type": "surface",
                "x": _to_2d_float_grid(xx_a) if xx_a.ndim == 2 else _to_1d_float_list(xx_a),
                "y": _to_2d_float_grid(yy_a) if yy_a.ndim == 2 else _to_1d_float_list(yy_a),
                "z": _to_2d_float_grid(zz_a),
                "name": "surface",
            }
            if len(args) >= 4 and not isinstance(args[3], str):
                cc_a = np.asarray(np.real(ml.ml_array(args[3])), dtype=np.float64)
                trace["surfacecolor"] = _to_2d_float_grid(cc_a)
            if wireframe:
                trace["opacity"] = 0.72
                trace["contours"] = {
                    "x": {"show": True, "color": "#1e293b", "width": 1},
                    "y": {"show": True, "color": "#1e293b", "width": 1},
                }
            self._apply_color_settings(trace)
            self._ensure_scene(aspectmode="auto")
            self.traces.append(trace)
            return
        zz_only = np.asarray(np.real(ml.ml_array(cur)), dtype=np.float64)
        trace = {
            "type": "surface",
            "z": _to_2d_float_grid(zz_only),
            "name": "surface",
        }
        if wireframe:
            trace["opacity"] = 0.72
            trace["contours"] = {
                "x": {"show": True, "color": "#1e293b", "width": 1},
                "y": {"show": True, "color": "#1e293b", "width": 1},
            }
        self._apply_color_settings(trace)
        self._ensure_scene(aspectmode="auto")
        self.traces.append(trace)

    def mesh(self, *args: Any) -> None:
        self.surf(*args, wireframe=True)

    def contour(self, *args: Any, filled: bool = False) -> None:
        """Render 2D Plotly ``contour`` lines (or filled bands when *filled=True*)."""
        self._maybe_clear()
        if not args:
            return
        cur = args[0]
        cls_name = type(cur).__name__
        n_levels: int | None = None
        if cls_name in ("chebfun2", "diskfun"):
            if len(args) >= 2 and not isinstance(args[1], str):
                arr_lv = np.asarray(ml.ml_array(args[1])).ravel()
                if arr_lv.size == 1:
                    n_levels = max(2, int(round(float(np.real(arr_lv[0])))))
            xv, yv, zz = self._sample_2d_cartesian_grid(cur, n=65)
            trace: dict[str, Any] = {
                "type": "contour",
                "x": _to_1d_float_list(xv),
                "y": _to_1d_float_list(yv),
                "z": _to_2d_float_grid(zz),
                "contours": {"coloring": "heatmap" if filled else "lines"},
                "name": cls_name,
            }
            if n_levels is not None:
                trace["ncontours"] = n_levels
            self._apply_color_settings(trace)
            if cls_name == "diskfun":
                self.axis("equal")
            self.traces.append(trace)
            return
        if cls_name == "spherefun":
            self.surf(cur)
            if self.traces:
                self.traces[-1]["contours"] = {
                    "z": {"show": True, "usecolormap": True, "project": {"z": False}}
                }
            return
        if len(args) >= 3 and not isinstance(args[1], str):
            xx = np.asarray(np.real(ml.ml_array(args[0])), dtype=np.float64)
            yy = np.asarray(np.real(ml.ml_array(args[1])), dtype=np.float64)
            zz = np.asarray(np.real(ml.ml_array(args[2])), dtype=np.float64)
            xv = xx[0, :] if xx.ndim == 2 else xx.ravel()
            yv = yy[:, 0] if yy.ndim == 2 else yy.ravel()
            trace = {
                "type": "contour",
                "x": _to_1d_float_list(xv),
                "y": _to_1d_float_list(yv),
                "z": _to_2d_float_grid(zz),
                "contours": {"coloring": "heatmap" if filled else "lines"},
                "name": "contour",
            }
            self._apply_color_settings(trace)
            self.traces.append(trace)
            return
        zz = np.asarray(np.real(ml.ml_array(cur)), dtype=np.float64)
        trace = {
            "type": "contour",
            "z": _to_2d_float_grid(zz),
            "contours": {"coloring": "heatmap" if filled else "lines"},
            "name": "contour",
        }
        self._apply_color_settings(trace)
        self.traces.append(trace)

    def contourf(self, *args: Any) -> None:
        self.contour(*args, filled=True)

    def pcolor(self, *args: Any) -> None:
        """Render a 2D pseudocolor heatmap for ``chebfun2``, ``diskfun``, or 2D arrays."""
        self._maybe_clear()
        if not args:
            return
        cur = args[0]
        cls_name = type(cur).__name__
        if cls_name in ("chebfun2", "diskfun"):
            xv, yv, zz = self._sample_2d_cartesian_grid(cur, n=65)
            trace: dict[str, Any] = {
                "type": "heatmap",
                "x": _to_1d_float_list(xv),
                "y": _to_1d_float_list(yv),
                "z": _to_2d_float_grid(zz),
                "name": cls_name,
            }
            self._apply_color_settings(trace)
            if cls_name == "diskfun":
                self.axis("equal")
            self.traces.append(trace)
            return
        if len(args) >= 3 and not isinstance(args[1], str):
            xx = np.asarray(np.real(ml.ml_array(args[0])), dtype=np.float64)
            yy = np.asarray(np.real(ml.ml_array(args[1])), dtype=np.float64)
            zz = np.asarray(np.real(ml.ml_array(args[2])), dtype=np.float64)
            xv = xx[0, :] if xx.ndim == 2 else xx.ravel()
            yv = yy[:, 0] if yy.ndim == 2 else yy.ravel()
            trace = {
                "type": "heatmap",
                "x": _to_1d_float_list(xv),
                "y": _to_1d_float_list(yv),
                "z": _to_2d_float_grid(zz),
                "name": "heatmap",
            }
            self._apply_color_settings(trace)
            self.traces.append(trace)
            return
        zz = np.asarray(np.real(ml.ml_array(cur)), dtype=np.float64)
        trace = {
            "type": "heatmap",
            "z": _to_2d_float_grid(zz),
            "name": "heatmap",
        }
        self._apply_color_settings(trace)
        self.traces.append(trace)

    def imagesc(self, *args: Any) -> None:
        self.pcolor(*args)

    def quiver3(self, *args: Any) -> None:
        """Render a 3D Plotly WebGL cone vector field for spherefunv/chebfun3v/ballfunv."""
        self._maybe_clear()
        if not args:
            return
        cur = args[0]
        cls_name = type(cur).__name__
        if cls_name == "spherefunv":
            # Add faint reference unit sphere surface beneath tangent arrows
            lam_s = np.linspace(-np.pi, np.pi, 49)
            th_s = np.linspace(0.0, np.pi, 25)
            ll_s, tt_s = np.meshgrid(lam_s, th_s)
            xs_s = np.sin(tt_s) * np.cos(ll_s)
            ys_s = np.sin(tt_s) * np.sin(ll_s)
            zs_s = np.cos(tt_s)
            self.traces.append(
                {
                    "type": "surface",
                    "x": _to_2d_float_grid(xs_s),
                    "y": _to_2d_float_grid(ys_s),
                    "z": _to_2d_float_grid(zs_s),
                    "colorscale": [[0, "#e2e8f0"], [1, "#cbd5e1"]],
                    "showscale": False,
                    "opacity": 0.45,
                    "name": "unit sphere",
                }
            )
            lam = np.linspace(-np.pi, np.pi, 17, endpoint=False)
            th = np.linspace(0.25, np.pi - 0.25, 9)
            ll, tt = np.meshgrid(lam, th)
            px = (np.sin(tt) * np.cos(ll)).ravel()
            py = (np.sin(tt) * np.sin(ll)).ravel()
            pz = np.cos(tt).ravel()
            c1, c2, c3 = ml.ml_get(cur, 1), ml.ml_get(cur, 2), ml.ml_get(cur, 3)
            pu = np.asarray(np.real(ml.feval(c1, px, py, pz)), dtype=np.float64).ravel()
            pv = np.asarray(np.real(ml.feval(c2, px, py, pz)), dtype=np.float64).ravel()
            pw = np.asarray(np.real(ml.feval(c3, px, py, pz)), dtype=np.float64).ravel()
            trace: dict[str, Any] = {
                "type": "cone",
                "x": _to_1d_float_list(px),
                "y": _to_1d_float_list(py),
                "z": _to_1d_float_list(pz),
                "u": _to_1d_float_list(pu),
                "v": _to_1d_float_list(pv),
                "w": _to_1d_float_list(pw),
                "sizemode": "scaled",
                "sizeref": 0.35,
                "anchor": "tail",
                "name": "spherefunv",
            }
            self._apply_color_settings(trace)
            self._ensure_scene(aspectmode="data")
            self.traces.append(trace)
            return
        if cls_name in ("chebfun3v", "ballfunv"):
            c1, c2, c3 = ml.ml_get(cur, 1), ml.ml_get(cur, 2), ml.ml_get(cur, 3)
            if cls_name == "ballfunv":
                g = np.linspace(-0.85, 0.85, 7)
                gx, gy, gz = np.meshgrid(g, g, g)
                mask = (gx * gx + gy * gy + gz * gz) <= 0.96
                px, py, pz = gx[mask], gy[mask], gz[mask]
            else:
                dom = np.asarray(ml.ml_getfield(c1, "domain"), dtype=np.float64).ravel()
                a, b, c, d, e, f_lim = (
                    tuple(float(v) for v in dom[:6])
                    if dom.size >= 6
                    else (-1.0, 1.0, -1.0, 1.0, -1.0, 1.0)
                )
                gx, gy, gz = np.meshgrid(
                    np.linspace(a, b, 6), np.linspace(c, d, 6), np.linspace(e, f_lim, 6)
                )
                px, py, pz = gx.ravel(), gy.ravel(), gz.ravel()
            pu = np.asarray(np.real(ml.feval(c1, px, py, pz)), dtype=np.float64).ravel()
            pv = np.asarray(np.real(ml.feval(c2, px, py, pz)), dtype=np.float64).ravel()
            pw = np.asarray(np.real(ml.feval(c3, px, py, pz)), dtype=np.float64).ravel()
            trace = {
                "type": "cone",
                "x": _to_1d_float_list(px),
                "y": _to_1d_float_list(py),
                "z": _to_1d_float_list(pz),
                "u": _to_1d_float_list(pu),
                "v": _to_1d_float_list(pv),
                "w": _to_1d_float_list(pw),
                "sizemode": "scaled",
                "sizeref": 0.4,
                "anchor": "tail",
                "name": cls_name,
            }
            self._apply_color_settings(trace)
            self._ensure_scene(aspectmode="data" if cls_name == "ballfunv" else "auto")
            self.traces.append(trace)
            return
        if len(args) >= 6:
            trace = {
                "type": "cone",
                "x": _to_float_list(args[0]),
                "y": _to_float_list(args[1]),
                "z": _to_float_list(args[2]),
                "u": _to_float_list(args[3]),
                "v": _to_float_list(args[4]),
                "w": _to_float_list(args[5]),
                "sizemode": "scaled",
                "sizeref": 0.4,
                "anchor": "tail",
                "name": "quiver3",
            }
            self._apply_color_settings(trace)
            self._ensure_scene(aspectmode="auto")
            self.traces.append(trace)

    def slice(self, *args: Any) -> None:
        """Render 3 orthogonal cross-section ``surface`` slices for ``chebfun3`` / ``ballfun``."""
        self._maybe_clear()
        if not args:
            return
        cur = args[0]
        cls_name = type(cur).__name__
        if cls_name not in ("chebfun3", "chebfun3t", "ballfun"):
            return
        n = 29
        if cls_name == "ballfun":
            a, b, c, d, e, f_lim = -1.0, 1.0, -1.0, 1.0, -1.0, 1.0
            sx, sy, sz = 0.0, 0.0, 0.0
        else:
            dom = np.asarray(ml.ml_getfield(cur, "domain"), dtype=np.float64).ravel()
            a, b, c, d, e, f_lim = (
                tuple(float(v) for v in dom[:6])
                if dom.size >= 6
                else (-1.0, 1.0, -1.0, 1.0, -1.0, 1.0)
            )
            sx = 0.5 * (a + b)
            sy = 0.5 * (c + d)
            sz = 0.5 * (e + f_lim)
        if len(args) >= 4:
            for idx_s, arg_s in enumerate(args[1:4]):
                vals_s = _to_float_list(arg_s)
                if vals_s and vals_s[0] is not None:
                    if idx_s == 0:
                        sx = float(vals_s[0])
                    elif idx_s == 1:
                        sy = float(vals_s[0])
                    else:
                        sz = float(vals_s[0])

        def _eval_slice(
            xx: NDArray[np.float64], yy: NDArray[np.float64], zz: NDArray[np.float64]
        ) -> NDArray[np.float64]:
            if cls_name == "ballfun":
                mask = (xx * xx + yy * yy + zz * zz) <= 1.0 + 1e-12
                out = np.full_like(xx, np.nan, dtype=np.float64)
                if np.any(mask):
                    vals = np.asarray(
                        np.real(ml.feval(cur, xx[mask], yy[mask], zz[mask])), dtype=np.float64
                    )
                    out[mask] = vals.ravel()
                return out
            return np.asarray(np.real(ml.feval(cur, xx, yy, zz)), dtype=np.float64)

        xv = np.linspace(a, b, n)
        yv = np.linspace(c, d, n)
        zv = np.linspace(e, f_lim, n)

        # Plane 1: z = sz
        x1, y1 = np.meshgrid(xv, yv)
        z1 = np.full_like(x1, sz)
        v1 = _eval_slice(x1, y1, z1)

        # Plane 2: y = sy
        x2, z2 = np.meshgrid(xv, zv)
        y2 = np.full_like(x2, sy)
        v2 = _eval_slice(x2, y2, z2)

        # Plane 3: x = sx
        y3, z3 = np.meshgrid(yv, zv)
        x3 = np.full_like(y3, sx)
        v3 = _eval_slice(x3, y3, z3)

        all_v = np.concatenate([v1.ravel(), v2.ravel(), v3.ravel()])
        fin = all_v[np.isfinite(all_v)]
        cmin = float(np.min(fin)) if fin.size else -1.0
        cmax = float(np.max(fin)) if fin.size else 1.0
        if self._cmin is not None:
            cmin = self._cmin
        if self._cmax is not None:
            cmax = self._cmax

        slices_data = [
            (x1, y1, z1, v1, f"z = {sz:.3g}", True),
            (x2, y2, z2, v2, f"y = {sy:.3g}", False),
            (x3, y3, z3, v3, f"x = {sx:.3g}", False),
        ]
        for xs_a, ys_a, zs_a, vs_a, lbl, show_cb in slices_data:
            trace: dict[str, Any] = {
                "type": "surface",
                "x": _to_2d_float_grid(xs_a),
                "y": _to_2d_float_grid(ys_a),
                "z": _to_2d_float_grid(zs_a),
                "surfacecolor": _to_2d_float_grid(vs_a),
                "colorscale": self._colorscale,
                "cmin": cmin,
                "cmax": cmax,
                "showscale": self._showscale and show_cb,
                "opacity": 0.92,
                "name": lbl,
            }
            self.traces.append(trace)
        self._ensure_scene(aspectmode="data" if cls_name == "ballfun" else "auto")

    def isosurface(self, *args: Any) -> None:
        """Render a 3D Plotly WebGL ``isosurface`` for ``chebfun3`` or ``ballfun``."""
        self._maybe_clear()
        if not args:
            return
        cur = args[0]
        cls_name = type(cur).__name__
        if cls_name not in ("chebfun3", "chebfun3t", "ballfun"):
            return
        n = 17
        if cls_name == "ballfun":
            a, b, c, d, e, f_lim = -1.0, 1.0, -1.0, 1.0, -1.0, 1.0
        else:
            dom = np.asarray(ml.ml_getfield(cur, "domain"), dtype=np.float64).ravel()
            a, b, c, d, e, f_lim = (
                tuple(float(v) for v in dom[:6])
                if dom.size >= 6
                else (-1.0, 1.0, -1.0, 1.0, -1.0, 1.0)
            )
        gx, gy, gz = np.meshgrid(
            np.linspace(a, b, n), np.linspace(c, d, n), np.linspace(e, f_lim, n), indexing="ij"
        )
        if cls_name == "ballfun":
            mask = (gx * gx + gy * gy + gz * gz) <= 1.0 + 1e-12
            vals = np.full_like(gx, np.nan, dtype=np.float64)
            if np.any(mask):
                v_in = np.asarray(
                    np.real(ml.feval(cur, gx[mask], gy[mask], gz[mask])), dtype=np.float64
                )
                vals[mask] = v_in.ravel()
        else:
            vals = np.asarray(np.real(ml.feval(cur, gx, gy, gz)), dtype=np.float64)
        fin = vals[np.isfinite(vals)]
        if fin.size == 0:
            return
        vmin, vmax = float(np.min(fin)), float(np.max(fin))
        if len(args) >= 2 and not isinstance(args[1], str):
            iso_list = [v for v in _to_float_list(args[1]) if v is not None]
            isomin = min(iso_list) if iso_list else 0.5 * (vmin + vmax)
            isomax = max(iso_list) if iso_list else isomin
            scount = max(1, len(iso_list))
        else:
            isomin = vmin + 0.25 * (vmax - vmin)
            isomax = vmin + 0.75 * (vmax - vmin)
            scount = 3
        trace: dict[str, Any] = {
            "type": "isosurface",
            "x": _to_1d_float_list(gx),
            "y": _to_1d_float_list(gy),
            "z": _to_1d_float_list(gz),
            "value": _to_1d_float_list(vals),
            "isomin": isomin,
            "isomax": isomax,
            "surface": {"count": scount},
            "opacity": 0.65,
            "caps": {"x": {"show": False}, "y": {"show": False}, "z": {"show": False}},
            "name": cls_name,
        }
        self._apply_color_settings(trace)
        self._ensure_scene(aspectmode="data" if cls_name == "ballfun" else "auto")
        self.traces.append(trace)

    def colorbar(self, mode: Any = "on") -> None:
        self._showscale = str(mode).strip().lower() != "off"
        if self.traces:
            self.traces[-1]["showscale"] = self._showscale

    def colormap(self, cmap: Any = "viridis") -> None:
        name = str(cmap).strip().lower()
        self._colorscale = _COLORSCALE_MAP.get(name, "Viridis")
        for tr in self.traces:
            if "colorscale" in tr:
                tr["colorscale"] = self._colorscale

    def shading(self, *_args: Any) -> None:
        return None

    def caxis(self, bounds: Any = None) -> None:
        if bounds is None:
            return
        vals = _to_float_list(bounds)
        if len(vals) == 2 and vals[0] is not None and vals[1] is not None:
            self._cmin, self._cmax = float(vals[0]), float(vals[1])
            for tr in self.traces:
                if tr.get("type") in ("surface", "contour", "heatmap", "cone", "isosurface"):
                    tr["cmin"] = self._cmin
                    tr["cmax"] = self._cmax

    def clim(self, bounds: Any = None) -> None:
        self.caxis(bounds)

    def zlim(self, bounds: Any) -> None:
        vals = _to_float_list(bounds)
        if len(vals) == 2:
            scene = self._ensure_scene()
            scene.setdefault("zaxis", {})["range"] = vals

    def arrowplot(self, *args: Any) -> None:
        self.plot(*args)

    def plot3(self, x: Any, y: Any, z: Any, *rest: Any) -> None:
        """Render 3D trajectory (WebGL ``scatter3d`` when ``enable_3d=True``, else 2D x–z)."""
        if self.enable_3d:
            self._maybe_clear()
            if _is_chebfun_like(x) and _is_chebfun_like(y) and _is_chebfun_like(z):
                dom_raw = x.domain if isinstance(x, Chebfun) else ml.ml_getfield(x, "domain")
                dom = np.asarray(dom_raw, dtype=np.float64).ravel()
                tt = np.linspace(float(dom[0]), float(dom[-1]), 400).reshape((-1, 1))
                xs = _to_float_list(self._eval_chebfun_on_grid(x, tt))
                ys = _to_float_list(self._eval_chebfun_on_grid(y, tt))
                zs = _to_float_list(self._eval_chebfun_on_grid(z, tt))
            else:
                xs = _to_float_list(x)
                ys = _to_float_list(y)
                zs = _to_float_list(z)
            fmt = rest[0] if rest and isinstance(rest[0], str) else None
            spec = _parse_fmt_spec(fmt) if fmt else {"color": None, "mode": "lines"}
            color = spec["color"] or self._next_color()
            self.traces.append(
                {
                    "type": "scatter3d",
                    "mode": str(spec["mode"]),
                    "x": xs,
                    "y": ys,
                    "z": zs,
                    "line": {"color": color, "width": 3},
                    "name": f"curve {len(self.traces) + 1}",
                }
            )
            self._ensure_scene(aspectmode="auto")
            return
        self.plot(x, z, *rest)
        if "title" not in self.layout:
            self.layout["title"] = {"text": "3D Trajectory (x–z projection)"}

    def quiver(self, *args: Any) -> None:
        """2D/ND quiver in Plotly (``chebfun2v``, ``diskfunv``, ``spherefunv``, or arrays)."""
        if args:
            cls_name = type(args[0]).__name__
            if cls_name == "spherefunv":
                self.quiver3(*args)
                return
            if cls_name in ("chebfun2v", "diskfunv"):
                self._maybe_clear()
                c1, c2 = ml.ml_get(args[0], 1), ml.ml_get(args[0], 2)
                if cls_name == "diskfunv":
                    g = np.linspace(-0.92, 0.92, 13)
                    gx, gy = np.meshgrid(g, g)
                    mask = (gx * gx + gy * gy) <= 0.96
                    px, py = gx[mask], gy[mask]
                    scale_dom = 2.0
                    self.axis("equal")
                else:
                    dom = np.asarray(ml.ml_getfield(c1, "domain"), dtype=np.float64).ravel()
                    a, b, c, d = (
                        (float(dom[0]), float(dom[1]), float(dom[2]), float(dom[3]))
                        if dom.size >= 4
                        else (-1.0, 1.0, -1.0, 1.0)
                    )
                    gx, gy = np.meshgrid(np.linspace(a, b, 13), np.linspace(c, d, 13))
                    px, py = gx.ravel(), gy.ravel()
                    scale_dom = max(b - a, d - c)
                pu = np.asarray(np.real(ml.feval(c1, px, py)), dtype=np.float64).ravel()
                pv = np.asarray(np.real(ml.feval(c2, px, py)), dtype=np.float64).ravel()
                mags = np.hypot(pu, pv)
                max_mag = float(np.nanmax(mags)) if mags.size and np.any(np.isfinite(mags)) else 1.0
                arrow_scale = (0.075 * scale_dom / max_mag) if max_mag > 1e-14 else 0.0
                seg_x: list[float | None] = []
                seg_y: list[float | None] = []
                for xi, yi, ui, vi in zip(px, py, pu, pv, strict=True):
                    if not (np.isfinite(ui) and np.isfinite(vi)):
                        continue
                    dx = arrow_scale * float(ui)
                    dy = arrow_scale * float(vi)
                    x2, y2 = float(xi) + dx, float(yi) + dy
                    # Shaft + small arrowhead wings
                    hx1 = x2 - 0.25 * dx - 0.14 * dy
                    hy1 = y2 - 0.25 * dy + 0.14 * dx
                    hx2 = x2 - 0.25 * dx + 0.14 * dy
                    hy2 = y2 - 0.25 * dy - 0.14 * dx
                    seg_x.extend([float(xi), x2, None, hx1, x2, hx2, None])
                    seg_y.extend([float(yi), y2, None, hy1, y2, hy2, None])
                self._add_trace(seg_x, seg_y, fmt="b-", name=cls_name)
                return
        if (
            len(args) >= 4
            and not isinstance(args[0], (Chebop,))
            and type(args[0]).__name__ != "chebop"
        ):
            xs = _to_float_list(args[0])
            ys = _to_float_list(args[1])
            us = _to_float_list(args[2])
            vs = _to_float_list(args[3])
            n = min(len(xs), len(ys), len(us), len(vs))
            if n == 0:
                return
            seg_x = []
            seg_y = []
            for i in range(n):
                xi, yi, ui, vi = xs[i], ys[i], us[i], vs[i]
                if xi is None or yi is None or ui is None or vi is None:
                    continue
                seg_x.extend([xi, xi + 0.25 * ui, None])
                seg_y.extend([yi, yi + 0.25 * vi, None])
            self._add_trace(seg_x, seg_y, fmt="k-", name="quiver")
            return
        # Graceful no-op fallback for chebop phase-plane quiver(N, box) so snippets don't fail
        if len(args) >= 2:
            box = _to_float_list(args[1])
            if len(box) == 4:
                self.xlim([box[0], box[1]])
                self.ylim([box[2], box[3]])

    def semilogy(self, *args: Any) -> None:
        self.plot(*args)
        _, yk = self._axis_keys()
        self.layout.setdefault(yk, {})["type"] = "log"

    def semilogx(self, *args: Any) -> None:
        self.plot(*args)
        xk, _ = self._axis_keys()
        self.layout.setdefault(xk, {})["type"] = "log"

    def loglog(self, *args: Any) -> None:
        self.plot(*args)
        xk, yk = self._axis_keys()
        self.layout.setdefault(xk, {})["type"] = "log"
        self.layout.setdefault(yk, {})["type"] = "log"

    def axis(self, spec: Any = None) -> None:
        if spec is None:
            return
        if isinstance(spec, str):
            s = spec.strip().lower()
            if s == "equal":
                xk, yk = self._axis_keys()
                self.layout.setdefault(yk, {})["scaleanchor"] = xk.replace("xaxis", "x")
                self.layout[yk]["scaleratio"] = 1
            return
        vals = _to_float_list(spec)
        if len(vals) == 4:
            self.xlim([vals[0], vals[1]])
            self.ylim([vals[2], vals[3]])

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
            xk, _ = self._axis_keys()
            self.layout.setdefault(xk, {})["range"] = vals

    def ylim(self, bounds: Any) -> None:
        vals = _to_float_list(bounds)
        if len(vals) == 2:
            _, yk = self._axis_keys()
            self.layout.setdefault(yk, {})["range"] = vals

    def clf(self) -> None:
        self.traces = []
        self.hold_on = False
        self.subplot_grid = (1, 1)
        self.active_subplot = 1

    def fill(self, *args: Any) -> None:
        self._maybe_clear()
        if len(args) < 2:
            return
        x, y = args[0], args[1]
        c: Any = args[2] if len(args) >= 3 else None
        if _is_chebfun_like(x) and _is_chebfun_like(y):
            dom_raw = x.domain if isinstance(x, Chebfun) else ml.ml_getfield(x, "domain")
            dom = np.asarray(dom_raw, dtype=np.float64).ravel()
            tt = np.linspace(float(dom[0]), float(dom[-1]), 300).reshape((-1, 1))
            xs = _to_float_list(self._eval_chebfun_on_grid(x, tt))
            ys = _to_float_list(self._eval_chebfun_on_grid(y, tt))
        elif _is_chebfun_like(x):
            xs, cols, _ = self._sample_chebfun_cols(x, n_pts=300)
            ys = cols[0] if cols else []
            c = y
        else:
            xs = _to_float_list(x)
            ys = _to_float_list(y)
        col = "#93c5fd"
        if isinstance(c, str):
            col = _PLOT_COLORS.get(c.strip(), c.strip())
        elif c is not None:
            rgb = _to_float_list(c)
            if len(rgb) == 3 and all(v is not None for v in rgb):
                r_c, g_c, b_c = (
                    int(round(max(0.0, min(1.0, float(v))) * 255)) for v in rgb if v is not None
                )
                col = f"rgba({r_c},{g_c},{b_c},0.45)"
        self._add_trace(xs, ys, fmt="-", name="fill")
        self.traces[-1]["fill"] = "toself"
        self.traces[-1]["fillcolor"] = col

    def ishold(self) -> Any:
        return ml.true if self.hold_on else ml.false

    def zlabel(self, text: Any = "") -> None:
        scene = self._ensure_scene()
        scene.setdefault("zaxis", {})["title"] = {"text": str(text)}

    def box(self, *_args: Any) -> None:
        return None

    def view(self, *args: Any) -> None:
        if len(args) == 1:
            dim = ml.ml_int(args[0])
            az, el = (0.0, 90.0) if dim == 2 else (-37.5, 30.0)
        elif len(args) >= 2:
            az = float(ml.ml_scalar(args[0]))
            el = float(ml.ml_scalar(args[1]))
        else:
            return
        az_r = math.radians(az - 90.0)
        el_r = math.radians(el)
        dist = 2.1
        scene = self._ensure_scene()
        scene["camera"] = {
            "eye": {
                "x": round(dist * math.cos(el_r) * math.cos(az_r), 4),
                "y": round(dist * math.cos(el_r) * math.sin(az_r), 4),
                "z": round(dist * math.sin(el_r), 4),
            }
        }

    def text(self, *_args: Any) -> None:
        return None

    def gca(self) -> Any:
        return None

    def gcf(self) -> Any:
        return None

    def figure(self, *_args: Any) -> None:
        return None

    def shg(self) -> None:
        return None

    def drawnow(self) -> None:
        return None

    def format_cmd(self, *_args: Any) -> None:
        return None

    def to_figures(self) -> list[dict[str, Any]]:
        if not self.traces:
            return []
        layout = dict(self.layout)
        _3d_types = {"surface", "mesh3d", "scatter3d", "cone", "isosurface"}
        if all(t.get("type") in _3d_types for t in self.traces):
            layout.pop("xaxis", None)
            layout.pop("yaxis", None)
            if "scene" in layout:
                layout.setdefault("margin", {"l": 12, "r": 12, "t": 38, "b": 12})
        return [{"data": self.traces, "layout": layout}]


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


_ND_PUBLIC_SYMBOLS: tuple[str, ...] = (
    "chebfun2",
    "chebfun2v",
    "chebop2",
    "spherefun",
    "spherefunv",
    "diskfun",
    "diskfunv",
    "chebfun3",
    "chebfun3t",
    "chebfun3v",
    "ballfun",
    "ballfunv",
    "spinop",
    "spinop2",
    "spinop3",
    "spinopsphere",
    "spinpref",
    "spinpref2",
    "spinpref3",
    "spinprefsphere",
    "spinscheme",
    "expinteg",
    "imex",
    "spin",
    "spin2",
    "spin3",
    "spinsphere",
    "spincomp",
    "chebpts2",
    "chebpts3",
    "paduapts",
    "randnfun2",
    "randnfundisk",
    "randnfunsphere",
    "randnfun3",
    "randnfunball",
    "scribble",
)

_ND_PLOT_FUNCS: tuple[str, ...] = (
    "surf",
    "mesh",
    "contour",
    "contourf",
    "pcolor",
    "imagesc",
    "quiver3",
    "slice",
    "isosurface",
    "colorbar",
    "colormap",
    "shading",
    "caxis",
    "clim",
    "zlim",
)

_ND_METHOD_NAMES: tuple[str, ...] = (
    "lap",
    "laplacian",
    "biharm",
    "biharmonic",
    "grad",
    "gradient",
    "div",
    "divergence",
    "curl",
    "sum2",
    "sum3",
    "integral2",
    "integral3",
    "minandmax2",
    "minandmax3",
    "mean2",
    "mean3",
    "vscale",
    "pivots",
    "helmholtz",
    "poisson",
    "rotate",
    "vorticity",
    "pot",
)


def _lazy_nd_callable(attr_name: str) -> Any:
    def _proxy(*args: Any, **kwargs: Any) -> Any:
        if not has_nd_overlay():
            msg = f"{attr_name} requires the 2D/3D ND bundle ('chebfun_nd.zip')."
            raise RuntimeError(msg)
        nd_mod = importlib.import_module("chebfun_nd")
        fn = getattr(nd_mod, attr_name)
        return fn(*args, **kwargs)

    _proxy.__name__ = attr_name
    return _proxy


def _build_playground_symbol_table() -> MatlabSymbolTable:
    extra_funcs = {
        "chebfun",
        "chebop",
        "chebmatrix",
        "cheboppref",
        "chebfunpref",
        "standardChop",
        "aaa",
        "aaatrig",
        "randnfun",
        "quantumstates",
        "heaviside",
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
        "plot3",
        "arrowplot",
        "quiver",
        "fill",
        "plotcoeffs",
        "semilogy",
        "semilogx",
        "loglog",
        "subplot",
        "hold",
        "ishold",
        "title",
        "xlabel",
        "ylabel",
        "zlabel",
        "legend",
        "grid",
        "axis",
        "xlim",
        "ylim",
        "clf",
        "figure",
        "shg",
        "drawnow",
        "box",
        "view",
        "text",
        "gca",
        "gcf",
        "format",
        "roots",
        "minandmax",
        "chebcoeffs",
        "trigcoeffs",
        "mean",
        "disp",
        "feval",
        "deriv",
        "jump",
        "domain",
        "simplify",
        "restrict",
        "join",
        "linearize",
        "adjoint",
        "fred",
        "volt",
        *_ND_PUBLIC_SYMBOLS,
        *_ND_PLOT_FUNCS,
        *_ND_METHOD_NAMES,
    }
    return MatlabSymbolTable(workspace_functions=extra_funcs)


def _code_likely_needs_full1d(code: str) -> bool:
    """Heuristic check for MATLAB/Chebfun constructs that require the ``full1d`` v5 stack."""
    import re

    return bool(
        re.search(
            r"\b(round|floor|ceil|fix|sign|heaviside|splitting|trig|periodic|randnfun|"
            r"quantumstates|chebmatrix|maxnorm|solveivp|ode113|ode45|ode15s|ode23|ultraS|"
            r"trigcolloc|trigspec|chebcolloc2)\b|chebop\s*\(\s*@|[<>]|'t'",
            code,
        )
    )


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


def run_matlab(code: str, enable_3d: bool = False) -> str:
    """Compile MATLAB source via ``matlab-antlr -> matlab-ir -> matlab-backends`` and execute it."""
    t0 = time.perf_counter()
    stdout_buf = io.StringIO()
    plotter = PlotSession(enable_3d=enable_3d)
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
            "chebmatrix",
            "cheboppref",
            "chebfunpref",
            "chebtech",
            "chebtech2",
            "standardChop",
            "aaa",
            "aaatrig",
            "randnfun",
            "quantumstates",
            "heaviside",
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
            "plot3",
            "arrowplot",
            "quiver",
            "fill",
            "plotcoeffs",
            "semilogy",
            "semilogx",
            "loglog",
            "subplot",
            "hold",
            "ishold",
            "title",
            "xlabel",
            "ylabel",
            "zlabel",
            "legend",
            "grid",
            "axis",
            "xlim",
            "ylim",
            "clf",
            "figure",
            "shg",
            "drawnow",
            "box",
            "view",
            "text",
            "gca",
            "gcf",
            "format",
            "_ml_show",
            *_ND_PUBLIC_SYMBOLS,
            *_ND_PLOT_FUNCS,
        )
        chebfun_method_names = (
            "deriv",
            "jump",
            "domain",
            "simplify",
            "restrict",
            "join",
            "linearize",
            "adjoint",
            "fred",
            "volt",
            "cheb2cell",
            "quasi2cheb",
            *_ND_METHOD_NAMES,
        )
        all_aliases = {name: name for name in (*alias_names, *chebfun_method_names)}
        generated_python = emit_module(
            mod_display,
            symbol_aliases=all_aliases,
            source_text=code,
        )

        # When the full translated 1D stack is mounted, run directly on translated @chebfun/@chebop
        is_full = has_full_chebop()
        if is_full:
            chebfunpref.setDefaults("factory")
            cheboppref.setDefaults("factory")
        chebfun_sym: Any = cb.chebfun_v5 if is_full else chebfun
        chebop_sym: Any = cb.chebop_v5 if is_full else chebop
        chebmatrix_sym: Any = cb.chebmatrix if is_full else _lazy_target_callable("chebmatrix")
        eigs_sym: Any = ml.eigs if is_full else eigs
        expm_sym: Any = ml.expm if is_full else expm
        randnfun_sym: Any = cb.randnfun if is_full else _lazy_target_callable("randnfun")

        def _quantumstates_sym(*a: Any) -> Any:
            if not is_full:
                raise Full1DRequiredError("quantumstates requires the 'full1d' bundle.")
            return ml.ml_dispatch("quantumstates", *a)

        def _heaviside_sym(*a: Any) -> Any:
            if not is_full:
                raise Full1DRequiredError("heaviside requires the 'full1d' bundle.")
            return ml.ml_dispatch("heaviside", *a)

        # Resolve optional full1d class handles directly if available so `@ultraS` passes the class
        ultraS_sym: Any = cb.ultraS if is_full else _lazy_target_callable("ultraS")
        chebcolloc2_sym: Any = cb.chebcolloc2 if is_full else _lazy_target_callable("chebcolloc2")
        trigcolloc_sym: Any = cb.trigcolloc if is_full else _lazy_target_callable("trigcolloc")
        trigspec_sym: Any = cb.trigspec if is_full else _lazy_target_callable("trigspec")

        exec_ns: dict[str, Any] = {
            "ml": ml,
            "chebfun": chebfun_sym,
            "chebop": chebop_sym,
            "chebmatrix": chebmatrix_sym,
            "cheboppref": cheboppref,
            "chebfunpref": chebfunpref,
            "chebtech": chebtech,
            "chebtech2": chebtech2,
            "standardChop": standardChop,
            "aaa": aaa,
            "aaatrig": _lazy_target_callable("aaatrig"),
            "randnfun": randnfun_sym,
            "quantumstates": _quantumstates_sym,
            "heaviside": _heaviside_sym,
            "bary": _lazy_target_callable("bary"),
            "baryWeights": _lazy_target_callable("baryWeights"),
            "diffmat": _lazy_target_callable("diffmat"),
            "chebpts": chebtech2.chebpts,
            "legpts": _lazy_target_callable("legpts"),
            "padeapprox": _lazy_target_callable("padeapprox"),
            "minimax": _lazy_target_callable("minimax"),
            "eigs": eigs_sym,
            "expm": expm_sym,
            "solvebvp": _solvebvp_wrapper,
            "solveivp": _solveivp_wrapper,
            "ultraS": ultraS_sym,
            "chebcolloc2": chebcolloc2_sym,
            "trigcolloc": trigcolloc_sym,
            "trigspec": trigspec_sym,
            "plot": plotter.plot,
            "plot3": plotter.plot3,
            "arrowplot": plotter.arrowplot,
            "quiver": plotter.quiver,
            "fill": plotter.fill,
            "plotcoeffs": plotter.plotcoeffs,
            "semilogy": plotter.semilogy,
            "semilogx": plotter.semilogx,
            "loglog": plotter.loglog,
            "subplot": plotter.subplot,
            "hold": plotter.hold,
            "ishold": plotter.ishold,
            "title": plotter.title,
            "xlabel": plotter.xlabel,
            "ylabel": plotter.ylabel,
            "zlabel": plotter.zlabel,
            "legend": plotter.legend,
            "grid": plotter.grid,
            "axis": plotter.axis,
            "xlim": plotter.xlim,
            "ylim": plotter.ylim,
            "clf": plotter.clf,
            "figure": plotter.figure,
            "shg": plotter.shg,
            "drawnow": plotter.drawnow,
            "box": plotter.box,
            "view": plotter.view,
            "text": plotter.text,
            "gca": plotter.gca,
            "gcf": plotter.gcf,
            "format": plotter.format_cmd,
            "surf": plotter.surf,
            "mesh": plotter.mesh,
            "contour": plotter.contour,
            "contourf": plotter.contourf,
            "pcolor": plotter.pcolor,
            "imagesc": plotter.imagesc,
            "quiver3": plotter.quiver3,
            "slice": plotter.slice,
            "isosurface": plotter.isosurface,
            "colorbar": plotter.colorbar,
            "colormap": plotter.colormap,
            "shading": plotter.shading,
            "caxis": plotter.caxis,
            "clim": plotter.clim,
            "zlim": plotter.zlim,
            "_ml_show": _ml_show,
        }
        is_nd = has_nd_overlay()
        nd_mod: Any = importlib.import_module("chebfun_nd") if is_nd else None
        for _nd_name in _ND_PUBLIC_SYMBOLS:
            if nd_mod is not None and hasattr(nd_mod, _nd_name):
                exec_ns[_nd_name] = getattr(nd_mod, _nd_name)
            else:
                exec_ns[_nd_name] = _lazy_nd_callable(_nd_name)
        for _mname in chebfun_method_names:
            exec_ns[_mname] = lambda *a, _n=_mname: ml.ml_dispatch(_n, *a)

        # Temporarily route ml.* plotting calls (e.g. from quantumstates/spin) to plotter
        _ml_plot_hooks: dict[str, Any] = {
            "plot": plotter.plot,
            "surf": plotter.surf,
            "mesh": plotter.mesh,
            "contour": plotter.contour,
            "contourf": plotter.contourf,
            "pcolor": plotter.pcolor,
            "imagesc": plotter.imagesc,
            "quiver": plotter.quiver,
            "quiver3": plotter.quiver3,
            "slice": plotter.slice,
            "isosurface": plotter.isosurface,
            "colorbar": plotter.colorbar,
            "colormap": plotter.colormap,
            "shading": plotter.shading,
            "caxis": plotter.caxis,
            "clim": plotter.clim,
            "zlim": plotter.zlim,
            "zlabel": plotter.zlabel,
            "view": plotter.view,
            "hold": plotter.hold,
            "axis": plotter.axis,
            "xlim": plotter.xlim,
            "ylim": plotter.ylim,
            "grid": plotter.grid,
            "title": plotter.title,
            "xlabel": plotter.xlabel,
            "ylabel": plotter.ylabel,
            "legend": plotter.legend,
            "subplot": plotter.subplot,
            "clf": plotter.clf,
        }
        _saved_ml_hooks = {k: getattr(ml, k, None) for k in _ml_plot_hooks}
        try:
            for k, fn_hook in _ml_plot_hooks.items():
                setattr(ml, k, fn_hook)
            with contextlib.redirect_stdout(stdout_buf):
                exec(compile(generated_python, "<playground.m>", "exec"), exec_ns)
        finally:
            for k, prev_fn in _saved_ml_hooks.items():
                if prev_fn is not None:
                    setattr(ml, k, prev_fn)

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
            elif _nd_class_name(val) in ("chebfun2", "spherefun", "diskfun"):
                try:
                    rk = ml.ml_int(ml.ml_dispatch("rank", val))
                    metrics.append({"label": f"rank({var_name})", "value": str(rk)})
                except Exception:
                    pass
            elif _nd_class_name(val) in ("chebfun3", "ballfun"):
                try:
                    s3 = float(np.real(ml.ml_scalar(ml.ml_dispatch("sum3", val))))
                    metrics.append({"label": f"sum3({var_name})", "value": f"{s3:.6g}"})
                except Exception:
                    pass

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return json.dumps(
            {
                "ok": True,
                "profile": get_loaded_profile(),
                "nd_loaded": has_nd_overlay(),
                "stdout": stdout_buf.getvalue(),
                "figures": plotter.to_figures(),
                "metrics": metrics[:6],
                "generated_python": generated_python,
                "ir_summary": ir_summary,
                "error": "",
                "elapsed_ms": round(elapsed_ms, 1),
            },
            allow_nan=False,
        )
    except Exception as exc:
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        err_msg = str(exc)
        needs_full1d = (not has_full_chebop()) and (
            isinstance(exc, Full1DRequiredError)
            or "full1d" in err_msg.lower()
            or "lite" in err_msg.lower()
            or _code_likely_needs_full1d(code)
            or isinstance(exc, (TypeError, ValueError, AttributeError))
        )
        return json.dumps(
            {
                "ok": False,
                "profile": get_loaded_profile(),
                "nd_loaded": has_nd_overlay(),
                "needs_full1d": needs_full1d,
                "stdout": stdout_buf.getvalue(),
                "figures": plotter.to_figures(),
                "metrics": metrics[:6],
                "generated_python": generated_python,
                "ir_summary": ir_summary,
                "error": f"{type(exc).__name__}: {exc}\n{traceback.format_exc()}",
                "elapsed_ms": round(elapsed_ms, 1),
            },
            allow_nan=False,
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
