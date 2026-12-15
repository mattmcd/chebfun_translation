# matlab-ir

Language-agnostic, immutable Python dataclass Intermediate Representation (IR) for MATLAB, lowered from `matlab-antlr` parse trees.

## Pipeline

1. **Parse (`matlab-antlr`)**: MATLAB source -> ANTLR4 parse tree
2. **Lower (`ParseTreeToIR`)**: Parse tree -> raw immutable IR (`AmbiguousAccess` for `a(i)`)
3. **Resolve (`resolve_symbols`)**: Inspects MATLAB directory trees (`+packages`, `@classes`, local functions, builtins) to disambiguate `a(i)` into `Call` or `IndexAccess`
4. **Tag (`tag_semantics`)**: Flags mutated array/object arguments (Copy-on-Write guards), dimension-aware `end` indexing, and `nargout`/`nargin`/`varargin`/`varargout` usage
5. **Serialize (`ir_to_json` / `ir_from_json`)**: Exact lossless IR <-> JSON round-trip
