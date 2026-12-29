"""Tests for cross-package manifest ``extends`` composition and version provenance."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
import pytest

import matlab_backends
import matlab_runtime_numpy as ml
from matlab_backends import load_manifest, run_manifest


def test_manifest_extends_cross_package_inheritance_and_version_stamps(tmp_path: Path) -> None:
    src_root = tmp_path / "matlab_src"
    base_dir = src_root / "@BaseScalar"
    child_dir = src_root / "@ChildPair"
    base_dir.mkdir(parents=True)
    child_dir.mkdir(parents=True)

    (src_root / "double_val.m").write_text(
        "function y = double_val(x)\n    y = 2 * x;\nend\n",
        encoding="utf-8",
    )
    (base_dir / "BaseScalar.m").write_text(
        """
classdef BaseScalar
    properties
        val = 0
    end
    methods
        function obj = BaseScalar(v)
            if nargin > 0
                obj.val = v;
            end
        end
    end
end
""",
        encoding="utf-8",
    )
    (child_dir / "ChildPair.m").write_text(
        """
classdef ChildPair < BaseScalar
    properties
        extra = 0
    end
    methods
        function obj = ChildPair(v, e)
            if nargin > 0
                obj = obj@BaseScalar(double_val(v));
                obj.extra = e;
            end
        end
        function s = total(obj)
            s = obj.val + obj.extra;
        end
    end
end
""",
        encoding="utf-8",
    )

    manifests_dir = tmp_path / "manifests"
    manifests_dir.mkdir()
    parent_yaml = manifests_dir / "parent.yaml"
    child_yaml = manifests_dir / "child.yaml"

    parent_yaml.write_text(
        """
name: parent_test
source_root: matlab_src
output_src_root: pkg_base/translated
output_package: pkg_base.translated
classes:
  - BaseScalar
root_functions:
  - double_val.m
""",
        encoding="utf-8",
    )
    child_yaml.write_text(
        """
name: child_test
extends:
  - manifests/parent.yaml
source_root: matlab_src
output_src_root: pkg_nd/translated
output_package: pkg_nd.translated
classes:
  - ChildPair
""",
        encoding="utf-8",
    )

    (tmp_path / "pkg_base").mkdir()
    (tmp_path / "pkg_base" / "__init__.py").write_text("", encoding="utf-8")
    (tmp_path / "pkg_nd").mkdir()
    (tmp_path / "pkg_nd" / "__init__.py").write_text("", encoding="utf-8")

    m_parent = load_manifest(parent_yaml, repo_root=tmp_path)
    rep_parent = run_manifest(m_parent, translate_tests=False)
    assert rep_parent.classes_translated == 1
    assert rep_parent.root_functions_translated == 1

    m_child = load_manifest(child_yaml, repo_root=tmp_path)
    assert len(m_child.parent_manifests) == 1
    rep_child = run_manifest(m_child, translate_tests=False)
    assert rep_child.classes_translated == 1
    # Parent classes/functions must NOT be duplicated into child output directory
    assert not (tmp_path / "pkg_nd" / "translated" / "BaseScalar").exists()
    assert not (tmp_path / "pkg_nd" / "translated" / "double_val.py").exists()

    sys.path.insert(0, str(tmp_path))
    try:
        base_tr = importlib.import_module("pkg_base.translated")
        nd_tr = importlib.import_module("pkg_nd.translated")

        assert base_tr.__manifest_name__ == "parent_test"
        assert base_tr.__compiler_version__ == matlab_backends.__version__
        assert base_tr.__runtime_version__ == ml.__version__
        assert nd_tr.__manifest_name__ == "child_test"
        assert nd_tr.__compiler_version__ == matlab_backends.__version__

        pair = nd_tr.ChildPair(3.0, 5.0)
        assert isinstance(pair, base_tr.BaseScalar)
        np.testing.assert_allclose(pair.val, [[6.0]])
        np.testing.assert_allclose(pair.total(), [[11.0]])
    finally:
        sys.path.remove(str(tmp_path))
        for k in list(sys.modules):
            if k in ("pkg_base", "pkg_nd") or k.startswith(("pkg_base.", "pkg_nd.")):
                del sys.modules[k]


def test_manifest_extends_detects_circular_dependency(tmp_path: Path) -> None:
    a_yaml = tmp_path / "a.yaml"
    b_yaml = tmp_path / "b.yaml"
    a_yaml.write_text(
        """
name: a
extends: [b.yaml]
source_root: src
output_src_root: out_a
output_package: out_a
""",
        encoding="utf-8",
    )
    b_yaml.write_text(
        """
name: b
extends: [a.yaml]
source_root: src
output_src_root: out_b
output_package: out_b
""",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Circular manifest extends"):
        load_manifest(a_yaml, repo_root=tmp_path)


def test_manifest_extends_missing_parent_raises(tmp_path: Path) -> None:
    bad_yaml = tmp_path / "bad.yaml"
    bad_yaml.write_text(
        """
name: bad
extends: [does_not_exist.yaml]
source_root: src
output_src_root: out
output_package: out
""",
        encoding="utf-8",
    )
    with pytest.raises(FileNotFoundError, match="Extended manifest"):
        load_manifest(bad_yaml, repo_root=tmp_path)
