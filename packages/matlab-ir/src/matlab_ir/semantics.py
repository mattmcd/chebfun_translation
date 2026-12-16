"""Semantics Tagging Pass for Copy-on-Write guards, ``end`` indexing, and ``nargout``."""

from __future__ import annotations

from dataclasses import dataclass, field, replace

from matlab_ir.nodes import (
    AmbiguousAccess,
    AnonymousFunc,
    ArgumentsBlock,
    Assign,
    Attribute,
    BinaryOp,
    Call,
    CellLiteral,
    ClassDef,
    ColonExpr,
    DynamicFieldAccess,
    EndIndex,
    EnumerationBlock,
    EnumMember,
    Expr,
    ExprStmt,
    FieldAccess,
    ForLoop,
    FunctionDef,
    Identifier,
    IfBranch,
    IfStmt,
    IndexAccess,
    MatrixLiteral,
    MethodBlock,
    Module,
    PropertyBlock,
    PropertyDecl,
    SpmdStmt,
    Stmt,
    SuperclassAccess,
    SwitchCase,
    SwitchStmt,
    TryStmt,
    UnaryOp,
    WhileLoop,
)


def _root_identifier(expr: Expr) -> str | None:
    cur: Expr = expr
    while True:
        if isinstance(cur, Identifier):
            return cur.name
        if isinstance(cur, (FieldAccess, DynamicFieldAccess, IndexAccess, AmbiguousAccess)):
            cur = cur.target
            continue
        return None


@dataclass
class _FunctionAnalysis:
    params: frozenset[str] = field(default_factory=frozenset)
    uses_nargout: bool = False
    uses_nargin: bool = False
    uses_varargin: bool = False
    uses_varargout: bool = False
    uses_end_index: bool = False
    mutated_params: set[str] = field(default_factory=set)
    # Flow-sensitive map: local variable -> set of input parameters it may currently alias
    param_aliases: dict[str, set[str]] = field(default_factory=dict)

    def snapshot_aliases(self) -> dict[str, set[str]]:
        return {k: set(v) for k, v in self.param_aliases.items()}

    def merge_aliases(self, other: dict[str, set[str]]) -> None:
        for k, vals in other.items():
            self.param_aliases.setdefault(k, set()).update(vals)

    def record_assign(self, stmt: Assign) -> None:
        # In-place mutations (`x(i) = v`, `f.coeffs = c`, `tmp(mask) = 0`)
        for target in stmt.targets:
            if isinstance(target, (IndexAccess, AmbiguousAccess, FieldAccess, DynamicFieldAccess)):
                root = _root_identifier(target)
                if root is not None:
                    if root in self.params:
                        self.mutated_params.add(root)
                    self.mutated_params.update(self.param_aliases.get(root, ()))

        # Update alias bindings for whole-variable reassignments
        if not stmt.is_multi and len(stmt.targets) == 1 and isinstance(stmt.targets[0], Identifier):
            lhs_name = stmt.targets[0].name
            if isinstance(stmt.value, Identifier):
                rhs_name = stmt.value.name
                aliased: set[str] = set(self.param_aliases.get(rhs_name, ()))
                if rhs_name in self.params:
                    aliased.add(rhs_name)
                if aliased:
                    self.param_aliases[lhs_name] = aliased
                else:
                    self.param_aliases.pop(lhs_name, None)
            else:
                # Rebinding to a fresh expression breaks any prior parameter alias.
                self.param_aliases.pop(lhs_name, None)
        else:
            for target in stmt.targets:
                if isinstance(target, Identifier):
                    self.param_aliases.pop(target.name, None)

    def ordered_mutated_params(self, in_args: tuple[str, ...]) -> tuple[str, ...]:
        return tuple(p for p in in_args if p != "~" and p in self.mutated_params)


def _body_always_exits(stmts: tuple[Stmt, ...]) -> bool:
    from matlab_ir.nodes import JumpStmt

    return bool(stmts) and isinstance(stmts[-1], JumpStmt)


class _SemanticsTagger:
    def __init__(self, *, is_handle_class: bool = False) -> None:
        self._is_handle_class = is_handle_class

    def tag_module(self, module: Module) -> Module:
        tagged_classes = tuple(self._tag_class(cls) for cls in module.classes)
        tagged_funcs = tuple(
            self._tag_function(fn, is_handle_method=self._is_handle_class)
            for fn in module.functions
        )
        script_analysis = _FunctionAnalysis()
        tagged_stmts = tuple(
            self._tag_stmt(stmt, script_analysis, dim_ctx=None) for stmt in module.statements
        )
        return replace(
            module,
            classes=tagged_classes,
            functions=tagged_funcs,
            statements=tagged_stmts,
        )

    def _tag_class(self, cls: ClassDef) -> ClassDef:
        is_handle = self._is_handle_class or ("handle" in cls.superclasses)
        dummy = _FunctionAnalysis()
        attrs = tuple(self._tag_attr(a, dummy) for a in cls.attributes)
        prop_blocks = tuple(self._tag_prop_block(pb, dummy) for pb in cls.property_blocks)
        method_blocks = tuple(
            MethodBlock(
                attributes=tuple(self._tag_attr(a, dummy) for a in mb.attributes),
                functions=tuple(
                    self._tag_function(fn, is_handle_method=is_handle) for fn in mb.functions
                ),
                signatures=mb.signatures,
                span=mb.span,
            )
            for mb in cls.method_blocks
        )
        enum_blocks = tuple(
            EnumerationBlock(
                attributes=tuple(self._tag_attr(a, dummy) for a in eb.attributes),
                members=tuple(
                    EnumMember(
                        name=m.name,
                        args=tuple(self._tag_expr(a, dummy, dim_ctx=None)[0] for a in m.args),
                        span=m.span,
                    )
                    for m in eb.members
                ),
                span=eb.span,
            )
            for eb in cls.enumeration_blocks
        )
        return replace(
            cls,
            attributes=attrs,
            property_blocks=prop_blocks,
            method_blocks=method_blocks,
            enumeration_blocks=enum_blocks,
        )

    def _tag_attr(self, attr: Attribute, analysis: _FunctionAnalysis) -> Attribute:
        if attr.value is None:
            return attr
        val, _ = self._tag_expr(attr.value, analysis, dim_ctx=None)
        return replace(attr, value=val)

    def _tag_prop_block(self, block: PropertyBlock, analysis: _FunctionAnalysis) -> PropertyBlock:
        return replace(
            block,
            attributes=tuple(self._tag_attr(a, analysis) for a in block.attributes),
            properties=tuple(self._tag_prop_decl(p, analysis) for p in block.properties),
        )

    def _tag_prop_decl(self, decl: PropertyDecl, analysis: _FunctionAnalysis) -> PropertyDecl:
        return replace(
            decl,
            dimensions=tuple(self._tag_expr(d, analysis, dim_ctx=None)[0] for d in decl.dimensions),
            validators=tuple(self._tag_expr(v, analysis, dim_ctx=None)[0] for v in decl.validators),
            default=(
                self._tag_expr(decl.default, analysis, dim_ctx=None)[0]
                if decl.default is not None
                else None
            ),
        )

    def _tag_function(
        self,
        fn: FunctionDef,
        *,
        is_handle_method: bool = False,
    ) -> FunctionDef:
        analysis = _FunctionAnalysis(
            params=frozenset(p for p in fn.in_args if p != "~"),
            uses_varargin=fn.uses_varargin or ("varargin" in fn.in_args),
            uses_varargout=fn.uses_varargout or ("varargout" in fn.out_args),
        )
        tagged_arg_blocks = tuple(
            ArgumentsBlock(
                attributes=tuple(self._tag_attr(a, analysis) for a in ab.attributes),
                declarations=tuple(self._tag_prop_decl(d, analysis) for d in ab.declarations),
                span=ab.span,
            )
            for ab in fn.arguments_blocks
        )
        tagged_body = tuple(self._tag_stmt(stmt, analysis, dim_ctx=None) for stmt in fn.body)
        # Nested functions are analyzed independently so nargout/end don't leak across scopes.
        tagged_nested = tuple(self._tag_function(nf) for nf in fn.nested_functions)

        mutated = analysis.ordered_mutated_params(fn.in_args)
        if is_handle_method and fn.in_args:
            receiver = fn.in_args[0]
            mutated = tuple(p for p in mutated if p != receiver)

        return replace(
            fn,
            arguments_blocks=tagged_arg_blocks,
            body=tagged_body,
            nested_functions=tagged_nested,
            uses_nargout=analysis.uses_nargout,
            uses_nargin=analysis.uses_nargin,
            uses_varargin=analysis.uses_varargin,
            uses_varargout=analysis.uses_varargout,
            mutated_params=mutated,
            uses_end_index=analysis.uses_end_index,
        )

    def _tag_stmt(
        self,
        stmt: Stmt,
        analysis: _FunctionAnalysis,
        *,
        dim_ctx: tuple[int, int] | None,
    ) -> Stmt:
        if isinstance(stmt, Assign):
            analysis.record_assign(stmt)
            tagged_targets = tuple(
                self._tag_expr(t, analysis, dim_ctx=dim_ctx)[0] for t in stmt.targets
            )
            tagged_value, _ = self._tag_expr(stmt.value, analysis, dim_ctx=dim_ctx)
            return replace(stmt, targets=tagged_targets, value=tagged_value)

        if isinstance(stmt, ExprStmt):
            tagged_expr, _ = self._tag_expr(stmt.expr, analysis, dim_ctx=dim_ctx)
            return replace(stmt, expr=tagged_expr)

        if isinstance(stmt, IfStmt):
            cond, _ = self._tag_expr(stmt.condition, analysis, dim_ctx=dim_ctx)
            entry_aliases = analysis.snapshot_aliases()
            merged_aliases: dict[str, set[str]] = {}

            analysis.param_aliases = {k: set(v) for k, v in entry_aliases.items()}
            then_body = tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.then_body)
            if not _body_always_exits(stmt.then_body):
                for k, v in analysis.param_aliases.items():
                    merged_aliases.setdefault(k, set()).update(v)

            elifs_list: list[IfBranch] = []
            for br in stmt.elseif_branches:
                analysis.param_aliases = {k: set(v) for k, v in entry_aliases.items()}
                br_cond, _ = self._tag_expr(br.condition, analysis, dim_ctx=dim_ctx)
                br_body = tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in br.body)
                if not _body_always_exits(br.body):
                    for k, v in analysis.param_aliases.items():
                        merged_aliases.setdefault(k, set()).update(v)
                elifs_list.append(IfBranch(condition=br_cond, body=br_body, span=br.span))

            analysis.param_aliases = {k: set(v) for k, v in entry_aliases.items()}
            else_body = tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.else_body)
            if not stmt.else_body:
                # No else branch -> fall-through preserves entry aliases
                for k, v in entry_aliases.items():
                    merged_aliases.setdefault(k, set()).update(v)
            elif not _body_always_exits(stmt.else_body):
                for k, v in analysis.param_aliases.items():
                    merged_aliases.setdefault(k, set()).update(v)

            analysis.param_aliases = merged_aliases
            return replace(
                stmt,
                condition=cond,
                then_body=then_body,
                elseif_branches=tuple(elifs_list),
                else_body=else_body,
            )

        if isinstance(stmt, SwitchStmt):
            expr, _ = self._tag_expr(stmt.expr, analysis, dim_ctx=dim_ctx)
            cases = tuple(
                SwitchCase(
                    expr=self._tag_expr(c.expr, analysis, dim_ctx=dim_ctx)[0],
                    body=tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in c.body),
                    span=c.span,
                )
                for c in stmt.cases
            )
            otherwise = tuple(
                self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.otherwise_body
            )
            return replace(stmt, expr=expr, cases=cases, otherwise_body=otherwise)

        if isinstance(stmt, ForLoop):
            iterable, _ = self._tag_expr(stmt.iterable, analysis, dim_ctx=dim_ctx)
            body = tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.body)
            max_workers = (
                self._tag_expr(stmt.max_workers, analysis, dim_ctx=dim_ctx)[0]
                if stmt.max_workers is not None
                else None
            )
            return replace(stmt, iterable=iterable, body=body, max_workers=max_workers)

        if isinstance(stmt, WhileLoop):
            cond, _ = self._tag_expr(stmt.condition, analysis, dim_ctx=dim_ctx)
            body = tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.body)
            return replace(stmt, condition=cond, body=body)

        if isinstance(stmt, TryStmt):
            return replace(
                stmt,
                try_body=tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.try_body),
                catch_body=tuple(
                    self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.catch_body
                ),
            )

        if isinstance(stmt, SpmdStmt):
            return replace(
                stmt,
                args=tuple(self._tag_expr(a, analysis, dim_ctx=dim_ctx)[0] for a in stmt.args),
                body=tuple(self._tag_stmt(s, analysis, dim_ctx=dim_ctx) for s in stmt.body),
            )

        return stmt

    def _tag_expr(
        self,
        expr: Expr,
        analysis: _FunctionAnalysis,
        *,
        dim_ctx: tuple[int, int] | None,
    ) -> tuple[Expr, bool]:
        """Return ``(tagged_expr, contains_end_for_current_dim)``."""
        if isinstance(expr, Identifier):
            if expr.name == "nargout":
                analysis.uses_nargout = True
            elif expr.name == "nargin":
                analysis.uses_nargin = True
            elif expr.name == "varargin":
                analysis.uses_varargin = True
            elif expr.name == "varargout":
                analysis.uses_varargout = True
            return expr, False

        if isinstance(expr, EndIndex):
            analysis.uses_end_index = True
            if dim_ctx is not None:
                dim, total_dims = dim_ctx
                return replace(expr, dim=dim, total_dims=total_dims), True
            return expr, True

        if isinstance(expr, IndexAccess):
            tagged_target, target_has_end = self._tag_expr(expr.target, analysis, dim_ctx=dim_ctx)
            total_dims = len(expr.indices)
            tagged_indices: list[Expr] = []
            local_uses_end = False
            for idx_pos, idx_expr in enumerate(expr.indices):
                t_idx, has_end = self._tag_expr(
                    idx_expr, analysis, dim_ctx=(idx_pos, total_dims)
                )
                tagged_indices.append(t_idx)
                local_uses_end = local_uses_end or has_end
            # `end` inside this IndexAccess binds to this target, not an outer IndexAccess.
            return (
                replace(
                    expr,
                    target=tagged_target,
                    indices=tuple(tagged_indices),
                    uses_end=local_uses_end,
                ),
                target_has_end,
            )

        if isinstance(expr, Call):
            # Distinguish `nargout()` (caller output count) from `nargout('foo')` (introspection).
            if isinstance(expr.target, Identifier) and expr.target.name in ("nargout", "nargin"):
                if len(expr.args) == 0:
                    if expr.target.name == "nargout":
                        analysis.uses_nargout = True
                    else:
                        analysis.uses_nargin = True
                call_target: Expr = expr.target
                call_target_end = False
            else:
                call_target, call_target_end = self._tag_expr(
                    expr.target, analysis, dim_ctx=dim_ctx
                )

            tagged_args: list[Expr] = []
            any_end = call_target_end
            for arg in expr.args:
                t_arg, has_end = self._tag_expr(arg, analysis, dim_ctx=dim_ctx)
                tagged_args.append(t_arg)
                any_end = any_end or has_end
            return replace(expr, target=call_target, args=tuple(tagged_args)), any_end

        if isinstance(expr, AmbiguousAccess):
            amb_target, amb_target_end = self._tag_expr(expr.target, analysis, dim_ctx=dim_ctx)
            total_dims = len(expr.args)
            amb_args: list[Expr] = []
            for idx_pos, arg in enumerate(expr.args):
                t_arg, _ = self._tag_expr(arg, analysis, dim_ctx=(idx_pos, total_dims))
                amb_args.append(t_arg)
            return replace(expr, target=amb_target, args=tuple(amb_args)), amb_target_end

        if isinstance(expr, UnaryOp):
            operand, has_end = self._tag_expr(expr.operand, analysis, dim_ctx=dim_ctx)
            return replace(expr, operand=operand), has_end

        if isinstance(expr, BinaryOp):
            left, left_end = self._tag_expr(expr.left, analysis, dim_ctx=dim_ctx)
            right, right_end = self._tag_expr(expr.right, analysis, dim_ctx=dim_ctx)
            return replace(expr, left=left, right=right), (left_end or right_end)

        if isinstance(expr, ColonExpr):
            any_end = False
            start = expr.start
            if start is not None:
                start, e = self._tag_expr(start, analysis, dim_ctx=dim_ctx)
                any_end = any_end or e
            step = expr.step
            if step is not None:
                step, e = self._tag_expr(step, analysis, dim_ctx=dim_ctx)
                any_end = any_end or e
            stop = expr.stop
            if stop is not None:
                stop, e = self._tag_expr(stop, analysis, dim_ctx=dim_ctx)
                any_end = any_end or e
            return replace(expr, start=start, step=step, stop=stop), any_end

        if isinstance(expr, (MatrixLiteral, CellLiteral)):
            any_end = False
            new_rows: list[tuple[Expr, ...]] = []
            for row in expr.rows:
                new_row: list[Expr] = []
                for elem in row:
                    t_elem, e = self._tag_expr(elem, analysis, dim_ctx=dim_ctx)
                    new_row.append(t_elem)
                    any_end = any_end or e
                new_rows.append(tuple(new_row))
            return replace(expr, rows=tuple(new_rows)), any_end

        if isinstance(expr, AnonymousFunc):
            body, has_end = self._tag_expr(expr.body, analysis, dim_ctx=dim_ctx)
            return replace(expr, body=body), has_end

        if isinstance(expr, FieldAccess):
            target, has_end = self._tag_expr(expr.target, analysis, dim_ctx=dim_ctx)
            return replace(expr, target=target), has_end

        if isinstance(expr, DynamicFieldAccess):
            target, t_end = self._tag_expr(expr.target, analysis, dim_ctx=dim_ctx)
            field_expr, f_end = self._tag_expr(expr.field_expr, analysis, dim_ctx=dim_ctx)
            return replace(expr, target=target, field_expr=field_expr), (t_end or f_end)

        if isinstance(expr, SuperclassAccess):
            target, has_end = self._tag_expr(expr.target, analysis, dim_ctx=dim_ctx)
            return replace(expr, target=target), has_end

        return expr, False


def tag_semantics(module: Module, *, is_handle_class: bool = False) -> Module:
    """Run the Semantics Tagging Pass over *module* and return the annotated ``Module``."""
    return _SemanticsTagger(is_handle_class=is_handle_class).tag_module(module)
