"""Tests for ``ClassBundle`` and ``lower_class_folder`` OOP lowering in ``matlab-ir``."""

from __future__ import annotations

from pathlib import Path

from matlab_ir import (
    ClassBundle,
    MatlabSymbolTable,
    ir_from_json,
    ir_to_json,
    lower_class_folder,
    lower_source,
)

REPO_ROOT = Path(__file__).resolve().parents[3]
CHEBFUN_ROOT = REPO_ROOT / "vendor" / "chebfun"


def test_lower_chebtech2_class_bundle_and_roundtrip() -> None:
    table = MatlabSymbolTable.from_directories([CHEBFUN_ROOT])

    assert table.get_ancestors("chebtech2") == ("chebtech", "smoothfun", "onefun")
    assert not table.is_handle_class("chebtech2")
    assert table.is_static_method("chebtech2", "chebpts")
    assert table.is_static_method("chebtech2", "vals2coeffs")
    assert table.is_static_method("chebtech2", "make")
    assert not table.is_static_method("chebtech2", "get")

    bundle = lower_class_folder(
        CHEBFUN_ROOT / "@chebtech2",
        symbol_table=table,
        exclude_patterns=("plot*",),
    )
    assert isinstance(bundle, ClassBundle)
    assert bundle.name == "chebtech2"
    assert bundle.superclasses == ("chebtech",)
    assert not bundle.is_handle
    assert bundle.classdef_module is not None

    method_names = {name for name, _ in bundle.method_modules}
    expected = {"chebpts", "vals2coeffs", "coeffs2vals", "alias", "refine", "make", "get"}
    assert expected <= method_names
    assert "chebpts" in bundle.static_methods
    assert "refine" in bundle.static_methods
    assert "get" not in bundle.static_methods

    # JSON round-trip must be lossless
    payload = ir_to_json(bundle)
    reconstructed = ir_from_json(payload)
    assert reconstructed == bundle


def test_lower_chebtech_excludes_plots_and_lowers_checks() -> None:
    table = MatlabSymbolTable.from_directories([CHEBFUN_ROOT])
    bundle = lower_class_folder(
        CHEBFUN_ROOT / "@chebtech",
        symbol_table=table,
        exclude_patterns=("plot*", "disp*"),
    )
    method_names = {name for name, _ in bundle.method_modules}

    assert "populate" in method_names
    assert "happinessCheck" in method_names
    assert "standardCheck" in method_names
    assert "classicCheck" in method_names
    assert not any(m.startswith("plot") for m in method_names)


def test_lower_synthetic_class_with_private_helpers(tmp_path: Path) -> None:
    cls_dir = tmp_path / "@MyTech"
    priv_dir = cls_dir / "private"
    priv_dir.mkdir(parents=True)
    (cls_dir / "MyTech.m").write_text(
        "classdef MyTech\nproperties\n x = 1\nend\nend\n",
        encoding="utf-8",
    )
    (cls_dir / "compute.m").write_text(
        "function y = compute(obj, a)\n y = helper(obj.x, a);\nend\n",
        encoding="utf-8",
    )
    (priv_dir / "helper.m").write_text(
        "function z = helper(u, v)\n z = u + v;\nend\n",
        encoding="utf-8",
    )

    bundle = lower_class_folder(cls_dir)
    assert bundle.name == "MyTech"
    assert [m for m, _ in bundle.method_modules] == ["compute"]
    assert [p for p, _ in bundle.private_modules] == ["helper"]
    # Verify private helper call was tagged as private_function
    compute_fn = bundle.method_modules[0][1].functions[0]
    from matlab_ir import Assign, Call

    assign = compute_fn.body[0]
    assert isinstance(assign, Assign)
    assert isinstance(assign.value, Call)
    assert assign.value.resolution == "private_function"


def test_handle_class_skips_receiver_cow_guard() -> None:
    src = """
classdef Counter < handle
    properties
        count = 0
    end
    methods
        function obj = increment(obj, delta)
            obj.count = obj.count + delta;
        end
    end
end
"""
    mod = lower_source(src, module_name="Counter")
    inc_fn = mod.classes[0].method_blocks[0].functions[0]
    assert "obj" not in inc_fn.mutated_params

    val_src = """
classdef ValCounter
    properties
        count = 0
    end
    methods
        function obj = increment(obj, delta)
            obj.count = obj.count + delta;
        end
    end
end
"""
    val_mod = lower_source(val_src, module_name="ValCounter")
    val_inc_fn = val_mod.classes[0].method_blocks[0].functions[0]
    assert "obj" in val_inc_fn.mutated_params
