"""Structured result normalization and assertions for MATLAB Chebfun tests."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import Any

from matlab_oracle.discovery import ChebfunTestSpec


def _flatten_matlab_values(raw: object) -> list[Any]:
    """Flatten a scalar, MATLAB array, or nested Python sequence into a list.

    For MATLAB Engine arrays (``matlab.logical``, ``matlab.double``, etc.),
    ``raw._data`` preserves MATLAB's column-major linear indexing order, which
    matches ``find(~pass)`` in ``chebtest.m``.
    """
    if raw is None:
        return []
    if isinstance(raw, (bool, int, float)):
        return [raw]
    if isinstance(raw, (str, bytes)):
        msg = f"Expected numeric/logical MATLAB pass value, got {type(raw).__name__}"
        raise TypeError(msg)

    # matlab.logical / matlab.double expose a flat column-major array in _data.
    raw_data = getattr(raw, "_data", None)
    if raw_data is not None and isinstance(raw_data, Iterable):
        return list(raw_data)

    if isinstance(raw, Iterable):
        out: list[Any] = []
        for item in raw:
            out.extend(_flatten_matlab_values(item))
        return out

    msg = f"Unsupported MATLAB return type for pass vector: {type(raw).__name__}"
    raise TypeError(msg)


def normalize_pass_vector(raw: object) -> tuple[bool, ...]:
    """Convert any MATLAB pass scalar, vector, or matrix into a flat tuple of booleans."""
    return tuple(bool(v) for v in _flatten_matlab_values(raw))


def normalize_int_vector(raw: object) -> tuple[int, ...]:
    """Convert a MATLAB numeric scalar or vector into a flat tuple of ints."""
    return tuple(int(v) for v in _flatten_matlab_values(raw))


@dataclass(frozen=True, slots=True)
class ChebfunTestResult:
    """Structured outcome of executing a single Chebfun MATLAB test file."""

    spec: ChebfunTestSpec
    passed: bool
    pass_vector: tuple[bool, ...]
    shape: tuple[int, ...]
    failed_indices: tuple[int, ...]
    duration_sec: float
    crashed: bool = False
    error_id: str = ""
    error_message: str = ""
    error_stack: str = ""

    @property
    def total_subtests(self) -> int:
        return len(self.pass_vector)

    @property
    def passed_subtests(self) -> int:
        return sum(1 for ok in self.pass_vector if ok)

    @property
    def failed_subtests(self) -> int:
        return len(self.failed_indices)

    def format_failure(self) -> str:
        """Build a diagnostic failure message matching ``chebtest.m`` semantics."""
        if self.crashed:
            lines = [
                f"Chebfun test CRASHED: {self.spec.test_id} ({self.spec.path})",
                f"Duration : {self.duration_sec:.4f}s",
                f"Error ID : {self.error_id or '<none>'}",
                f"Message  : {self.error_message}",
            ]
            if self.error_stack:
                lines.append("MATLAB stack:")
                lines.append(self.error_stack)
            return "\n".join(lines)

        if self.total_subtests == 0:
            return (
                f"Chebfun test returned empty pass vector: {self.spec.test_id} "
                f"({self.spec.path}) in {self.duration_sec:.4f}s"
            )

        failed_str = ",".join(str(idx) for idx in self.failed_indices)
        vec_str = " ".join("1" if ok else "0" for ok in self.pass_vector)
        return (
            f"Chebfun test FAILED: {self.spec.test_id} ({self.spec.path})\n"
            f"Summary        : {self.passed_subtests}/{self.total_subtests} subtests passed "
            f"(shape={self.shape}, duration={self.duration_sec:.4f}s)\n"
            f"Failed indices : {{{failed_str}}} (1-based MATLAB linear indices)\n"
            f"Pass vector    : [{vec_str}]"
        )

    def assert_passed(self) -> None:
        """Raise ``AssertionError`` with structured diagnostics if the test did not pass."""
        if not self.passed:
            raise AssertionError(self.format_failure())


def result_from_pass_vector(
    spec: ChebfunTestSpec,
    raw_pass: object,
    *,
    duration_sec: float = 0.0,
    shape: tuple[int, ...] | None = None,
) -> ChebfunTestResult:
    """Build a ``ChebfunTestResult`` directly from a raw MATLAB pass vector."""
    pass_vector = normalize_pass_vector(raw_pass)
    failed_indices = tuple(idx for idx, ok in enumerate(pass_vector, start=1) if not ok)
    inferred_shape = shape if shape is not None else (1, len(pass_vector))
    passed = len(pass_vector) > 0 and len(failed_indices) == 0
    return ChebfunTestResult(
        spec=spec,
        passed=passed,
        pass_vector=pass_vector,
        shape=inferred_shape,
        failed_indices=failed_indices,
        duration_sec=duration_sec,
    )


def result_from_matlab_struct(
    spec: ChebfunTestSpec,
    raw: Mapping[str, Any],
) -> ChebfunTestResult:
    """Convert the struct returned by ``run_chebfun_test.m`` into ``ChebfunTestResult``."""
    crashed = bool(raw.get("crashed", False))
    duration_sec = float(raw.get("duration_sec", 0.0))

    if crashed:
        return ChebfunTestResult(
            spec=spec,
            passed=False,
            pass_vector=(),
            shape=(0, 0),
            failed_indices=(),
            duration_sec=duration_sec,
            crashed=True,
            error_id=str(raw.get("error_id", "")),
            error_message=str(raw.get("error_message", "")),
            error_stack=str(raw.get("error_stack", "")),
        )

    pass_vector = normalize_pass_vector(raw.get("pass_vector"))
    shape = normalize_int_vector(raw.get("shape")) or (1, len(pass_vector))
    raw_failed = normalize_int_vector(raw.get("failed_indices"))
    failed_indices = (
        raw_failed
        if raw_failed
        else tuple(idx for idx, ok in enumerate(pass_vector, start=1) if not ok)
    )
    passed = bool(raw.get("passed", False)) and len(pass_vector) > 0 and len(failed_indices) == 0

    return ChebfunTestResult(
        spec=spec,
        passed=passed,
        pass_vector=pass_vector,
        shape=shape,
        failed_indices=failed_indices,
        duration_sec=duration_sec,
    )
