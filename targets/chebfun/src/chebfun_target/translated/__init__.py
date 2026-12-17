"""Auto-translated Chebfun packages from manifest 'chebfun_m8'."""

from __future__ import annotations

import importlib
from pathlib import Path
from typing import Any

_PKG_DIR: Path = Path(__file__).resolve().parent

_CLASSES: tuple[str, ...] = (
    "domain",
    "mapping",
    "onefun",
    "smoothfun",
    "chebtech",
    "chebtech1",
    "chebtech2",
    "trigtech",
    "singfun",
    "fun",
    "classicfun",
    "bndfun",
    "unbndfun",
    "deltafun",
    "chebfun",
    "linBlock",
    "operatorBlock",
    "functionalBlock",
    "blockFunction",
    "blockCoeff",
    "chebmatrix",
    "linopConstraint",
    "linop",
    "opDiscretization",
    "valsDiscretization",
    "chebcolloc",
    "chebcolloc1",
    "chebcolloc2",
    "trigcolloc",
    "coeffsDiscretization",
    "ultraS",
    "trigspec",
    "adchebfun",
    "treeVar",
    "chebop",
)


def refresh_exports() -> None:
    """Bind all translated MATLAB classes currently installed on disk onto this package."""
    for cls_name in _CLASSES:
        if (_PKG_DIR / cls_name).is_dir():
            mod = importlib.import_module(f"{__name__}.{cls_name}")
            globals()[cls_name] = getattr(mod, cls_name)


def __getattr__(name: str) -> Any:
    if name in _CLASSES and (_PKG_DIR / name).is_dir():
        mod = importlib.import_module(f"{__name__}.{name}")
        val = getattr(mod, name)
        globals()[name] = val
        return val
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)


refresh_exports()
