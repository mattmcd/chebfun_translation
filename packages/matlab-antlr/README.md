# matlab-antlr

Standalone ANTLR4 lexer and parser for modern MATLAB syntax.

## Generating the Parser

Requires Java 11+ (the build script downloads and caches `antlr-4.13.2-complete.jar` automatically if `ANTLR4_JAR` is not set):

```bash
uv run python packages/matlab-antlr/scripts/generate_parser.py
```

## Usage

```python
from matlab_antlr import parse_file, parse_source

result = parse_source("function y = f(x)\n    y = sin(x)' + 1;\nend\n")
assert result.ok
```
