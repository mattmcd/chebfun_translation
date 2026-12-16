"""Tests for package-per-class OOP emission in ``matlab-backends``."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np

import matlab_runtime_numpy as ml
from matlab_backends import emit_class_package, ensure_lazy_helper
from matlab_ir import MatlabSymbolTable, lower_class_folder


def test_emit_class_package_inheritance_private_dunders_and_handle(tmp_path: Path) -> None:
    src_root = tmp_path / "matlab_src"
    base_dir = src_root / "@BaseBox"
    sub_dir = src_root / "@SubBox"
    priv_dir = sub_dir / "private"
    handle_dir = src_root / "@HandleBox"
    priv_dir.mkdir(parents=True)
    base_dir.mkdir(parents=True)
    handle_dir.mkdir(parents=True)

    (base_dir / "BaseBox.m").write_text(
        """
classdef BaseBox
    properties
        val = 0
    end
    methods (Static = true, Abstract = true)
        y = scale(x)
    end
    methods
        function obj = BaseBox(v)
            if nargin > 0
                obj.val = v;
            end
        end
    end
end
""",
        encoding="utf-8",
    )
    (base_dir / "plus.m").write_text(
        """
function h = plus(f, g)
    if isa(g, 'BaseBox')
        v = f.val + g.val;
    else
        v = f.val + g;
    end
    h = f;
    h.val = v;
end
""",
        encoding="utf-8",
    )
    (sub_dir / "SubBox.m").write_text(
        """
classdef SubBox < BaseBox
    methods
        function obj = SubBox(v)
            if nargin > 0
                obj = obj@BaseBox(v);
            end
        end
    end
end
""",
        encoding="utf-8",
    )
    (sub_dir / "scale.m").write_text(
        "function y = scale(x)\n y = helper_double(x);\nend\n",
        encoding="utf-8",
    )
    (priv_dir / "helper_double.m").write_text(
        "function y = helper_double(x)\n y = 2 * x;\nend\n",
        encoding="utf-8",
    )
    (handle_dir / "HandleBox.m").write_text(
        """
classdef HandleBox < handle
    properties
        count = 0
    end
    methods
        function obj = HandleBox(c)
            if nargin > 0
                obj.count = c;
            end
        end
        function bump(obj, d)
            obj.count = obj.count + d;
        end
    end
end
""",
        encoding="utf-8",
    )

    table = MatlabSymbolTable.from_directories([src_root])
    out_pkg_root = tmp_path / "out_pkg"
    out_pkg_root.mkdir()
    (out_pkg_root / "__init__.py").write_text("", encoding="utf-8")
    ensure_lazy_helper(out_pkg_root)

    sym_reg = {
        "BaseBox": ("out_pkg.BaseBox._class", "BaseBox"),
        "SubBox": ("out_pkg.SubBox._class", "SubBox"),
        "HandleBox": ("out_pkg.HandleBox._class", "HandleBox"),
    }

    for cname in ("BaseBox", "SubBox", "HandleBox"):
        bundle = lower_class_folder(src_root / f"@{cname}", symbol_table=table)
        emit_class_package(
            bundle,
            out_pkg_root / cname,
            package_root="out_pkg",
            symbol_registry=sym_reg,
            base_class_imports=sym_reg,
        )

    sys.path.insert(0, str(tmp_path))
    try:
        sub_mod = importlib.import_module("out_pkg.SubBox")
        handle_mod = importlib.import_module("out_pkg.HandleBox")
        SubBox = sub_mod.SubBox
        HandleBox = handle_mod.HandleBox

        # Constructor + superclass delegation
        a = SubBox(3.0)
        b = SubBox(4.0)
        # Inherited static method + private helper isolation
        np.testing.assert_allclose(SubBox.scale(5.0), [[10.0]])
        np.testing.assert_allclose(a.scale(5.0), [[10.0]])

        # Operator dunder + Value-class CoW isolation (`a` must not mutate!)
        c = a + b
        np.testing.assert_allclose(c.val, [[7.0]])
        np.testing.assert_allclose(a.val, [[3.0]])
        np.testing.assert_allclose((a + 2.0).val, [[5.0]])

        # Handle class mutates in place
        h = HandleBox(10.0)
        h.bump(5.0)
        np.testing.assert_allclose(h.count, [[15.0]])
        assert isinstance(h, ml.MatlabHandleObject)
    finally:
        sys.path.remove(str(tmp_path))
        for k in list(sys.modules):
            if k == "out_pkg" or k.startswith("out_pkg."):
                del sys.modules[k]
