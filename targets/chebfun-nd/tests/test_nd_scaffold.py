"""Scaffold, preferences, and coexistence tests for ``chebfun-nd`` (M10.0 / M10.1)."""

from __future__ import annotations

import pytest

import chebfun_nd
import chebfun_target as cb
from chebfun_target import chebfunpref


def test_chebfun_nd_version_and_m10_3_exports() -> None:
    assert chebfun_nd.__version__ == "0.4.0"
    avail = chebfun_nd.available_nd_classes()
    assert isinstance(avail, tuple)
    for cls_name in (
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
    ):
        assert cls_name in avail
        assert chebfun_nd.has_nd_translated(cls_name)
        cls_obj = getattr(chebfun_nd, cls_name)
        assert isinstance(cls_obj, type)
    for fn_name in (
        "chebfun2eps",
        "chebfun3eps",
        "chebpts2",
        "chebpts3",
        "paduapts",
        "randnfun2",
        "randnfunsphere",
        "randnfundisk",
    ):
        fn_obj = getattr(chebfun_nd, fn_name)
        assert callable(fn_obj)
    # 1D facade remains intact and independently versioned
    assert cb.__version__ == "0.9.0"


def test_chebfunpref_includes_cheb2_and_cheb3_defaults() -> None:
    chebfunpref.setDefaults("factory")
    pref = chebfunpref()
    assert pref.cheb2Prefs.chebfun2eps == pytest.approx(2.0**-52)
    assert pref.cheb2Prefs.maxRank == 513
    assert pref.cheb2Prefs.sampleTest == 1

    assert pref.cheb3Prefs.constructor == "chebfun3f"
    assert pref.cheb3Prefs.chebfun3eps == pytest.approx(2.0**-52)
    assert pref.cheb3Prefs.maxRank == 128
    assert pref.cheb3Prefs.sampleTest == 1


def test_untranslated_nd_symbol_fails_cleanly() -> None:
    if not chebfun_nd.has_nd_translated("spinop"):
        with pytest.raises(ModuleNotFoundError, match="spinop"):
            _ = chebfun_nd.spinop
    with pytest.raises(AttributeError, match="nonexistent_nd_symbol"):
        _ = chebfun_nd.nonexistent_nd_symbol
