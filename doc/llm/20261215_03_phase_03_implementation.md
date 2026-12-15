# Phase 3 Implementation Summary: Normalized IR & Symbol Resolution (`matlab-ir`)

Phase 3 of [IMPLEMENTATION_PLAN.md](../../IMPLEMENTATION_PLAN.md) is complete on branch `phase-3/matlab-ir`.

## What Was Implemented

1. **Immutable IR & JSON Codec (`packages/matlab-ir`)**
   - [pyproject.toml](../../packages/matlab-ir/pyproject.toml) & [README.md](../../packages/matlab-ir/README.md): depends solely on workspace `matlab-antlr`.
   - [nodes.py](../../packages/matlab-ir/src/matlab_ir/nodes.py): frozen, slotted dataclasses (`Module`, `ClassDef`, `FunctionDef`, `Assign`, `IndexAccess`, `Call`, `AmbiguousAccess`, `MatrixLiteral`, `CellLiteral`, `BinaryOp`, `UnaryOp`, `ColonExpr`, `EndIndex`, `ForLoop`, `WhileLoop`, `IfStmt`, `SwitchStmt`, `TryStmt`, `AnonymousFunc`, `FuncHandle`, `FieldAccess`, `DynamicFieldAccess`, `SuperclassAccess`, etc.) with `SourceSpan`.
   - [serde.py](../../packages/matlab-ir/src/matlab_ir/serde.py): lossless `$type`-tagged JSON round-trip (`ir_to_json` / `ir_from_json` / `module_from_json`).

2. **Parse-Tree Lowering (`ParseTreeToIR`)**
   - [lowering.py](../../packages/matlab-ir/src/matlab_ir/lowering.py): ANTLR4 `MatlabParserVisitor` constructing raw IR, lifting unclosed sibling functions out of outer functions, unescaping MATLAB char/string literals, unwrapping multi-target assignments, and emitting `AmbiguousAccess` for `a(i)`.

3. **Symbol Resolution Pass**
   - [symbol_table.py](../../packages/matlab-ir/src/matlab_ir/symbol_table.py): scans MATLAB directory trees (`+packages`, `@classes` with superclass chains/methods/static methods/properties, `private/`, top-level `.m` functions) alongside a built-in catalog.
   - [resolve.py](../../packages/matlab-ir/src/matlab_ir/resolve.py): rewrites every `AmbiguousAccess` into `Call(resolution=...)` or `IndexAccess` based on MATLAB lexical scope, LHS assignment rules, function-handle variables, builtins, and workspace symbols.

4. **Semantics Tagging Pass & Pipeline**
   - [semantics.py](../../packages/matlab-ir/src/matlab_ir/semantics.py): flow-sensitive mutated-parameter analysis (`mutated_params` for Copy-on-Write guards, handling direct writes and local aliases), nested dimension-aware `EndIndex(dim, total_dims)` / `IndexAccess.uses_end` tagging, and scope-isolated `uses_nargout` / `uses_nargin` / `uses_varargin` / `uses_varargout` flags.
   - [pipeline.py](../../packages/matlab-ir/src/matlab_ir/pipeline.py): end-to-end `lower_source` / `lower_file` helpers.

5. **Tests**
   - [test_lowering.py](../../packages/matlab-ir/tests/test_lowering.py), [test_resolve.py](../../packages/matlab-ir/tests/test_resolve.py), [test_semantics.py](../../packages/matlab-ir/tests/test_semantics.py), and [test_roundtrip.py](../../packages/matlab-ir/tests/test_roundtrip.py).

## Verification Results

- `uv run pytest packages/matlab-ir -v` — **13 passed in 12.24s** (including exact IR -> JSON -> IR round-trip with zero unresolved `AmbiguousAccess` across all `@chebtech/*.m`, `@chebtech2/*.m`, and core `@chebfun` files, plus `a(i)` disambiguation, `nargout`/`varargin`, `end` dimension tagging, and CoW mutated-param tests on real Chebfun files).
- `uv run ruff check packages/` — all checks passed.
- `uv run mypy packages/matlab-ir` / `packages/matlab-antlr` / `packages/matlab-oracle` — strict mode passed with 0 issues across all 3 packages.
- `uv build --package matlab-ir` — cleanly built sdist and wheel.
