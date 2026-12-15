"""Core MATLAB array semantics: 2D-minimum arrays, 1-based indexing, concatenation, operators."""

from __future__ import annotations

import copy
from collections.abc import Iterator
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import linalg as sp_linalg

from matlab_runtime_numpy.context import MatlabObject, MatlabStruct

ML_COLON: slice = slice(None)


def _is_matlab_obj(x: Any) -> bool:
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
    if x is None:
        return ml_empty()
    if isinstance(x, np.ndarray):
        if x.ndim == 0:
            return x.reshape((1, 1))
        if x.ndim == 1:
            return x.reshape((1, x.shape[0]))
        return x
    if isinstance(x, (bool, np.bool_)):
        return np.array([[bool(x)]], dtype=np.bool_)
    if isinstance(x, (int, np.integer)):
        return np.array([[float(x)]], dtype=np.float64)
    if isinstance(x, (float, np.floating)):
        return np.array([[float(x)]], dtype=np.float64)
    if isinstance(x, (complex, np.complexfloating)):
        return np.array([[complex(x)]], dtype=np.complex128)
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
        return copy.copy(x)
    return x


def _is_int_like(v: float) -> bool:
    return np.isfinite(v) and float(v).is_integer()


def ml_colon(start: Any, stop: Any, step: Any = 1) -> NDArray[np.float64]:
    """MATLAB colon vector ``start:step:stop`` as a ``(1, N)`` float64 row vector."""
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


def ml_horzcat(*items: Any) -> NDArray[Any]:
    """MATLAB horizontal concatenation ``[a, b, ...]``."""
    arrays = [ml_array(item) for item in items]
    non_empty = [a for a in arrays if not (a.size == 0 and a.shape == (0, 0))]
    if not non_empty:
        return ml_empty()
    # Skip 0-column empties when non-empty rows exist with matching row count
    non_zero = [a for a in non_empty if a.size > 0]
    if non_zero:
        return np.concatenate(non_zero, axis=1)
    return np.concatenate(non_empty, axis=1)


def ml_vertcat(*items: Any) -> NDArray[Any]:
    """MATLAB vertical concatenation ``[a; b; ...]``."""
    arrays = [ml_array(item) for item in items]
    non_empty = [a for a in arrays if not (a.size == 0 and a.shape == (0, 0))]
    if not non_empty:
        return ml_empty()
    non_zero = [a for a in non_empty if a.size > 0]
    if non_zero:
        return np.concatenate(non_zero, axis=0)
    return np.concatenate(non_empty, axis=0)


def ml_end(arr: Any, dim: int, total_dims: int) -> int:
    """MATLAB ``end`` keyword inside indexing for 0-based *dim* out of *total_dims*."""
    if isinstance(arr, list):
        return len(arr)
    a = ml_array(arr)
    if total_dims <= 1:
        return int(a.size)
    if dim < a.ndim:
        return int(a.shape[dim])
    return 1


def _normalize_1d_index(idx: Any, dim_size: int) -> tuple[NDArray[np.intp], bool]:
    """Return ``(0-based intp array, was_scalar)`` for a single MATLAB dimension index."""
    if isinstance(idx, slice) and idx == ML_COLON:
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


def ml_get(arr: Any, *indices: Any) -> Any:
    """1-based MATLAB array indexing ``a(i)`` or ``a(i, j)``."""
    if callable(arr) and not isinstance(arr, np.ndarray):
        return arr(*indices)

    a = ml_array(arr)
    if len(indices) == 1:
        idx = indices[0]
        if isinstance(idx, slice) and idx == ML_COLON:
            return a.reshape((-1, 1), order="F")

        flat = a.ravel(order="F")
        if isinstance(idx, np.ndarray) and idx.dtype == np.bool_:
            mask = idx.ravel(order="F")
            selected = flat[mask]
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
            return ml_array(flat[pos])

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
        rows, _ = _normalize_1d_index(indices[0], a.shape[0])
        cols, _ = _normalize_1d_index(indices[1], a.shape[1])
        return a[np.ix_(rows, cols)]

    # General N-D indexing
    norm = [
        _normalize_1d_index(idx, a.shape[d] if d < a.ndim else 1)[0]
        for d, idx in enumerate(indices)
    ]
    return a[np.ix_(*norm)]


def _promote_dtype_for_set(arr: NDArray[Any], val: NDArray[Any]) -> NDArray[Any]:
    if arr.size == 0 and arr.shape == (0, 0):
        return np.empty((0, 0), dtype=val.dtype)
    common = np.result_type(arr.dtype, val.dtype)
    if arr.dtype != common:
        return arr.astype(common)
    return arr


def _extract_1d_write_positions(idx: Any, current_dim: int) -> tuple[NDArray[np.intp], int]:
    """Return ``(0-based positions, required_dim_size)`` allowing MATLAB auto-growth."""
    if isinstance(idx, slice) and idx == ML_COLON:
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


def ml_set(arr: Any, value: Any, *indices: Any) -> NDArray[Any]:
    """1-based MATLAB indexed assignment ``a(i) = v`` or ``a(i, j) = v`` with auto-growth."""
    val = ml_array(value)
    a = ml_array(arr)
    a = _promote_dtype_for_set(a, val)

    if len(indices) == 1:
        idx = indices[0]
        if isinstance(idx, slice) and idx == ML_COLON:
            if val.size == 1:
                a = a.copy()
                a[...] = val.reshape(-1)[0]
                return a
            return val.reshape(a.shape, order="F")

        # Auto-grow empty or 1D vector on linear assignment (e.g. `pass(k) = true`)
        positions, req = _extract_1d_write_positions(idx, a.size)
        if a.size == 0 and a.shape == (0, 0):
            a = np.zeros((1, req), dtype=a.dtype)
        elif req > a.size:
            if a.shape[0] <= 1:
                a = _grow_2d(a, 1, req)
            elif a.shape[1] <= 1:
                a = _grow_2d(a, req, 1)
            else:
                a = _grow_2d(a, 1, req)
        else:
            a = a.copy()

        if positions.size == 0:
            return a

        flat = a.ravel(order="F")
        if val.size == 1:
            flat[positions] = val.reshape(-1)[0]
        else:
            flat[positions] = val.ravel(order="F")
        return flat.reshape(a.shape, order="F")

    if len(indices) == 2:
        row_idx, col_idx = indices
        cur_r, cur_c = a.shape
        # Handle `a(:, j) = v` when `a` is empty
        if cur_r == 0 and isinstance(row_idx, slice) and row_idx == ML_COLON:
            cur_r = val.shape[0]
        if cur_c == 0 and isinstance(col_idx, slice) and col_idx == ML_COLON:
            cur_c = val.shape[1]

        rows, req_r = _extract_1d_write_positions(row_idx, cur_r)
        cols, req_c = _extract_1d_write_positions(col_idx, cur_c)
        a = _grow_2d(a, req_r, req_c).copy()

        if rows.size == 0 or cols.size == 0:
            return a

        if val.size == 1:
            a[np.ix_(rows, cols)] = val.reshape(-1)[0]
        else:
            a[np.ix_(rows, cols)] = val.reshape((rows.size, cols.size), order="F")
        return a

    msg = f"Unsupported indexing arity {len(indices)} in ml_set"
    raise NotImplementedError(msg)


def ml_cell(*rows: tuple[Any, ...]) -> list[list[Any]]:
    """Construct a 2D MATLAB cell array."""
    return [list(row) for row in rows]


def ml_cell_get(cell: list[list[Any]], *indices: Any) -> Any:
    """1-based MATLAB cell indexing ``c{i}`` or ``c{i, j}``."""
    if len(indices) == 1:
        k = ml_int(indices[0]) - 1
        nrows = len(cell)
        col = k // nrows
        row = k % nrows
        return cell[row][col]
    r = ml_int(indices[0]) - 1
    c = ml_int(indices[1]) - 1
    return cell[r][c]


def ml_cell_set(cell: list[list[Any]], value: Any, *indices: Any) -> list[list[Any]]:
    """1-based MATLAB cell assignment ``c{i} = v`` or ``c{i, j} = v``."""
    if len(indices) == 1:
        k = ml_int(indices[0]) - 1
        if not cell:
            cell = [[]]
        while len(cell[0]) <= k:
            cell[0].append(None)
        cell[0][k] = value
        return cell
    r = ml_int(indices[0]) - 1
    c = ml_int(indices[1]) - 1
    while len(cell) <= r:
        cell.append([])
    while len(cell[r]) <= c:
        cell[r].append(None)
    cell[r][c] = value
    return cell


def ml_iter(iterable: Any) -> Iterator[Any]:
    """Iterate column-by-column over a MATLAB expression (``for k = expr``)."""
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


def ml_add(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a + b
    return ml_array(a) + ml_array(b)


def ml_sub(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a - b
    return ml_array(a) - ml_array(b)


def ml_neg(a: Any) -> Any:
    if _is_matlab_obj(a):
        return -a
    return -ml_array(a)


def ml_pos(a: Any) -> Any:
    if _is_matlab_obj(a):
        return +a
    return +ml_array(a)


def ml_times(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a * b
    return ml_array(a) * ml_array(b)


def ml_mtimes(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a * b
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(aa) or _is_scalar_array(bb):
        return aa * bb
    return aa @ bb


def ml_rdivide(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a / b
    with np.errstate(divide="ignore", invalid="ignore"):
        return ml_array(a) / ml_array(b)


def ml_ldivide(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return b / a
    with np.errstate(divide="ignore", invalid="ignore"):
        return ml_array(b) / ml_array(a)


def ml_mrdivide(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a / b
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(bb):
        with np.errstate(divide="ignore", invalid="ignore"):
            return aa / bb
    return ml_mldivide(bb.T, aa.T).T


def ml_mldivide(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) and hasattr(a, "__mldivide__"):
        return a.__mldivide__(b)
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(aa):
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.asarray(bb / aa)
    if aa.shape[0] == aa.shape[1]:
        return np.asarray(sp_linalg.solve(aa, bb))
    sol, *_ = np.linalg.lstsq(aa, bb, rcond=None)
    return ml_array(sol)


def ml_power(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a**b
    aa, bb = ml_array(a), ml_array(b)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.asarray(np.power(aa, bb))


def ml_mpower(a: Any, b: Any) -> Any:
    if _is_matlab_obj(a) or _is_matlab_obj(b):
        return a**b
    aa, bb = ml_array(a), ml_array(b)
    if _is_scalar_array(aa) and _is_scalar_array(bb):
        return np.asarray(np.power(aa, bb))
    return ml_array(np.linalg.matrix_power(aa, ml_int(bb)))


def ml_transpose(a: Any) -> NDArray[Any]:
    return ml_array(a).T


def ml_ctranspose(a: Any) -> NDArray[Any]:
    return np.asarray(np.conj(ml_array(a)).T)


def ml_eq(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(a) == ml_array(b), dtype=np.bool_)


def ml_ne(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(a) != ml_array(b), dtype=np.bool_)


def ml_lt(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(a) < ml_array(b), dtype=np.bool_)


def ml_le(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(a) <= ml_array(b), dtype=np.bool_)


def ml_gt(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(a) > ml_array(b), dtype=np.bool_)


def ml_ge(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(a) >= ml_array(b), dtype=np.bool_)


def ml_and(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(np.logical_and(ml_array(a) != 0, ml_array(b) != 0), dtype=np.bool_)


def ml_or(a: Any, b: Any) -> NDArray[np.bool_]:
    return np.asarray(np.logical_or(ml_array(a) != 0, ml_array(b) != 0), dtype=np.bool_)


def ml_not(a: Any) -> NDArray[np.bool_]:
    return np.asarray(np.logical_not(ml_array(a) != 0), dtype=np.bool_)
