"""Stateful Python base class for the ANTLR4-generated ``MatlabLexer``."""

from __future__ import annotations

import sys
from typing import Any, TextIO

from antlr4 import InputStream, Lexer
from antlr4.Token import Token

_ORD_SPACE = ord(" ")
_ORD_TAB = ord("\t")
_ORD_CR = ord("\r")
_ORD_LF = ord("\n")
_ORD_EQ = ord("=")
_ORD_DOT = ord(".")
_ORD_STAR = ord("*")
_ORD_SLASH = ord("/")
_ORD_BSLASH = ord("\\")
_ORD_CARET = ord("^")
_ORD_SQUOTE = ord("'")
_ORD_SEMI = ord(";")
_ORD_COMMA = ord(",")
_ORD_PERCENT = ord("%")
_ORD_LPAREN = ord("(")
_ORD_RPAREN = ord(")")
_ORD_LBRACK = ord("[")
_ORD_RBRACK = ord("]")
_ORD_LBRACE = ord("{")
_ORD_RBRACE = ord("}")
_ORD_TILDE = ord("~")
_ORD_LT = ord("<")
_ORD_GT = ord(">")
_ORD_AMP = ord("&")
_ORD_PIPE = ord("|")
_ORD_PLUS = ord("+")
_ORD_MINUS = ord("-")
_ORD_COLON = ord(":")


class MatlabLexerBase(Lexer):  # type: ignore[misc]
    """Base lexer implementing MATLAB context-sensitive lexical rules.

    Handles:
    - Transpose (``'``) vs. char-vector (``'...'``) disambiguation.
    - Bracket-aware space separation inside ``[...]`` and ``{...}``.
    - Numeric literal ``1.`` vs. dot-operator (``1./x``, ``1.^2``, ``1.'``) lookahead.
    - Statement-start command syntax detection (``hold on``, ``warning off``, etc.).
    """

    def __init__(self, input: InputStream | None = None, output: TextIO = sys.stdout) -> None:
        super().__init__(input, output)
        self._delim_stack: list[str] = []
        self._last_sig_type: int = -1
        self._ws_since_last: bool = True
        self._stmt_start: bool = True
        self._expr_end_types: frozenset[int] = frozenset(
            {
                self._tok("ID"),
                self._tok("NUMBER"),
                self._tok("RPAREN"),
                self._tok("RBRACK"),
                self._tok("RBRACE"),
                self._tok("TRANSPOSE"),
                self._tok("NCTRANSPOSE"),
                self._tok("CHAR_VECTOR"),
                self._tok("STRING_LITERAL"),
                self._tok("END_INDEX"),
                self._tok("PROPERTIES"),
                self._tok("METHODS"),
                self._tok("EVENTS"),
                self._tok("ENUMERATION"),
                self._tok("ARGUMENTS"),
            }
        )
        self._stmt_start_types: frozenset[int] = frozenset(
            {
                self._tok("NEWLINE"),
                self._tok("SEMI"),
                self._tok("COMMA"),
                self._tok("ELSE"),
                self._tok("TRY"),
                self._tok("OTHERWISE"),
            }
        )
        self._lparen_types: frozenset[int] = frozenset(
            {self._tok("LPAREN"), self._tok("MAT_LPAREN")}
        )
        self._lbrace_types: frozenset[int] = frozenset(
            {self._tok("LBRACE"), self._tok("MAT_LBRACE")}
        )
        self._lbrack_type: int = self._tok("LBRACK")
        self._rparen_type: int = self._tok("RPAREN")
        self._rbrack_type: int = self._tok("RBRACK")
        self._rbrace_type: int = self._tok("RBRACE")

    def _tok(self, name: str) -> int:
        return int(getattr(self, name, -2))

    def _in_matrix(self) -> bool:
        return bool(self._delim_stack) and self._delim_stack[-1] in ("[", "{")

    def _in_index(self) -> bool:
        return "(" in self._delim_stack or "{" in self._delim_stack

    def _can_transpose(self) -> bool:
        if self._last_sig_type not in self._expr_end_types:
            return False
        # Whitespace before ' starts a char vector inside matrices/cells or command syntax.
        return not self._ws_since_last

    def _is_matrix_unary_op(self) -> bool:
        """True when ``+`` or ``-`` inside ``[...]``/``{...}`` starts a new element."""
        if not self._in_matrix():
            return False
        if self._last_sig_type not in self._expr_end_types:
            return False
        if not self._ws_since_last:
            return False
        # LA(1) is the '+'/'-' being matched; LA(2) is the character immediately after it.
        nxt = self._input.LA(2)
        if nxt in (-1, _ORD_SPACE, _ORD_TAB, _ORD_CR, _ORD_LF, _ORD_EQ):
            return False
        if (
            nxt == _ORD_DOT
            and self._input.LA(3) == _ORD_DOT
            and self._input.LA(4) == _ORD_DOT
        ):
            return False
        return True

    def _is_matrix_space_delim(self) -> bool:
        """True when ``(``, ``{``, or ``@`` inside ``[...]``/``{...}`` starts a new element."""
        return (
            self._in_matrix()
            and self._last_sig_type in self._expr_end_types
            and self._ws_since_last
        )

    def _next_not_dot_op(self) -> bool:
        """Prevent ``1.`` from consuming the ``.`` in ``1./x``, ``1.^2``, ``1.*x``, ``1.'``."""
        nxt = self._input.LA(1)
        return nxt not in (_ORD_STAR, _ORD_SLASH, _ORD_BSLASH, _ORD_CARET, _ORD_SQUOTE)

    def _looks_like_command_args(self) -> bool:
        """True when an identifier at statement start is followed by command arguments."""
        if not self._stmt_start or self._delim_stack:
            return False

        k = 1
        c = self._input.LA(k)
        if c not in (_ORD_SPACE, _ORD_TAB):
            return False
        while c in (_ORD_SPACE, _ORD_TAB):
            k += 1
            c = self._input.LA(k)

        if c in (-1, _ORD_CR, _ORD_LF, _ORD_SEMI, _ORD_COMMA, _ORD_PERCENT):
            return False
        if c in (
            _ORD_LPAREN,
            _ORD_LBRACK,
            _ORD_LBRACE,
            _ORD_RPAREN,
            _ORD_RBRACK,
            _ORD_RBRACE,
            _ORD_EQ,
        ):
            return False

        c2 = self._input.LA(k + 1)
        c3 = self._input.LA(k + 2)

        if c == _ORD_DOT and c2 == _ORD_DOT and c3 == _ORD_DOT:
            return False
        if c == _ORD_DOT and c2 in (_ORD_STAR, _ORD_SLASH, _ORD_BSLASH, _ORD_CARET, _ORD_SQUOTE):
            return False
        if c in (_ORD_EQ, _ORD_TILDE, _ORD_LT, _ORD_GT) and c2 == _ORD_EQ:
            return False
        if (c == _ORD_AMP and c2 == _ORD_AMP) or (c == _ORD_PIPE and c2 == _ORD_PIPE):
            return False

        if c in (
            _ORD_PLUS,
            _ORD_MINUS,
            _ORD_STAR,
            _ORD_SLASH,
            _ORD_BSLASH,
            _ORD_CARET,
            _ORD_LT,
            _ORD_GT,
            _ORD_AMP,
            _ORD_PIPE,
            _ORD_COLON,
        ):
            if c2 in (-1, _ORD_SPACE, _ORD_TAB, _ORD_CR, _ORD_LF):
                return False

        return True

    def _mark_ws(self) -> None:
        self._ws_since_last = True

    def emitToken(self, token: Any) -> None:
        super().emitToken(token)
        if token.channel == Token.DEFAULT_CHANNEL:
            ttype = int(token.type)
            self._last_sig_type = ttype
            self._ws_since_last = False
            if ttype in self._lparen_types:
                self._delim_stack.append("(")
            elif ttype == self._lbrack_type:
                self._delim_stack.append("[")
            elif ttype in self._lbrace_types:
                self._delim_stack.append("{")
            elif ttype == self._rparen_type:
                if self._delim_stack and self._delim_stack[-1] == "(":
                    self._delim_stack.pop()
            elif ttype == self._rbrack_type:
                if self._delim_stack and self._delim_stack[-1] == "[":
                    self._delim_stack.pop()
            elif ttype == self._rbrace_type:
                if self._delim_stack and self._delim_stack[-1] == "{":
                    self._delim_stack.pop()

            self._stmt_start = (not self._delim_stack) and (ttype in self._stmt_start_types)
