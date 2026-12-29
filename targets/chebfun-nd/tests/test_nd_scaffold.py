"""Scaffold, preferences, and coexistence tests for ``chebfun-nd`` (M10.0)."""

from __future__ import annotations

import pytest

import chebfun_nd
import chebfun_target as cb
from chebfun_target import chebfunpref


def test_chebfun_nd_version_and_scaffold_exports() -> None:
    assert chebfun_nd.__version__ == "0.1.0"
    assert isinstance(chebfun_nd.available_nd_classes(), tuple)
    assert chebfun_nd.has_nd_translated() == (len(chebfun_nd.available_nd_classes()) > 0)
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
    if not chebfun_nd.has_nd_translated("chebfun2"):
        with pytest.raises(ModuleNotFoundError, match="chebfun2"):
            _ = chebfun_nd.chebfun2
    with pytest.raises(AttributeError, match="nonexistent_nd_symbol"):
        _ = chebfun_nd.nonexistent_nd_symbol
