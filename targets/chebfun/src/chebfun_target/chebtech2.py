"""Mechanically translated ``onefun`` / ``smoothfun`` / ``chebtech*`` class re-exports."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech import chebtech as _chebtech
from chebfun_target.translated.chebtech2 import chebtech2 as _chebtech2
from chebfun_target.translated.onefun import onefun as _onefun
from chebfun_target.translated.smoothfun import smoothfun as _smoothfun

if TYPE_CHECKING:
    from chebfun_target.translated.chebtech1 import chebtech1

# Translated MATLAB classes dynamically attach standalone @ClassName/*.m methods.
chebtech: Any = _chebtech
chebtech2: Any = _chebtech2
onefun: Any = _onefun
smoothfun: Any = _smoothfun


def __getattr__(name: str) -> Any:
    if name == "chebtech1":
        from chebfun_target.translated.chebtech1 import chebtech1 as _chebtech1

        val: Any = _chebtech1
        globals()["chebtech1"] = val
        return val
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)


def chebtech2_from_coeffs(coeffs: Any) -> Any:
    """Construct a translated ``chebtech2`` directly from Chebyshev coefficients."""
    return chebtech2(ml.ml_cell((ml.ml_empty(), ml.ml_array(coeffs))))


__all__ = [
    "chebtech",
    "chebtech1",
    "chebtech2",
    "chebtech2_from_coeffs",
    "onefun",
    "smoothfun",
]
