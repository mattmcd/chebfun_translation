"""High-level Python interface to the ANTLR4 MATLAB lexer and parser."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from antlr4 import BailErrorStrategy, CommonTokenStream, InputStream, PredictionMode
from antlr4.error.ErrorListener import ErrorListener
from antlr4.error.Errors import ParseCancellationException
from antlr4.error.ErrorStrategy import DefaultErrorStrategy

from matlab_antlr.generated.MatlabLexer import MatlabLexer
from matlab_antlr.generated.MatlabParser import MatlabParser


@dataclass(frozen=True, slots=True)
class SyntaxErrorInfo:
    """Structured lexer or parser syntax error."""

    line: int
    column: int
    message: str
    offending_text: str = ""

    def format(self) -> str:
        if self.offending_text:
            return (
                f"line {self.line}:{self.column} (near {self.offending_text!r}): {self.message}"
            )
        return f"line {self.line}:{self.column}: {self.message}"


@dataclass(frozen=True, slots=True)
class ParseResult:
    """Result of parsing a MATLAB source string or file."""

    tree: Any
    parser: Any
    tokens: Any
    errors: tuple[SyntaxErrorInfo, ...]
    source_path: Path | None = None

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0

    def format_errors(self) -> str:
        prefix = f"{self.source_path}: " if self.source_path is not None else ""
        return "\n".join(f"{prefix}{err.format()}" for err in self.errors)


class _CollectingErrorListener(ErrorListener):  # type: ignore[misc]
    """ANTLR4 ErrorListener that collects structured SyntaxErrorInfo objects."""

    def __init__(self) -> None:
        super().__init__()
        self.errors: list[SyntaxErrorInfo] = []

    def syntaxError(
        self,
        recognizer: Any,
        offendingSymbol: Any,
        line: int,
        column: int,
        msg: str,
        e: Any,
    ) -> None:
        text = getattr(offendingSymbol, "text", "") or ""
        self.errors.append(
            SyntaxErrorInfo(
                line=int(line),
                column=int(column),
                message=str(msg),
                offending_text=str(text),
            )
        )


def parse_source(
    source: str,
    *,
    start_rule: str = "sourceFile",
    source_path: Path | None = None,
) -> ParseResult:
    """Parse MATLAB source text using two-stage SLL -> LL prediction."""
    input_stream = InputStream(source)
    lexer = MatlabLexer(input_stream)
    lexer_listener = _CollectingErrorListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lexer_listener)

    tokens = CommonTokenStream(lexer)
    parser = MatlabParser(tokens)
    rule_fn = getattr(parser, start_rule)

    # Fast Stage 1: SLL prediction with BailErrorStrategy.
    parser.removeErrorListeners()
    parser._interp.predictionMode = PredictionMode.SLL
    parser._errHandler = BailErrorStrategy()

    try:
        tree = rule_fn()
        if not lexer_listener.errors:
            return ParseResult(
                tree=tree,
                parser=parser,
                tokens=tokens,
                errors=(),
                source_path=source_path,
            )
    except ParseCancellationException:
        pass

    # Stage 2: Full LL prediction with diagnostic error collection.
    tokens.reset()
    parser.reset()
    parser_listener = _CollectingErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(parser_listener)
    parser._interp.predictionMode = PredictionMode.LL
    parser._errHandler = DefaultErrorStrategy()
    tree = rule_fn()

    all_errors = tuple(lexer_listener.errors + parser_listener.errors)
    return ParseResult(
        tree=tree,
        parser=parser,
        tokens=tokens,
        errors=all_errors,
        source_path=source_path,
    )


def parse_file(path: Path | str, *, encoding: str = "utf-8") -> ParseResult:
    """Read and parse a MATLAB ``.m`` file from disk."""
    file_path = Path(path)
    source = file_path.read_text(encoding=encoding)
    return parse_source(source, source_path=file_path)
