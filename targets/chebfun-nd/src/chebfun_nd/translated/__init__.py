"""Auto-translated Chebfun packages from manifest 'chebfun_m10'."""

from __future__ import annotations

import importlib
from pathlib import Path
from typing import Any

__manifest_name__: str = 'chebfun_m10'
__compiler_version__: str = '0.11.0'
__runtime_version__: str = '0.13.0'

_PKG_DIR: Path = Path(__file__).resolve().parent

_CLASSES: tuple[str, ...] = ('separableApprox', 'chebfun2', 'chebfun2v', 'adchebfun2', 'chebop2', 'spherefun', 'spherefunv', 'diskfun', 'diskfunv', 'chebfun3', 'chebfun3t', 'chebfun3v', 'ballfun', 'ballfunv', 'spinpreference', 'spinpref', 'spinpref2', 'spinpref3', 'spinprefsphere', 'spinscheme', 'expinteg', 'imex', 'spinoperator', 'spinop', 'spinop2', 'spinop3', 'spinopsphere')


def refresh_exports() -> None:
    """Bind all translated MATLAB classes currently installed on disk."""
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
