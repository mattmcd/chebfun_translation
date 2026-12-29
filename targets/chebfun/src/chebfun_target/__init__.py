"""Translated 1D Chebfun classes, standalone approximation algorithms, and Pythonic facade."""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Any

from chebfun_target._version import __version__
from chebfun_target.api import (
    aaa,
    aaatrig,
    abs,
    chebfun,
    conv,
    cos,
    cosh,
    cumsum,
    diff,
    eigs,
    exp,
    expm,
    log,
    minandmax,
    norm,
    qr,
    roots,
    sign,
    sin,
    sinh,
    sqrt,
    sum,
    svd,
    tan,
    tanh,
    var,
)
from chebfun_target.chebfun import Chebfun, Full1DRequiredError
from chebfun_target.chebop import Chebop, chebop, has_full_chebop, reset_v5_cache
from chebfun_target.chebtech2 import (
    chebtech,
    chebtech2,
    chebtech2_from_coeffs,
    onefun,
    smoothfun,
)
from chebfun_target.prefs import chebfunpref, cheboppref, chebpref
from chebfun_target.translated.standardChop import standardChop

if TYPE_CHECKING:
    from chebfun_target.api import (
        adchebfun,
        bary,
        barymat,
        baryWeights,
        chebcolloc2,
        chebfun_v5,
        chebmatrix,
        chebop_v5,
        cumsummat,
        deltafun,
        diffmat,
        functionalBlock,
        hermpts,
        intmat,
        jacpts,
        lagpts,
        lebesgue,
        legpts,
        linop,
        minimax,
        operatorBlock,
        padeapprox,
        treeVar,
        trigBary,
        trigcolloc,
        trigpts,
        trigspec,
        trigtech,
        ultraS,
    )
    from chebfun_target.chebtech2 import chebtech1
    from chebfun_target.translated.bndfun import bndfun
    from chebfun_target.translated.classicfun import classicfun
    from chebfun_target.translated.domain import domain
    from chebfun_target.translated.fun import fun
    from chebfun_target.translated.mapping import mapping
    from chebfun_target.translated.singfun import singfun
    from chebfun_target.translated.unbndfun import unbndfun

_LAZY_SUBMODULES: dict[str, tuple[str, str]] = {
    "bndfun": ("chebfun_target.translated.bndfun", "bndfun"),
    "chebtech1": ("chebfun_target.chebtech2", "chebtech1"),
    "classicfun": ("chebfun_target.translated.classicfun", "classicfun"),
    "domain": ("chebfun_target.translated.domain", "domain"),
    "fun": ("chebfun_target.translated.fun", "fun"),
    "mapping": ("chebfun_target.translated.mapping", "mapping"),
    "singfun": ("chebfun_target.translated.singfun", "singfun"),
    "unbndfun": ("chebfun_target.translated.unbndfun", "unbndfun"),
}


def __getattr__(name: str) -> Any:
    if name in _LAZY_SUBMODULES:
        mod_name, attr_name = _LAZY_SUBMODULES[name]
        mod = importlib.import_module(mod_name)
        val = getattr(mod, attr_name)
        globals()[name] = val
        return val
    import chebfun_target.api as _api

    if hasattr(_api, name):
        val = getattr(_api, name)
        globals()[name] = val
        return val
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)


__all__ = [
    "Chebfun",
    "Chebop",
    "Full1DRequiredError",
    "__version__",
    "aaa",
    "aaatrig",
    "abs",
    "adchebfun",
    "bary",
    "baryWeights",
    "barymat",
    "bndfun",
    "chebcolloc2",
    "chebfun",
    "chebfun_v5",
    "chebfunpref",
    "chebmatrix",
    "chebop",
    "chebop_v5",
    "cheboppref",
    "chebpref",
    "chebtech",
    "chebtech1",
    "chebtech2",
    "chebtech2_from_coeffs",
    "classicfun",
    "conv",
    "cos",
    "cosh",
    "cumsum",
    "cumsummat",
    "deltafun",
    "diff",
    "diffmat",
    "domain",
    "eigs",
    "exp",
    "expm",
    "fun",
    "functionalBlock",
    "has_full_chebop",
    "hermpts",
    "intmat",
    "jacpts",
    "lagpts",
    "lebesgue",
    "legpts",
    "linop",
    "log",
    "mapping",
    "minandmax",
    "minimax",
    "norm",
    "onefun",
    "operatorBlock",
    "padeapprox",
    "qr",
    "reset_v5_cache",
    "roots",
    "sign",
    "sin",
    "singfun",
    "sinh",
    "smoothfun",
    "sqrt",
    "standardChop",
    "sum",
    "svd",
    "tan",
    "tanh",
    "treeVar",
    "trigBary",
    "trigcolloc",
    "trigpts",
    "trigspec",
    "trigtech",
    "ultraS",
    "unbndfun",
    "var",
]
