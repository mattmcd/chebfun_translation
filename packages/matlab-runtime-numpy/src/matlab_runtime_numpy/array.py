"""Core MATLAB array semantics: 2D-minimum arrays, 1-based indexing, concatenation, operators."""

from __future__ import annotations

import sys
from collections.abc import Iterator
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import linalg as sp_linalg
from scipy import sparse as sp_sparse
from scipy.sparse import linalg as sp_sparse_linalg

from matlab_runtime_numpy.context import (
    MatlabObject,
    MatlabStruct,
    _caller_inside_class,
    _CellList,
    _flatten_csl,
    ml_find_method_owner,
    ml_object_class,
    ml_subsasgn,
    ml_subsasgn_cell,
    ml_subsref,
    ml_subsref_cell,
)

ML_COLON: slice = slice(None)


def _is_matlab_obj(x: Any) -> bool:
    t = type(x)
    if t is float or t is int or t is bool or t is complex or t is str:
        return False
    if t is np.ndarray:
        if x.dtype.kind != "O":
            return False
        return x.size > 0 and isinstance(x.flat[0], MatlabObject)
    return isinstance(x, (MatlabObject, MatlabStruct))


def ml_empty(dtype: Any = np.float64) -> NDArray[Any]:
    """Return a canonical MATLAB ``[]`` empty ``(0, 0)`` array."""
    return np.empty((0, 0), dtype=dtype)


def ml_array(x: Any) -> NDArray[Any]:
    """Convert *x* into a NumPy array enforcing MATLAB's 2D-minimum semantics.

    - ``None`` -> ``(0, 0)`` float64 array.
    - Scalars -> ``(1, 1)`` array.
    - 1D arrays -> ``(1, N)`` row vector.
    - 2D+ arrays -> preserved unchanged.
    """
    t = type(x)
    if t is np.ndarray:
        arr_x: NDArray[Any] = x
        nd = arr_x.ndim
        if nd == 2:
            return arr_x
        if nd == 1:
            return arr_x.reshape((1, arr_x.shape[0]))
        if nd == 0:
            return arr_x.reshape((1, 1))
        return _squeeze_trailing_singletons(arr_x)
    if t is float or t is int:
        return np.array([[float(x)]], dtype=np.float64)
    if t is bool:
        return np.array([[x]], dtype=np.bool_)
    if t is complex:
        return np.array([[x]], dtype=np.complex128)
    if x is None:
        return ml_empty()
    if t is _CellList:
        if not x:
            return ml_empty()
        cat_res = ml_horzcat(*x)
        if isinstance(cat_res, list):
            return cat_res  # type: ignore[return-value]
        return ml_array(cat_res)
    if isinstance(x, np.ndarray):
        if x.ndim == 0:
            return x.reshape((1, 1))
        if x.ndim == 1:
            return x.reshape((1, x.shape[0]))
        if x.ndim > 2:
            return _squeeze_trailing_singletons(x)
        return x
    if isinstance(x, (bool, np.bool_)):
        return np.array([[bool(x)]], dtype=np.bool_)
    if isinstance(x, (int, np.integer, float, np.floating)):
        return np.array([[float(x)]], dtype=np.float64)
    if isinstance(x, (complex, np.complexfloating)):
        return np.array([[complex(x)]], dtype=np.complex128)
    if sp_sparse.issparse(x):
        return np.asarray(x.toarray())
    arr = np.asarray(x)
    if arr.size == 0 and arr.ndim <= 1:
        return ml_empty()
    if arr.ndim == 0:
        return arr.reshape((1, 1))
    if arr.ndim == 1:
        return arr.reshape((1, arr.shape[0]))
    if np.issubdtype(arr.dtype, np.integer):
        return arr.astype(np.float64)
    return arr


def ml_scalar(x: Any) -> Any:
    """Extract a Python scalar from a ``(1, 1)`` array or numeric scalar."""
    if isinstance(x, np.ndarray):
        if x.size != 1:
            msg = f"Expected scalar (size 1), got array with shape {x.shape}"
            raise ValueError(msg)
        val = x.reshape(-1)[0]
        return val.item() if isinstance(val, np.generic) else val
    if isinstance(x, np.generic):
        return x.item()
    return x


def ml_int(x: Any) -> int:
    """Convert a MATLAB numeric scalar to a Python ``int``."""
    val = ml_scalar(x)
    if isinstance(val, complex):
        if val.imag != 0:
            msg = f"Expected real integer index, got {val}"
            raise ValueError(msg)
        val = val.real
    return int(round(float(val)))


def ml_bool(x: Any) -> bool:
    """Evaluate MATLAB truthiness (``if cond`` / ``while cond``).

    Empty arrays are ``False``; non-empty arrays are ``True`` iff every element
    is non-zero.
    """
    t = type(x)
    if t is bool:
        return bool(x)
    if t is np.ndarray:
        if x.size == 1:
            return bool(x.item() != 0)
        if x.size == 0:
            return False
        return bool(np.all(x != 0))
    if t is int or t is float or t is complex:
        return bool(x != 0)
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (int, float, complex, np.number)):
        return bool(x != 0)
    if isinstance(x, np.ndarray):
        if x.size == 0:
            return False
        return bool(np.all(x != 0))
    return bool(x)


def ml_copy(x: Any) -> Any:
    """Copy-on-Write helper for mutated MATLAB arrays, structs, and value objects."""
    if isinstance(x, np.ndarray):
        return x.copy()
    if isinstance(x, (MatlabObject, MatlabStruct)):
        return x.copy()
    if isinstance(x, list):
        return [list(r) if isinstance(r, list) else r for r in x]
    return x


def _is_int_like(v: float) -> bool:
    return np.isfinite(v) and float(v).is_integer()


def ml_colon(start: Any, stop: Any, step: Any = 1) -> NDArray[np.float64]:
    """MATLAB colon vector ``start:step:stop`` as a ``(1, N)`` float64 row vector."""
    for part in (start, stop, step):
        if isinstance(part, np.ndarray) and part.size == 0:
            return np.empty((1, 0), dtype=np.float64)
    s0 = float(ml_scalar(start))
    s1 = float(ml_scalar(stop))
    dt = float(ml_scalar(step))

    if dt == 0.0:
        return np.empty((1, 0), dtype=np.float64)
    if (dt > 0 and s0 > s1) or (dt < 0 and s0 < s1):
        return np.empty((1, 0), dtype=np.float64)

    if _is_int_like(s0) and _is_int_like(s1) and _is_int_like(dt):
        i0, i1, idt = int(s0), int(s1), int(dt)
        count = (i1 - i0) // idt + 1
        if count <= 0:
            return np.empty((1, 0), dtype=np.float64)
        vec = np.arange(count, dtype=np.float64) * float(idt) + float(i0)
        return vec.reshape((1, count))

    tol = 2.0 * np.finfo(np.float64).eps * max(abs(s0), abs(s1), abs(dt), 1.0)
    span = (s1 - s0) / dt
    if span < -tol:
        return np.empty((1, 0), dtype=np.float64)
    n = int(np.floor(span + 1e-12)) + 1
    if n <= 0:
        return np.empty((1, 0), dtype=np.float64)
    vec = s0 + np.arange(n, dtype=np.float64) * dt
    # Drop final point if rounding pushed it beyond stop
    if (dt > 0 and vec[-1] > s1 + tol) or (dt < 0 and vec[-1] < s1 - tol):
        vec = vec[:-1]
    return vec.reshape((1, vec.size))


def ml_horzcat(*items: Any) -> Any:
    """MATLAB horizontal concatenation ``[a, b, ...]``."""
    flat_items = tuple(_flatten_csl(items))
    if not flat_items:
        return ml_empty()
    items = flat_items
    owner = ml_find_method_owner("horzcat", items)
    if owner is not None:
        cls, attr_name = owner
        return getattr(cls, attr_name)(*items)
    if any(isinstance(item, str) for item in items):
        parts: list[str] = []
        for item in items:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, np.ndarray) and item.size == 0:
                continue
            else:
                parts.append(str(item))
        return "".join(parts)
    if any(isinstance(item, list) for item in items):
        # Cell array horizontal concatenation
        non_empty_cells = [
            it for it in items if not (isinstance(it, np.ndarray) and it.size == 0)
        ]
        if not non_empty_cells:
            return []
        rows: list[list[Any]] = []
        for it in non_empty_cells:
            cell_it = it if isinstance(it, list) else [[it]]
            if not cell_it:
                continue
            if not rows:
                rows = [list(r) for r in cell_it]
            else:
                for idx_r, r in enumerate(cell_it):
                    rows[idx_r].extend(r)
        return rows
    arrays = [ml_array(item) for item in items]
    non_empty = [a for a in arrays if not (a.size == 0 and a.shape == (0, 0))]
    if not non_empty:
        return ml_empty()
    # Skip 0-column empties when non-empty rows exist with matching row count
    non_zero = [a for a in non_empty if a.size > 0]
    if not non_zero:
        if len({a.shape[0] for a in non_empty}) > 1:
            return ml_empty()
        chosen = non_empty
    else:
        chosen = non_zero
    max_ndim = max(a.ndim for a in chosen)
    if max_ndim > 2:
        chosen = [a.reshape(a.shape + (1,) * (max_ndim - a.ndim)) for a in chosen]
    return np.concatenate(chosen, axis=1)


def ml_vertcat(*items: Any) -> Any:
    """MATLAB vertical concatenation ``[a; b; ...]``."""
    flat_items = tuple(_flatten_csl(items))
    if not flat_items:
        return ml_empty()
    items = flat_items
    owner = ml_find_method_owner("vertcat", items)
    if owner is not None:
        cls, attr_name = owner
        return getattr(cls, attr_name)(*items)
    if any(isinstance(item, list) for item in items):
        rows: list[list[Any]] = []
        for it in items:
            if isinstance(it, np.ndarray) and it.size == 0:
                continue
            cell_it = it if isinstance(it, list) else [[it]]
            rows.extend(list(r) for r in cell_it)
        return rows
    arrays = [ml_array(item) for item in items]
    non_empty = [a for a in arrays if not (a.size == 0 and a.shape == (0, 0))]
    if not non_empty:
        return ml_empty()
    non_zero = [a for a in non_empty if a.size > 0]
    chosen = non_zero if non_zero else non_empty
    max_ndim = max(a.ndim for a in chosen)
    if max_ndim > 2:
        chosen = [a.reshape(a.shape + (1,) * (max_ndim - a.ndim)) for a in chosen]
    return np.concatenate(chosen, axis=0)


def ml_end(arr: Any, dim: int, total_dims: int) -> Any:
    """MATLAB ``end`` keyword inside indexing for 0-based *dim* out of *total_dims*."""
    obj_cls = ml_object_class(arr)
    if obj_cls is not None and not _caller_inside_class(arr) and hasattr(obj_cls, "end"):
        return obj_cls.end(arr, dim + 1, total_dims)
    if isinstance(arr, list):
        if not arr:
            return 0
        if isinstance(arr[0], list):
            nrows, ncols = len(arr), len(arr[0])
            if total_dims <= 1:
                return nrows * ncols
            return nrows if dim == 0 else (ncols if dim == 1 else 1)
        return len(arr)
    if isinstance(arr, str):
        return len(arr) if (total_dims <= 1 or dim == 1) else 1
    if isinstance(arr, MatlabObject):
        if _caller_inside_class(arr):
            return 1
        if hasattr(arr, "size"):
            sz = ml_array(arr.size())
            if total_dims <= 1:
                prod_val = float(np.prod(sz))
                return prod_val if not np.isfinite(prod_val) else int(prod_val)
            flat = sz.ravel(order="F")
            val = float(flat[dim]) if dim < flat.size else 1.0
            return val if not np.isfinite(val) else int(val)
        if hasattr(arr, "length"):
            return int(ml_scalar(arr.length()))
    a = ml_array(arr)
    if total_dims <= 1:
        return int(a.size)
    if dim < a.ndim:
        return int(a.shape[dim])
    return 1


def _is_colon_index(idx: Any) -> bool:
    if isinstance(idx, slice) and idx == ML_COLON:
        return True
    if isinstance(idx, str) and idx == ":":
        return True
    if isinstance(idx, np.ndarray) and idx.size == 1 and idx.dtype.kind in ("U", "S", "O"):
        return bool(idx.flat[0] == ":")
    return False


def _normalize_1d_index(idx: Any, dim_size: int) -> tuple[NDArray[np.intp], bool]:
    """Return ``(0-based intp array, was_scalar)`` for a single MATLAB dimension index."""
    if _is_colon_index(idx):
        return np.arange(dim_size, dtype=np.intp), False

    if isinstance(idx, (bool, np.bool_)):
        return (np.array([0], dtype=np.intp) if bool(idx) else np.empty(0, dtype=np.intp)), False

    if isinstance(idx, (int, float, np.number)):
        pos = ml_int(idx) - 1
        if pos < 0 or pos >= dim_size:
            msg = f"Index {pos + 1} exceeds array dimension size {dim_size}"
            raise IndexError(msg)
        return np.array([pos], dtype=np.intp), True

    arr = ml_array(idx)
    if arr.dtype == np.bool_:
        mask = arr.ravel(order="F")
        positions = np.flatnonzero(mask).astype(np.intp)
        if positions.size > 0 and positions.max() >= dim_size:
            msg = f"Logical index {positions.max() + 1} exceeds dimension size {dim_size}"
            raise IndexError(msg)
        return positions, False

    if arr.size == 1:
        pos = ml_int(arr) - 1
        if pos < 0 or pos >= dim_size:
            msg = f"Index {pos + 1} exceeds array dimension size {dim_size}"
            raise IndexError(msg)
        return np.array([pos], dtype=np.intp), True

    raw = arr.ravel(order="F")
    positions = np.rint(np.real(raw)).astype(np.intp) - 1
    if positions.size > 0 and (positions.min() < 0 or positions.max() >= dim_size):
        msg = f"Indices out of bounds for dimension size {dim_size}"
        raise IndexError(msg)
    return positions, False


def _squeeze_trailing_singletons(arr: NDArray[Any]) -> NDArray[Any]:
    """Strip trailing singleton dimensions beyond 2D (MATLAB array semantics)."""
    shape = list(arr.shape)
    while len(shape) > 2 and shape[-1] == 1:
        shape.pop()
    if len(shape) != arr.ndim:
        return arr.reshape(tuple(shape))
    return arr


def _is_scalar_one(idx: Any) -> bool:
    if isinstance(idx, (int, float, bool, np.number, np.bool_)):
        return ml_int(idx) == 1
    if isinstance(idx, np.ndarray) and idx.size == 1:
        return ml_int(idx) == 1
    return False


def _fast_chebfun_scalar_feval(arr: Any, idx: Any) -> tuple[bool, Any]:
    """Fast Clenshaw evaluation for strictly interior scalar ``f(t)`` on polynomial ``chebfun``."""
    if type(arr).__name__ != "chebfun":
        return False, None
    try:
        if getattr(arr, "isTransposed", False):
            return False, None
        if isinstance(idx, (int, float, np.integer, np.floating)):
            tv = float(idx)
        elif isinstance(idx, np.ndarray) and idx.size == 1 and not np.iscomplexobj(idx):
            tv = float(idx.reshape(-1)[0])
        else:
            return False, None
        if not np.isfinite(tv):
            return False, None
        dom = getattr(arr, "domain", None)
        funs = getattr(arr, "funs", None)
        if dom is None or not isinstance(funs, list) or not funs:
            return False, None
        dom_1d = np.asarray(dom, dtype=np.float64).ravel()
        n_pieces = dom_1d.size - 1
        if n_pieces < 1 or not (dom_1d[0] < tv < dom_1d[-1]):
            return False, None
        k = int(np.searchsorted(dom_1d, tv, side="right")) - 1
        if k < 0 or k >= n_pieces:
            return False, None
        a, b = float(dom_1d[k]), float(dom_1d[k + 1])
        if not (a < tv < b):
            return False, None
        piece = funs[0][k] if isinstance(funs[0], list) else funs[k]
        if type(piece).__name__ != "bndfun":
            return False, None
        onefun = getattr(piece, "onefun", None)
        if type(onefun).__name__ not in ("chebtech2", "chebtech1"):
            return False, None
        coeffs = getattr(onefun, "coeffs", None)
        if not isinstance(coeffs, np.ndarray) or coeffs.ndim != 2 or coeffs.shape[0] == 0:
            return False, None
        x_u = (2.0 * tv - (a + b)) / (b - a)
        two_x = 2.0 * x_u
        n_c = coeffs.shape[0]
        if n_c == 1:
            return True, coeffs[0:1, :].copy()
        if coeffs.shape[1] == 1:
            c1 = coeffs[:, 0]
            bk1 = 0.0 + 0.0j if np.iscomplexobj(c1) else 0.0
            bk2 = bk1
            for j in range(n_c - 1, 0, -1):
                bk = c1[j] + two_x * bk1 - bk2
                bk2 = bk1
                bk1 = bk
            val = c1[0] + x_u * bk1 - bk2
            return True, np.array([[val]], dtype=coeffs.dtype)
        bk1_v = np.zeros(coeffs.shape[1], dtype=coeffs.dtype)
        bk2_v = np.zeros(coeffs.shape[1], dtype=coeffs.dtype)
        for j in range(n_c - 1, 0, -1):
            bk_v = coeffs[j, :] + two_x * bk1_v - bk2_v
            bk2_v = bk1_v
            bk1_v = bk_v
        val_v = coeffs[0, :] + x_u * bk1_v - bk2_v
        return True, val_v.reshape((1, -1))
    except Exception:
        return False, None


def ml_get(arr: Any, *indices: Any) -> Any:
    """1-based MATLAB array indexing ``a(i)`` or ``a(i, j)`` (plus callable/object/cell support)."""
    indices = tuple(_flatten_csl(indices))
    if isinstance(arr, MatlabStruct):
        if len(indices) == 1:
            idx = indices[0]
            if (isinstance(idx, slice) and idx == ML_COLON) or _is_scalar_one(idx):
                return arr
        if len(indices) == 2 and all(
            (isinstance(i, slice) and i == ML_COLON) or _is_scalar_one(i) for i in indices
        ):
            return arr
        return arr
    if isinstance(arr, MatlabObject):
        if _caller_inside_class(arr):
            if len(indices) == 1:
                idx = indices[0]
                if isinstance(idx, slice) and idx == ML_COLON:
                    return arr
                if _is_scalar_one(idx):
                    return arr
            if len(indices) == 2 and all(
                (isinstance(i, slice) and i == ML_COLON) or _is_scalar_one(i) for i in indices
            ):
                return arr
        elif len(indices) == 1:
            fast_ok, fast_val = _fast_chebfun_scalar_feval(arr, indices[0])
            if fast_ok:
                return fast_val
        return ml_subsref(arr, *indices)
    obj_cls = ml_object_class(arr)
    if obj_cls is not None and not _caller_inside_class(arr) and hasattr(obj_cls, "subsref"):
        return ml_subsref(arr, *indices)
    if callable(arr) and not isinstance(arr, np.ndarray):
        from matlab_runtime_numpy.builtins import _call_with_matlab_arity

        return _call_with_matlab_arity(arr, _flatten_csl(indices))
    if isinstance(arr, str):
        if len(indices) == 1:
            idx = indices[0]
            if isinstance(idx, slice) and idx == ML_COLON:
                return arr
            positions, _ = _normalize_1d_index(idx, len(arr))
            return "".join(arr[int(p)] for p in positions)
        if len(indices) == 2:
            positions, _ = _normalize_1d_index(indices[1], len(arr))
            return "".join(arr[int(p)] for p in positions)
    if sp_sparse.issparse(arr):
        if len(indices) == 1:
            idx = indices[0]
            if isinstance(idx, slice) and idx == ML_COLON:
                return arr.toarray().reshape((-1, 1), order="F")
            return ml_get(arr.toarray(), *indices)
        if len(indices) == 2:
            rows, _ = _normalize_1d_index(indices[0], arr.shape[0])
            cols, _ = _normalize_1d_index(indices[1], arr.shape[1])
            return arr.tocsr()[rows, :][:, cols].tocsc()
    if isinstance(arr, list):
        # Cell array parenthesis indexing returns a sub-cell array.
        if not arr:
            return []
        rows_2d = arr if isinstance(arr[0], list) else [arr]
        nrows = len(rows_2d)
        ncols = len(rows_2d[0]) if nrows else 0
        if len(indices) == 1:
            idx = indices[0]
            flat_cells = [rows_2d[r][c] for c in range(ncols) for r in range(nrows)]
            if isinstance(idx, slice) and idx == ML_COLON:
                return [[v] for v in flat_cells]
            positions, _ = _normalize_1d_index(idx, len(flat_cells))
            picked = [flat_cells[int(p)] for p in positions]
            return [picked] if picked else []
        if len(indices) == 2:
            r_pos, _ = _normalize_1d_index(indices[0], nrows)
            c_pos, _ = _normalize_1d_index(indices[1], ncols)
            if r_pos.size == 0 or c_pos.size == 0:
                return []
            return [[rows_2d[int(r)][int(c)] for c in c_pos] for r in r_pos]

    a = ml_array(arr)
    if len(indices) == 1:
        idx = indices[0]
        if isinstance(idx, slice) and idx == ML_COLON:
            return a.reshape((-1, 1), order="F")

        # Fast O(1) path for 1D scalar indexing on 2D numeric/bool arrays
        if a.ndim == 2 and a.dtype.kind in ("b", "i", "u", "f", "c"):
            pos_fast = _try_scalar_pos(idx)
            if pos_fast is not None:
                if pos_fast < 0 or pos_fast >= a.size:
                    msg = f"Linear index {pos_fast + 1} exceeds array size {a.size}"
                    raise IndexError(msg)
                nr, nc = a.shape
                if nr == 1:
                    val_item = a[0, pos_fast]
                elif nc == 1:
                    val_item = a[pos_fast, 0]
                else:
                    val_item = a[pos_fast % nr, pos_fast // nr]
                return np.array([[val_item]], dtype=a.dtype)

        flat = a.ravel(order="F")
        if isinstance(idx, np.ndarray) and idx.dtype == np.bool_:
            mask = idx.ravel(order="F")
            selected = flat[np.flatnonzero(mask)]
            if a.ndim == 2 and a.shape[0] == 1 and a.shape[1] > 1:
                return selected.reshape((1, selected.size))
            return selected.reshape((selected.size, 1))

        if isinstance(idx, (int, float, np.number)) or (
            isinstance(idx, np.ndarray) and idx.size == 1 and idx.dtype != np.bool_
        ):
            pos = ml_int(idx) - 1
            if pos < 0 or pos >= flat.size:
                msg = f"Linear index {pos + 1} exceeds array size {flat.size}"
                raise IndexError(msg)
            item = flat[pos]
            if isinstance(item, (MatlabObject, MatlabStruct)):
                return item
            return ml_array(item)

        idx_arr = ml_array(idx)
        positions = np.rint(np.real(idx_arr.ravel(order="F"))).astype(np.intp) - 1
        selected = flat[positions]
        # MATLAB vector-of-vector rule: indexing a column vector with a vector yields a column.
        if a.ndim == 2 and a.shape[1] == 1 and idx_arr.shape[0] == 1:
            return selected.reshape((selected.size, 1))
        if a.ndim == 2 and a.shape[0] == 1 and idx_arr.shape[1] == 1:
            return selected.reshape((1, selected.size))
        return selected.reshape(idx_arr.shape, order="F")

    if len(indices) == 2:
        if a.ndim == 2 and a.dtype.kind in ("b", "i", "u", "f", "c"):
            r_fast = _try_scalar_pos(indices[0])
            c_fast = _try_scalar_pos(indices[1])
            if r_fast is not None and c_fast is not None:
                if r_fast < 0 or r_fast >= a.shape[0] or c_fast < 0 or c_fast >= a.shape[1]:
                    msg = (
                        f"Index ({r_fast + 1}, {c_fast + 1}) exceeds array dimensions "
                        f"{a.shape}"
                    )
                    raise IndexError(msg)
                return np.array([[a[r_fast, c_fast]]], dtype=a.dtype)
        if a.ndim > 2:
            a = a.reshape((a.shape[0], -1), order="F")
        rows, _ = _normalize_1d_index(indices[0], a.shape[0])
        cols, _ = _normalize_1d_index(indices[1], a.shape[1])
        sub = a[np.ix_(rows, cols)]
        if sub.dtype.kind in ("U", "S") and sub.size == 1:
            return str(sub.flat[0])
        if (
            sub.dtype == object
            and sub.size == 1
            and isinstance(sub.flat[0], (MatlabObject, MatlabStruct))
        ):
            return sub.flat[0]
        return sub

    # General N-D indexing (MATLAB allows trailing singleton dimensions and collapses extra dims)
    nd = len(indices)
    if nd == 3 and a.ndim == 3 and a.dtype.kind in ("b", "i", "u", "f", "c"):
        p0 = _try_scalar_pos(indices[0])
        p1 = _try_scalar_pos(indices[1])
        p2 = _try_scalar_pos(indices[2])
        if p0 is not None and p1 is not None and p2 is not None:
            if (
                p0 < 0
                or p0 >= a.shape[0]
                or p1 < 0
                or p1 >= a.shape[1]
                or p2 < 0
                or p2 >= a.shape[2]
            ):
                msg = f"Index ({p0 + 1}, {p1 + 1}, {p2 + 1}) exceeds array dimensions {a.shape}"
                raise IndexError(msg)
            return np.array([[a[p0, p1, p2]]], dtype=a.dtype)
    if a.ndim < nd:
        a = a.reshape(a.shape + (1,) * (nd - a.ndim))
    elif a.ndim > nd:
        a = a.reshape(a.shape[: nd - 1] + (-1,), order="F")
    norm = [
        _normalize_1d_index(idx, a.shape[d])[0]
        for d, idx in enumerate(indices)
    ]
    sub_nd = _squeeze_trailing_singletons(a[np.ix_(*norm)])
    if (
        sub_nd.dtype == object
        and sub_nd.size == 1
        and isinstance(sub_nd.flat[0], (MatlabObject, MatlabStruct))
    ):
        return sub_nd.flat[0]
    return sub_nd


def _promote_dtype_for_set(arr: NDArray[Any], val: NDArray[Any]) -> NDArray[Any]:
    if arr.size == 0 and arr.shape == (0, 0):
        return np.empty((0, 0), dtype=val.dtype)
    common = np.result_type(arr.dtype, val.dtype)
    if arr.dtype != common:
        return arr.astype(common)
    return arr


def _extract_1d_write_positions(idx: Any, current_dim: int) -> tuple[NDArray[np.intp], int]:
    """Return ``(0-based positions, required_dim_size)`` allowing MATLAB auto-growth."""
    if _is_colon_index(idx):
        return np.arange(current_dim, dtype=np.intp), current_dim

    if isinstance(idx, (bool, np.bool_)):
        return (np.array([0], dtype=np.intp) if bool(idx) else np.empty(0, dtype=np.intp)), max(
            current_dim, 1 if bool(idx) else 0
        )

    if isinstance(idx, (int, float, np.number)):
        pos = ml_int(idx) - 1
        if pos < 0:
            msg = f"MATLAB index must be positive, got {pos + 1}"
            raise IndexError(msg)
        return np.array([pos], dtype=np.intp), max(current_dim, pos + 1)

    arr = ml_array(idx)
    if arr.dtype == np.bool_:
        positions = np.flatnonzero(arr.ravel(order="F")).astype(np.intp)
        req = max(current_dim, int(positions.max()) + 1) if positions.size > 0 else current_dim
        return positions, req

    positions = np.rint(np.real(arr.ravel(order="F"))).astype(np.intp) - 1
    if positions.size == 0:
        return positions, current_dim
    if positions.min() < 0:
        msg = "MATLAB indices must be positive integers"
        raise IndexError(msg)
    return positions, max(current_dim, int(positions.max()) + 1)


def _grow_2d(arr: NDArray[Any], new_rows: int, new_cols: int) -> NDArray[Any]:
    r, c = arr.shape
    if new_rows <= r and new_cols <= c:
        return arr
    grown = np.zeros((max(r, new_rows), max(c, new_cols)), dtype=arr.dtype)
    if r > 0 and c > 0:
        grown[:r, :c] = arr
    return grown


def _try_scalar_pos(idx: Any) -> int | None:
    """Return 0-based int index if *idx* is a non-boolean numeric scalar, else None."""
    if isinstance(idx, (bool, np.bool_, slice)):
        return None
    if isinstance(idx, (int, np.integer)):
        return int(idx) - 1
    if isinstance(idx, (float, np.floating)):
        return int(round(float(idx))) - 1
    if isinstance(idx, np.ndarray):
        if idx.size == 1 and idx.dtype.kind in ("i", "u", "f", "c"):
            v = idx.item()
            if isinstance(v, complex):
                v = v.real
            return int(round(float(v))) - 1
    return None


def _try_scalar_val(value: Any, target_dtype: np.dtype[Any]) -> tuple[bool, Any]:
    """Return ``(True, scalar)`` if *value* fits *target_dtype* without upcasting."""
    if isinstance(value, (bool, np.bool_)):
        if np.result_type(target_dtype, np.bool_) == target_dtype:
            return True, value
        return False, None
    if isinstance(value, (int, np.integer)):
        if (
            target_dtype.kind in ("f", "c")
            or np.result_type(target_dtype, np.int64) == target_dtype
        ):
            return True, value
        return False, None
    if isinstance(value, (float, np.floating)):
        if (
            target_dtype.kind in ("f", "c")
            and np.result_type(target_dtype, np.float64) == target_dtype
        ):
            return True, value
        return False, None
    if isinstance(value, (complex, np.complexfloating)):
        if (
            target_dtype.kind == "c"
            and np.result_type(target_dtype, np.complex128) == target_dtype
        ):
            return True, value
        return False, None
    if isinstance(value, np.ndarray):
        if (
            value.size == 1
            and value.dtype.kind in ("b", "i", "u", "f", "c")
            and np.result_type(target_dtype, value.dtype) == target_dtype
        ):
            return True, value.item()
    return False, None


def ml_set_cow(arr: Any, value: Any, *indices: Any) -> Any:
    """Copy-on-write ``ml_set`` for compiler-emitted ``x = ml_set_cow(x, ...)`` writes.

    Mutates *arr* in place in O(1) when *arr* is an unaliased, writeable, owned numeric
    ``ndarray`` (``sys.getrefcount(arr) <= 3`` and ``arr.base is None``); otherwise falls
    back to copy-preserving semantics identical to :func:`ml_set`.
    """
    can_mutate = (
        isinstance(arr, np.ndarray)
        and arr.base is None
        and arr.flags.writeable
        and arr.dtype.kind in ("b", "i", "u", "f", "c")
        and hasattr(sys, "getrefcount")
        and sys.getrefcount(arr) <= 3
    )
    if can_mutate and arr.ndim == 2:
        n_idx = len(indices)
        if n_idx == 1:
            pos = _try_scalar_pos(indices[0])
            if pos is not None and 0 <= pos < arr.size:
                ok, sval = _try_scalar_val(value, arr.dtype)
                if ok:
                    nr, nc = arr.shape
                    if nr == 1:
                        arr[0, pos] = sval
                    elif nc == 1:
                        arr[pos, 0] = sval
                    else:
                        arr[pos % nr, pos // nr] = sval
                    return arr
        elif n_idx == 2:
            r_pos = _try_scalar_pos(indices[0])
            c_pos = _try_scalar_pos(indices[1])
            if (
                r_pos is not None
                and c_pos is not None
                and 0 <= r_pos < arr.shape[0]
                and 0 <= c_pos < arr.shape[1]
            ):
                ok, sval = _try_scalar_val(value, arr.dtype)
                if ok:
                    arr[r_pos, c_pos] = sval
                    return arr
    elif can_mutate and arr.ndim == 3 and len(indices) == 3:
        p0 = _try_scalar_pos(indices[0])
        p1 = _try_scalar_pos(indices[1])
        p2 = _try_scalar_pos(indices[2])
        if (
            p0 is not None
            and p1 is not None
            and p2 is not None
            and 0 <= p0 < arr.shape[0]
            and 0 <= p1 < arr.shape[1]
            and 0 <= p2 < arr.shape[2]
        ):
            ok, sval = _try_scalar_val(value, arr.dtype)
            if ok:
                arr[p0, p1, p2] = sval
                return arr
    return _ml_set_impl(arr, value, indices, can_mutate=can_mutate)


def ml_set(arr: Any, value: Any, *indices: Any) -> Any:
    """1-based MATLAB indexed assignment ``a(i) = v`` or ``a(i, j) = v`` with auto-growth/delete."""
    return _ml_set_impl(arr, value, indices, can_mutate=False)


def _ml_set_impl(
    arr: Any, value: Any, indices: tuple[Any, ...], *, can_mutate: bool
) -> Any:
    indices = tuple(_flatten_csl(indices))
    if isinstance(arr, MatlabObject):
        if _caller_inside_class(arr, depth=3):
            if len(indices) == 1 and (
                (isinstance(indices[0], slice) and indices[0] == ML_COLON)
                or _is_scalar_one(indices[0])
            ):
                return value
        else:
            return ml_subsasgn(arr, value, *indices)
    obj_cls = ml_object_class(arr)
    if (
        obj_cls is not None
        and not _caller_inside_class(arr, depth=3)
        and hasattr(obj_cls, "subsasgn")
    ):
        return ml_subsasgn(arr, value, *indices)
    if isinstance(arr, str):
        val_empty = (isinstance(value, np.ndarray) and value.size == 0) or (
            isinstance(value, str) and len(value) == 0
        ) or (isinstance(value, list) and len(value) == 0)
        if len(indices) == 1:
            idx = indices[0]
            if val_empty:
                if isinstance(idx, slice) and idx == ML_COLON:
                    return ""
                positions, _ = _normalize_1d_index(idx, len(arr))
                drop = set(int(p) for p in positions)
                return "".join(ch for i, ch in enumerate(arr) if i not in drop)
            positions, req = _extract_1d_write_positions(idx, len(arr))
            chars = list(arr)
            while len(chars) < req:
                chars.append(" ")
            rep = str(value)
            for k_i, pos in enumerate(positions):
                chars[int(pos)] = rep[k_i] if k_i < len(rep) else (rep[0] if rep else " ")
            return "".join(chars)
    if sp_sparse.issparse(arr):
        val_arr = ml_array(value)
        if len(indices) == 2 and val_arr.size == 0:
            r_idx, c_idx = indices
            if isinstance(c_idx, slice) and c_idx == ML_COLON:
                rows, _ = _normalize_1d_index(r_idx, arr.shape[0])
                keep = np.ones(arr.shape[0], dtype=bool)
                keep[rows] = False
                return arr.tocsr()[keep, :].tocsc()
            if isinstance(r_idx, slice) and r_idx == ML_COLON:
                cols, _ = _normalize_1d_index(c_idx, arr.shape[1])
                keep = np.ones(arr.shape[1], dtype=bool)
                keep[cols] = False
                return arr.tocsc()[:, keep]
        lil = arr.tolil()
        if len(indices) == 1:
            pos = ml_int(indices[0]) - 1
            r = pos % arr.shape[0]
            c = pos // arr.shape[0]
            lil[r, c] = val_arr.reshape(-1)[0]
            return lil.tocsc()
        if len(indices) == 2:
            rows, _ = _normalize_1d_index(indices[0], arr.shape[0])
            cols, _ = _normalize_1d_index(indices[1], arr.shape[1])
            if val_arr.size == 1:
                lil[np.ix_(rows, cols)] = val_arr.reshape(-1)[0]
            else:
                lil[np.ix_(rows, cols)] = val_arr.reshape((rows.size, cols.size), order="F")
            return lil.tocsc()
    if isinstance(arr, list):
        val_empty = (isinstance(value, np.ndarray) and value.size == 0) or (
            isinstance(value, list) and len(value) == 0
        )
        rows_2d: list[list[Any]] = (
            [list(r) for r in arr]
            if (arr and isinstance(arr[0], list))
            else ([list(arr)] if arr else [])
        )
        nrows = len(rows_2d)
        ncols = len(rows_2d[0]) if nrows else 0
        if val_empty and len(indices) == 1 and arr:
            flat_cells = [rows_2d[r][c] for c in range(ncols) for r in range(nrows)]
            positions, _ = _normalize_1d_index(indices[0], len(flat_cells))
            drop = set(int(p) for p in positions)
            kept_cells = [v for i, v in enumerate(flat_cells) if i not in drop]
            return [kept_cells] if kept_cells else []
        if val_empty and len(indices) == 2 and arr:
            r_idx, c_idx = indices
            if isinstance(c_idx, slice) and c_idx == ML_COLON:
                r_pos, _ = _normalize_1d_index(r_idx, nrows)
                drop_r = set(int(p) for p in r_pos)
                return [row for i, row in enumerate(rows_2d) if i not in drop_r]
            if isinstance(r_idx, slice) and r_idx == ML_COLON:
                c_pos, _ = _normalize_1d_index(c_idx, ncols)
                drop_c = set(int(p) for p in c_pos)
                return [[v for j, v in enumerate(row) if j not in drop_c] for row in rows_2d]
        val_cells: list[list[Any]] = (
            [list(r) for r in value]
            if (isinstance(value, list) and value and isinstance(value[0], list))
            else ([list(value)] if isinstance(value, list) else [[value]])
        )
        if len(indices) == 1:
            idx = indices[0]
            flat_cells = [rows_2d[r][c] for c in range(ncols) for r in range(nrows)]
            positions, req = _extract_1d_write_positions(idx, len(flat_cells))
            while len(flat_cells) < req:
                flat_cells.append(ml_empty())
            val_flat = [
                val_cells[r][c]
                for c in range(len(val_cells[0]) if val_cells else 0)
                for r in range(len(val_cells))
            ]
            for k_i, pos in enumerate(positions):
                flat_cells[int(pos)] = val_flat[k_i] if k_i < len(val_flat) else val_flat[0]
            if nrows <= 1:
                return [flat_cells]
            if ncols <= 1:
                return [[v] for v in flat_cells]
            out_r = nrows
            out_c = (len(flat_cells) + out_r - 1) // out_r
            return [[flat_cells[c * out_r + r] for c in range(out_c)] for r in range(out_r)]
        if len(indices) == 2:
            r_idx, c_idx = indices
            cur_r = nrows if nrows > 0 else len(val_cells)
            cur_c = ncols if ncols > 0 else (len(val_cells[0]) if val_cells else 0)
            r_pos, req_r = _extract_1d_write_positions(r_idx, cur_r)
            c_pos, req_c = _extract_1d_write_positions(c_idx, cur_c)
            new_r = max(nrows, req_r)
            new_c = max(ncols, req_c)
            while len(rows_2d) < new_r:
                rows_2d.append([ml_empty() for _ in range(new_c)])
            for row in rows_2d:
                while len(row) < new_c:
                    row.append(ml_empty())
            val_flat = [
                val_cells[r][c]
                for c in range(len(val_cells[0]) if val_cells else 0)
                for r in range(len(val_cells))
            ]
            k_i = 0
            for ci in c_pos:
                for ri in r_pos:
                    rows_2d[int(ri)][int(ci)] = (
                        val_flat[k_i] if k_i < len(val_flat) else val_flat[0]
                    )
                    k_i += 1
            return rows_2d
    val = ml_array(value)
    a = ml_array(arr)
    is_deletion = val.size == 0 and val.shape == (0, 0)
    if is_deletion:
        if len(indices) == 1:
            idx = indices[0]
            if isinstance(idx, slice) and idx == ML_COLON:
                return np.empty((0, 0), dtype=a.dtype)
            positions, _ = _normalize_1d_index(idx, a.size)
            keep_mask = np.ones(a.size, dtype=bool)
            keep_mask[positions] = False
            kept = a.ravel(order="F")[keep_mask]
            if a.shape[1] == 1 and a.shape[0] != 1:
                return kept.reshape((kept.size, 1))
            return kept.reshape((1, kept.size))
        if len(indices) == 2:
            row_idx, col_idx = indices
            a2 = a.reshape((a.shape[0], -1), order="F") if a.ndim > 2 else a
            if isinstance(col_idx, slice) and col_idx == ML_COLON:
                rows, _ = _normalize_1d_index(row_idx, a2.shape[0])
                keep_r = np.ones(a2.shape[0], dtype=bool)
                keep_r[rows] = False
                return a2[keep_r, :].copy()
            if isinstance(row_idx, slice) and row_idx == ML_COLON:
                cols, _ = _normalize_1d_index(col_idx, a2.shape[1])
                keep_c = np.ones(a2.shape[1], dtype=bool)
                keep_c[cols] = False
                return a2[:, keep_c].copy()
        if len(indices) >= 3:
            nd = len(indices)
            if a.ndim < nd:
                a = a.reshape(a.shape + (1,) * (nd - a.ndim))
            non_colon = [
                d for d, idx_d in enumerate(indices)
                if not (isinstance(idx_d, slice) and idx_d == ML_COLON)
            ]
            if len(non_colon) == 1:
                d = non_colon[0]
                del_pos, _ = _normalize_1d_index(indices[d], a.shape[d])
                keep_d = np.ones(a.shape[d], dtype=bool)
                keep_d[del_pos] = False
                sl: list[Any] = [slice(None)] * a.ndim
                sl[d] = keep_d
                return _squeeze_trailing_singletons(a[tuple(sl)].copy())
            if len(non_colon) == 0:
                return np.empty((0, 0), dtype=a.dtype)

    a_promoted = _promote_dtype_for_set(a, val)
    if a_promoted is not a:
        can_mutate = True
    a = a_promoted

    if len(indices) == 1:
        idx = indices[0]
        if isinstance(idx, slice) and idx == ML_COLON:
            if val.size == 1:
                if not can_mutate:
                    a = a.copy()
                a[...] = val.reshape(-1)[0]
                return a
            return val.reshape(a.shape, order="F")

        # Auto-grow empty or 1D vector on linear assignment (e.g. `pass(k) = true`)
        positions, req = _extract_1d_write_positions(idx, a.size)
        if a.size == 0 and a.shape == (0, 0):
            if (
                req == 1
                and positions.size == 1
                and int(positions[0]) == 0
                and _is_matlab_obj(value)
            ):
                return value
            a = np.zeros((1, req), dtype=a.dtype)
            can_mutate = True
        elif req > a.size:
            if a.ndim > 2:
                grown_1d = np.zeros((1, req), dtype=a.dtype)
                grown_1d[0, : a.size] = a.ravel(order="F")
                a = grown_1d
            elif a.shape[0] <= 1:
                a = _grow_2d(a, 1, req)
            elif a.shape[1] <= 1:
                a = _grow_2d(a, req, 1)
            else:
                a = _grow_2d(a, 1, req)
            can_mutate = True
        elif not can_mutate:
            a = a.copy()

        if positions.size == 0:
            return a

        if a.ndim == 2 and (a.shape[0] == 1 or a.shape[1] == 1):
            flat_view = a.reshape(-1)
            if val.size == 1:
                flat_view[positions] = val.reshape(-1)[0]
            else:
                flat_view[positions] = val.ravel(order="F")
            return a

        flat = a.ravel(order="F")
        if val.size == 1:
            flat[positions] = val.reshape(-1)[0]
        else:
            flat[positions] = val.ravel(order="F")
        return flat.reshape(a.shape, order="F")

    if len(indices) == 2:
        row_idx, col_idx = indices
        orig_nd_shape = a.shape if a.ndim > 2 else None
        if orig_nd_shape is not None:
            a = a.reshape((a.shape[0], -1), order="F")
        cur_r, cur_c = a.shape
        # Handle `a(:, j) = v` when `a` is empty
        if cur_r == 0 and isinstance(row_idx, slice) and row_idx == ML_COLON:
            cur_r = val.shape[0]
        if cur_c == 0 and isinstance(col_idx, slice) and col_idx == ML_COLON:
            cur_c = val.shape[1]

        rows, req_r = _extract_1d_write_positions(row_idx, cur_r)
        cols, req_c = _extract_1d_write_positions(col_idx, cur_c)
        grown = _grow_2d(a, req_r, req_c)
        did_grow = grown is not a
        if did_grow:
            a = grown
        elif not can_mutate:
            a = a.copy()

        if rows.size == 0 or cols.size == 0:
            if orig_nd_shape is not None and not did_grow:
                return a.reshape(orig_nd_shape, order="F")
            return a

        if val.size == 1:
            a[np.ix_(rows, cols)] = val.reshape(-1)[0]
        else:
            a[np.ix_(rows, cols)] = val.reshape((rows.size, cols.size), order="F")
        if orig_nd_shape is not None and not did_grow:
            return a.reshape(orig_nd_shape, order="F")
        return a

    # General N-D indexed assignment (3D+ with MATLAB auto-growth / deletion)
    if val.size == 0:
        non_colon_axes = [
            d for d, idx_d in enumerate(indices) if not _is_colon_index(idx_d)
        ]
        if len(non_colon_axes) == 1:
            ax = non_colon_axes[0]
            if ax < a.ndim:
                pos_del, _ = _extract_1d_write_positions(indices[ax], a.shape[ax])
                valid = pos_del[(pos_del >= 0) & (pos_del < a.shape[ax])]
                if valid.size > 0:
                    return _squeeze_trailing_singletons(
                        np.delete(a, valid.astype(np.int32), axis=ax)
                    )
            return a.copy()
        return a.copy()
    nd = len(indices)
    orig_higher_shape: tuple[int, ...] | None = None
    if a.ndim < nd:
        a = a.reshape(a.shape + (1,) * (nd - a.ndim))
    elif a.ndim > nd:
        orig_higher_shape = a.shape
        a = a.reshape(a.shape[: nd - 1] + (-1,), order="F")
    cur_shape = list(a.shape)
    val_padded = val.shape + (1,) * max(0, nd - val.ndim)
    pos_list: list[NDArray[np.intp]] = []
    req_shape: list[int] = []
    for d, idx_d in enumerate(indices):
        dim_cur = cur_shape[d]
        if dim_cur == 0 and isinstance(idx_d, slice) and idx_d == ML_COLON:
            dim_cur = val_padded[d]
        pos_d, req_d = _extract_1d_write_positions(idx_d, dim_cur)
        pos_list.append(pos_d)
        req_shape.append(max(cur_shape[d], req_d))
    new_shape = tuple(req_shape) + a.shape[nd:]
    did_grow_nd = new_shape != a.shape
    if did_grow_nd:
        grown = np.zeros(new_shape, dtype=a.dtype)
        if a.size > 0:
            slices = tuple(slice(0, s) for s in a.shape)
            grown[slices] = a
        a = grown
    elif not can_mutate:
        a = a.copy()
    if any(p.size == 0 for p in pos_list):
        if orig_higher_shape is not None and not did_grow_nd:
            return _squeeze_trailing_singletons(a.reshape(orig_higher_shape, order="F"))
        return _squeeze_trailing_singletons(a)
    if val.size == 1:
        a[np.ix_(*pos_list)] = val.reshape(-1)[0]
    else:
        target_shape = tuple(p.size for p in pos_list)
        a[np.ix_(*pos_list)] = val.reshape(target_shape, order="F")
    if orig_higher_shape is not None and not did_grow_nd:
        return _squeeze_trailing_singletons(a.reshape(orig_higher_shape, order="F"))
    return _squeeze_trailing_singletons(a)


def ml_cell(*rows: tuple[Any, ...]) -> list[list[Any]]:
    """Construct a 2D MATLAB cell array."""
    return [_flatten_csl(row) for row in rows]


def ml_cell_expand(cell: Any) -> tuple[Any, ...]:
    """Expand a MATLAB cell array ``c{:}`` into a tuple of positional call arguments."""
    if not isinstance(cell, list) or not cell:
        return ()
    rows_2d = cell if isinstance(cell[0], list) else [cell]
    nrows = len(rows_2d)
    ncols = len(rows_2d[0]) if nrows else 0
    return tuple(rows_2d[r][c] for c in range(ncols) for r in range(nrows))


def ml_as_csl(val: Any) -> tuple[Any, ...]:
    """Expand a ``_CellList`` (from ``c{k, :}``) into positional call arguments."""
    if isinstance(val, _CellList):
        return tuple(val)
    return (val,)


def ml_cell_get(cell: Any, *indices: Any) -> Any:
    """1-based MATLAB cell indexing ``c{i}``, ``c{i, j}``, ``c{:}``, or object ``subsref``."""
    indices = tuple(_flatten_csl(indices))
    obj_cls = ml_object_class(cell)
    if obj_cls is not None and hasattr(obj_cls, "subsref"):
        return ml_subsref_cell(cell, *indices)
    if isinstance(cell, np.ndarray):
        if cell.size == 0:
            return _CellList()
        cell = cell.tolist()
    if not cell:
        return _CellList()
    rows_2d = cell if isinstance(cell[0], list) else [cell]
    nrows = len(rows_2d)
    ncols = len(rows_2d[0]) if nrows else 0
    if len(indices) == 1:
        idx = indices[0]
        flat = [rows_2d[r][c] for c in range(ncols) for r in range(nrows)]
        if isinstance(idx, slice) and idx == ML_COLON:
            return flat[0] if len(flat) == 1 else _CellList(flat)
        positions, was_scalar = _normalize_1d_index(idx, len(flat))
        if was_scalar:
            return flat[int(positions[0])]
        selected = [flat[int(p)] for p in positions]
        return selected[0] if len(selected) == 1 else _CellList(selected)
    r_pos, r_scalar = _normalize_1d_index(indices[0], nrows)
    c_pos, c_scalar = _normalize_1d_index(indices[1], ncols)
    if r_scalar and c_scalar:
        return rows_2d[int(r_pos[0])][int(c_pos[0])]
    selected = [rows_2d[int(r)][int(c)] for c in c_pos for r in r_pos]
    return selected[0] if len(selected) == 1 else _CellList(selected)


def ml_cell_set(cell: Any, value: Any, *indices: Any) -> Any:
    """1-based MATLAB cell assignment ``c{i} = v``, ``c{i, j} = v``, or object ``subsasgn``."""
    indices = tuple(_flatten_csl(indices))
    obj_cls = ml_object_class(cell)
    if obj_cls is not None and hasattr(obj_cls, "subsasgn"):
        return ml_subsasgn_cell(cell, value, *indices)
    if isinstance(cell, np.ndarray) and cell.size == 0:
        out: list[list[Any]] = []
    else:
        out = [list(r) if isinstance(r, list) else [r] for r in cell]
    if len(indices) == 1:
        if not out:
            out = [[]]
        nrows = len(out)
        ncols = len(out[0]) if nrows else 0
        positions, req = _extract_1d_write_positions(indices[0], nrows * ncols)
        vals_seq = (
            list(value)
            if (isinstance(value, _CellList) or (isinstance(value, tuple) and len(positions) > 1))
            else None
        )
        if nrows == 1:
            while len(out[0]) < req:
                out[0].append(ml_empty())
            for i_pos, pos in enumerate(positions):
                out[0][int(pos)] = vals_seq[i_pos] if vals_seq is not None else value
            return out
        req_cols = (req + nrows - 1) // nrows
        for r_list in out:
            while len(r_list) < req_cols:
                r_list.append(ml_empty())
        for i_pos, pos in enumerate(positions):
            col = int(pos) // nrows
            row = int(pos) % nrows
            out[row][col] = vals_seq[i_pos] if vals_seq is not None else value
        return out
    cur_r = len(out)
    cur_c = len(out[0]) if cur_r else 0
    r_pos, req_r = _extract_1d_write_positions(indices[0], cur_r)
    c_pos, req_c = _extract_1d_write_positions(indices[1], cur_c)
    while len(out) < req_r:
        out.append([])
    for r_list in out:
        while len(r_list) < req_c:
            r_list.append(ml_empty())
    vals_seq = (
        list(value)
        if (
            isinstance(value, _CellList)
            or (isinstance(value, tuple) and len(r_pos) * len(c_pos) > 1)
        )
        else None
    )
    i_pos = 0
    for c in c_pos:
        for r in r_pos:
            out[int(r)][int(c)] = vals_seq[i_pos] if vals_seq is not None else value
            i_pos += 1
    return out


def ml_iter(iterable: Any) -> Iterator[Any]:
    """Iterate column-by-column over a MATLAB expression (``for k = expr``)."""
    if isinstance(iterable, list):
        if not iterable:
            return
        if isinstance(iterable[0], list):
            ncols = len(iterable[0])
            for c in range(ncols):
                if len(iterable) == 1:
                    yield [[iterable[0][c]]]
                else:
                    yield [[row[c]] for row in iterable]
        else:
            yield from iterable
        return
    a = ml_array(iterable)
    if a.size == 0:
        return
    if a.shape[0] == 1:
        for j in range(a.shape[1]):
            val = a[0, j]
            yield val.item() if isinstance(val, np.generic) else val
    else:
        for j in range(a.shape[1]):
            yield a[:, j : j + 1].copy()


# =========================================================================
# Operators
# =========================================================================


def _is_scalar_array(a: NDArray[Any]) -> bool:
    return a.size == 1


def _dispatch_binop(method_name: str, a: Any, b: Any, *extra: Any) -> tuple[bool, Any]:
    owner = ml_find_method_owner(method_name, (a, b))
    if owner is not None:
        cls, attr_name = owner
        return True, getattr(cls, attr_name)(a, b, *extra)
    return False, None


def _dispatch_unop(method_name: str, a: Any) -> tuple[bool, Any]:
    owner = ml_find_method_owner(method_name, (a,))
    if owner is not None:
        cls, attr_name = owner
        return True, getattr(cls, attr_name)(a)
    return False, None


def _complex_div_fixup(
    aa: NDArray[Any], bb: NDArray[Any], res: NDArray[Any]
) -> NDArray[Any]:
    """Apply C99 Annex G / MATLAB complex infinity division rules where NumPy produces NaN."""
    a_bc, b_bc = np.broadcast_arrays(aa, bb)
    out = np.asarray(res, dtype=np.complex128).copy()
    nan_mask = np.isnan(out)
    finite_over_inf = nan_mask & np.isfinite(a_bc) & np.isinf(b_bc)
    if np.any(finite_over_inf):
        out[finite_over_inf] = 0.0 + 0.0j
    inf_over_finite = nan_mask & np.isinf(a_bc) & np.isfinite(b_bc) & (b_bc != 0)
    if np.any(inf_over_finite):
        ar = np.real(a_bc[inf_over_finite])
        ai = np.imag(a_bc[inf_over_finite])
        br = np.real(b_bc[inf_over_finite])
        bi = np.imag(b_bc[inf_over_finite])
        denom = br * br + bi * bi
        with np.errstate(invalid="ignore"):
            p1 = np.where((ar == 0) | (br == 0), 0.0, ar * br)
            p2 = np.where((ai == 0) | (bi == 0), 0.0, ai * bi)
            p3 = np.where((ai == 0) | (br == 0), 0.0, ai * br)
            p4 = np.where((ar == 0) | (bi == 0), 0.0, ar * bi)
        c_out = np.empty(denom.shape, dtype=np.complex128)
        c_out.real = (p1 + p2) / denom
        c_out.imag = (p3 - p4) / denom
        out[inf_over_finite] = c_out
    return out


def _align_nd(a: NDArray[Any], b: NDArray[Any]) -> tuple[NDArray[Any], NDArray[Any]]:
    """Align two arrays for MATLAB left-aligned implicit expansion (trailing singletons)."""
    if a.ndim == b.ndim:
        return a, b
    if a.ndim < b.ndim:
        return a.reshape(a.shape + (1,) * (b.ndim - a.ndim)), b
    return a, b.reshape(b.shape + (1,) * (a.ndim - b.ndim))


def ml_add(a: Any, b: Any) -> Any:
    ta, tb = type(a), type(b)
    if ta is np.ndarray and a.ndim == 2 and a.dtype.kind in ("f", "c"):
        if tb is np.ndarray and b.ndim == 2 and b.dtype.kind in ("f", "c"):
            return a + b
        if tb is int or tb is float:
            return a + b
    elif (
        (ta is int or ta is float)
        and tb is np.ndarray
        and b.ndim == 2
        and b.dtype.kind in ("f", "c")
    ):
        return a + b
    elif (ta is int or ta is float) and (tb is int or tb is float):
        return np.array([[float(a + b)]], dtype=np.float64)
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("plus", a, b)
        if ok:
            return res
        return a + b
    if sp_sparse.issparse(a) or sp_sparse.issparse(b):
        if sp_sparse.issparse(a) and sp_sparse.issparse(b):
            return (a + b).tocsc()
        da = a.toarray() if sp_sparse.issparse(a) else ml_array(a)
        db = b.toarray() if sp_sparse.issparse(b) else ml_array(b)
        da, db = _align_nd(da, db)
        return np.asarray(da + db)
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return aa + bb


def ml_sub(a: Any, b: Any) -> Any:
    ta, tb = type(a), type(b)
    if ta is np.ndarray and a.ndim == 2 and a.dtype.kind in ("f", "c"):
        if tb is np.ndarray and b.ndim == 2 and b.dtype.kind in ("f", "c"):
            return a - b
        if tb is int or tb is float:
            return a - b
    elif (
        (ta is int or ta is float)
        and tb is np.ndarray
        and b.ndim == 2
        and b.dtype.kind in ("f", "c")
    ):
        return a - b
    elif (ta is int or ta is float) and (tb is int or tb is float):
        return np.array([[float(a - b)]], dtype=np.float64)
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("minus", a, b)
        if ok:
            return res
        return a - b
    if sp_sparse.issparse(a) or sp_sparse.issparse(b):
        if sp_sparse.issparse(a) and sp_sparse.issparse(b):
            return (a - b).tocsc()
        da = a.toarray() if sp_sparse.issparse(a) else ml_array(a)
        db = b.toarray() if sp_sparse.issparse(b) else ml_array(b)
        da, db = _align_nd(da, db)
        return np.asarray(da - db)
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return aa - bb


def ml_neg(a: Any) -> Any:
    ta = type(a)
    if ta is np.ndarray and a.ndim == 2 and a.dtype.kind in ("f", "c"):
        return -a
    if ta is int or ta is float:
        return np.array([[float(-a)]], dtype=np.float64)
    if _is_matlab_obj(a):
        ok, res = _dispatch_unop("uminus", a)
        if ok:
            return res
        return -a
    if sp_sparse.issparse(a):
        return (-a).tocsc()
    arr = ml_array(a)
    if arr.dtype == np.bool_:
        return -arr.astype(np.float64)
    return -arr


def ml_pos(a: Any) -> Any:
    if _is_matlab_obj(a):
        ok, res = _dispatch_unop("uplus", a)
        if ok:
            return res
        return +a
    if sp_sparse.issparse(a):
        return a.tocsc()
    arr = ml_array(a)
    if arr.dtype == np.bool_:
        return arr.astype(np.float64)
    return +arr


def ml_times(a: Any, b: Any) -> Any:
    ta, tb = type(a), type(b)
    if ta is np.ndarray and a.ndim == 2 and a.dtype.kind in ("f", "c"):
        if tb is np.ndarray and b.ndim == 2 and b.dtype.kind in ("f", "c"):
            return a * b
        if tb is int or tb is float:
            return a * b
    elif (
        (ta is int or ta is float)
        and tb is np.ndarray
        and b.ndim == 2
        and b.dtype.kind in ("f", "c")
    ):
        return a * b
    elif (ta is int or ta is float) and (tb is int or tb is float):
        return np.array([[float(a * b)]], dtype=np.float64)
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("times", a, b)
        if ok:
            return res
        return a * b
    if sp_sparse.issparse(a) or sp_sparse.issparse(b):
        if sp_sparse.issparse(a) and sp_sparse.issparse(b):
            return a.multiply(b).tocsc()
        if sp_sparse.issparse(a):
            bb = ml_array(b)
            if _is_scalar_array(bb):
                return (a * bb.reshape(-1)[0]).tocsc()
            return np.asarray(a.multiply(bb))
        aa = ml_array(a)
        if _is_scalar_array(aa):
            return (b * aa.reshape(-1)[0]).tocsc()
        return np.asarray(b.multiply(aa))
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return aa * bb


def ml_mtimes(a: Any, b: Any) -> Any:
    ta, tb = type(a), type(b)
    if ta is np.ndarray and a.ndim == 2 and a.dtype.kind in ("f", "c"):
        if tb is np.ndarray and b.ndim == 2 and b.dtype.kind in ("f", "c"):
            if a.size == 1 or b.size == 1:
                return a * b
            return a @ b
        if tb is int or tb is float:
            return a * b
    elif (
        (ta is int or ta is float)
        and tb is np.ndarray
        and b.ndim == 2
        and b.dtype.kind in ("f", "c")
    ):
        return a * b
    elif (ta is int or ta is float) and (tb is int or tb is float):
        return np.array([[float(a * b)]], dtype=np.float64)
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("mtimes", a, b)
        if ok:
            return res
        return a * b
    if sp_sparse.issparse(a) or sp_sparse.issparse(b):
        if sp_sparse.issparse(a) and sp_sparse.issparse(b):
            return (a @ b).tocsc()
        if sp_sparse.issparse(a):
            bb = ml_array(b)
            if _is_scalar_array(bb):
                return (a * bb.reshape(-1)[0]).tocsc()
            return ml_array(a @ bb)
        aa = ml_array(a)
        if _is_scalar_array(aa):
            return (b * aa.reshape(-1)[0]).tocsc()
        return ml_array(aa @ b)
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(aa) or _is_scalar_array(bb):
        return aa * bb
    return aa @ bb


def ml_rdivide(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("rdivide", a, b)
        if ok:
            return res
        return a / b
    if sp_sparse.issparse(a) and not sp_sparse.issparse(b):
        bb_s = ml_array(b)
        if _is_scalar_array(bb_s):
            return (a / bb_s.reshape(-1)[0]).tocsc()
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    with np.errstate(divide="ignore", invalid="ignore"):
        res = aa / bb
    if np.iscomplexobj(res) and np.isnan(res).any():
        res = _complex_div_fixup(aa, bb, res)
    return res


def ml_ldivide(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("ldivide", a, b)
        if ok:
            return res
        return b / a
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    with np.errstate(divide="ignore", invalid="ignore"):
        res = bb / aa
    if np.iscomplexobj(res) and np.isnan(res).any():
        res = _complex_div_fixup(bb, aa, res)
    return res


def ml_mrdivide(a: Any, b: Any, *extra: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("mrdivide", a, b, *extra)
        if ok:
            return res
        return a / b
    if sp_sparse.issparse(a) and not sp_sparse.issparse(b):
        bb_s = ml_array(b)
        if _is_scalar_array(bb_s):
            return (a / bb_s.reshape(-1)[0]).tocsc()
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(bb):
        with np.errstate(divide="ignore", invalid="ignore"):
            res = aa / bb
        if np.iscomplexobj(res) and np.isnan(res).any():
            res = _complex_div_fixup(aa, bb, res)
        return res
    return ml_mldivide(bb.T, aa.T).T


def ml_mldivide(a: Any, b: Any, *extra: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("mldivide", a, b, *extra)
        if ok:
            return res
        if hasattr(a, "__mldivide__"):
            return a.__mldivide__(b)
    if sp_sparse.issparse(a):
        bb = b.toarray() if sp_sparse.issparse(b) else ml_array(b)
        if a.shape[0] == a.shape[1]:
            sol = sp_sparse_linalg.spsolve(a.tocsc(), bb)
            return ml_array(sol).reshape((a.shape[1], bb.shape[1]), order="F")
        aa = a.toarray()
        sol, *_ = np.linalg.lstsq(aa, bb, rcond=None)
        return ml_array(sol)
    aa = ml_array(a)
    bb = b.toarray() if sp_sparse.issparse(b) else ml_array(b)
    if _is_scalar_array(aa):
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.asarray(bb / aa)
    if aa.shape[0] == aa.shape[1]:
        try:
            return np.asarray(sp_linalg.solve(aa, bb))
        except sp_linalg.LinAlgError:
            from matlab_runtime_numpy.builtins import warning

            warning("MATLAB:singularMatrix", "Matrix is singular to working precision.")
            out_dtype = np.result_type(aa.dtype, bb.dtype, np.float64)
            return np.full((aa.shape[1], bb.shape[1]), np.nan, dtype=out_dtype)
    sol, *_ = np.linalg.lstsq(aa, bb, rcond=None)
    return ml_array(sol)


def ml_power(a: Any, b: Any, *extra: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("power", a, b, *extra)
        if ok:
            return res
        return a**b
    if sp_sparse.issparse(a) and not sp_sparse.issparse(b):
        bb_s = ml_array(b)
        if _is_scalar_array(bb_s):
            exp = bb_s.ravel()[0]
            if not np.iscomplexobj(exp) and float(np.real(exp)) > 0:
                exp_f = float(np.real(exp))
                is_neg_frac = (
                    not np.iscomplexobj(a)
                    and exp_f != float(int(exp_f))
                    and bool(np.any(a.data < 0))
                )
                if is_neg_frac:
                    return a.astype(np.complex128).power(exp_f).tocsc()
                return a.power(exp_f).tocsc()
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    if not (np.iscomplexobj(aa) or np.iscomplexobj(bb)):
        with np.errstate(invalid="ignore"):
            neg_base = bool(np.any(aa < 0))
            non_int_exp = bool(np.any(np.isfinite(bb) & (bb != np.floor(bb))))
        if neg_base and non_int_exp:
            aa = aa.astype(np.complex128)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.asarray(np.power(aa, bb))


def ml_mpower(a: Any, b: Any, *extra: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("mpower", a, b, *extra)
        if ok:
            return res
        return a**b
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(aa) and _is_scalar_array(bb):
        if not (np.iscomplexobj(aa) or np.iscomplexobj(bb)):
            with np.errstate(invalid="ignore"):
                if bool(np.any(aa < 0)) and bool(np.any(np.isfinite(bb) & (bb != np.floor(bb)))):
                    aa = aa.astype(np.complex128)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.asarray(np.power(aa, bb))
    return ml_array(np.linalg.matrix_power(aa, ml_int(bb)))


def ml_transpose(a: Any) -> Any:
    if _is_matlab_obj(a):
        ok, res = _dispatch_unop("transpose", a)
        if ok:
            return res
        if isinstance(a, MatlabObject):
            return a
        if isinstance(a, np.ndarray) and a.dtype == object:
            return a.T
    if sp_sparse.issparse(a):
        return a.transpose().tocsc()
    if isinstance(a, list):
        if not a:
            return []
        rows = a if isinstance(a[0], list) else [a]
        nrows, ncols = len(rows), len(rows[0])
        return [[rows[r][c] for r in range(nrows)] for c in range(ncols)]
    return ml_array(a).T


def ml_ctranspose(a: Any) -> Any:
    if _is_matlab_obj(a):
        ok, res = _dispatch_unop("ctranspose", a)
        if ok:
            return res
        if isinstance(a, MatlabObject):
            return a
        if isinstance(a, np.ndarray) and a.dtype == object:
            return a.T
    if sp_sparse.issparse(a):
        return a.conj().transpose().tocsc()
    if isinstance(a, list):
        return ml_transpose(a)
    return np.asarray(np.conj(ml_array(a)).T)


def ml_eq(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("eq", a, b)
        if ok:
            return res
    if isinstance(a, str) and isinstance(b, list):
        flat = [el for row in (b if b and isinstance(b[0], list) else [b]) for el in row]
        return np.array([[any(a == str(el) for el in flat)]], dtype=np.bool_)
    if isinstance(b, str) and isinstance(a, list):
        flat = [el for row in (a if a and isinstance(a[0], list) else [a]) for el in row]
        return np.array([[any(b == str(el) for el in flat)]], dtype=np.bool_)
    if isinstance(a, str) or isinstance(b, str):
        return np.array([[str(a) == str(b)]], dtype=np.bool_)
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(aa == bb, dtype=np.bool_)


def ml_switch_match(val: Any, case_expr: Any) -> bool:
    """MATLAB ``switch val; case case_expr`` matcher (supports cell-array cases)."""
    if isinstance(case_expr, list):
        rows = case_expr if (case_expr and isinstance(case_expr[0], list)) else [case_expr]
        return any(ml_bool(ml_eq(val, el)) for row in rows for el in row)
    return ml_bool(ml_eq(val, case_expr))


def ml_ne(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("ne", a, b)
        if ok:
            return res
    if isinstance(a, str) or isinstance(b, str):
        return np.array([[str(a) != str(b)]], dtype=np.bool_)
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(aa != bb, dtype=np.bool_)


def ml_lt(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("lt", a, b)
        if ok:
            return res
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(aa < bb, dtype=np.bool_)


def ml_le(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("le", a, b)
        if ok:
            return res
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(aa <= bb, dtype=np.bool_)


def ml_gt(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("gt", a, b)
        if ok:
            return res
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(aa > bb, dtype=np.bool_)


def ml_ge(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("ge", a, b)
        if ok:
            return res
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(aa >= bb, dtype=np.bool_)


def ml_and(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("and", a, b)
        if ok:
            return res
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(np.logical_and(aa != 0, bb != 0), dtype=np.bool_)


def ml_or(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        ok, res = _dispatch_binop("or", a, b)
        if ok:
            return res
    aa, bb = _align_nd(ml_array(a), ml_array(b))
    return np.asarray(np.logical_or(aa != 0, bb != 0), dtype=np.bool_)


def ml_not(a: Any) -> Any:
    if _is_matlab_obj(a):
        ok, res = _dispatch_unop("not", a)
        if ok:
            return res
    return np.asarray(np.logical_not(ml_array(a) != 0), dtype=np.bool_)
