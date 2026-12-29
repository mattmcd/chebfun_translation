"""Lazy accessors and availability checks for translated multidimensional Chebfun classes."""

from __future__ import annotations

import importlib
from pathlib import Path
from typing import Any

ND_CLASS_NAMES: tuple[str, ...] = (
    "separableApprox",
    "chebfun2",
    "chebfun2v",
    "adchebfun2",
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
    "spinpreference",
    "spinpref",
    "spinpref2",
    "spinpref3",
    "spinprefsphere",
    "spinscheme",
    "expinteg",
    "imex",
    "spinoperator",
    "spinop",
    "spinop2",
    "spinop3",
    "spinopsphere",
)

ND_ROOT_FUNCTIONS: tuple[str, ...] = (
    "chebfun2eps",
    "chebfun3eps",
    "chebpts2",
    "chebpts3",
    "paduapts",
    "randnfun2",
    "randnfundisk",
    "randnfunsphere",
    "spin",
    "spin2",
    "spin3",
    "spincomp",
    "spinsphere",
)

_TRANSLATED_DIR: Path = Path(__file__).resolve().parent / "translated"


def available_nd_classes() -> tuple[str, ...]:
    """Return the subset of translated ND class directories currently installed on disk."""
    if not _TRANSLATED_DIR.is_dir():
        return ()
    return tuple(name for name in ND_CLASS_NAMES if (_TRANSLATED_DIR / name).is_dir())


def has_nd_translated(class_name: str | None = None) -> bool:
    """Return True if translated ND code (or a specific *class_name*) is installed."""
    if class_name is not None:
        return (_TRANSLATED_DIR / class_name).is_dir()
    return len(available_nd_classes()) > 0


def resolve_nd_symbol(name: str) -> Any:
    """Import and return a translated ND class or root function by MATLAB name."""
    if name in ND_CLASS_NAMES:
        if not has_nd_translated(name):
            msg = (
                f"Multidimensional Chebfun class {name!r} is not installed in "
                "chebfun_nd.translated yet."
            )
            raise ModuleNotFoundError(msg)
        mod = importlib.import_module(f"chebfun_nd.translated.{name}")
        return getattr(mod, name)
    if name in ND_ROOT_FUNCTIONS:
        if not (_TRANSLATED_DIR / f"{name}.py").is_file():
            msg = (
                f"Multidimensional Chebfun function {name!r} is not installed in "
                "chebfun_nd.translated yet."
            )
            raise ModuleNotFoundError(msg)
        mod = importlib.import_module(f"chebfun_nd.translated.{name}")
        return getattr(mod, name)
    msg = f"Unknown chebfun_nd symbol {name!r}"
    raise AttributeError(msg)
