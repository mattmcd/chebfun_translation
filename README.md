# AI, Math, and Code Translation Toolchains
This repo was prompted by a few thoughts in mid-December 2026 on how effective AI is at translating code between languages
by making use of a Domain-Specific Language (DSL) approach.  The author has had an interest in 
[ANTLR](https://www.antlr.org) for a while but never really had the excuse to use it in anger for a large scale project.  

As a concrete application, after taking
Nick Trefethen's course in Scientific Computing in for DPhil Students at Oxford around the turn of the century [spectral
methods](https://medium.com/@mathcube7/spectral-interpolation-in-python-edaca312acbe) and
[Chebfun](https://www.chebfun.org) have looked interesting.  As my programming these days is mainly
in Python this seemed like a good choice to try as a translation project.

From the [Chebfun website](https://www.chebfun.org):

> Chebfun is an open-source package for computing with functions to about 15-digit accuracy. Most Chebfun commands are
> overloads of familiar MATLAB commands — for example sum(f) computes an integral, roots(f) finds zeros, and u = L\f
> solves a differential equation.

NB: MATLAB is a registered trademark of MathWorks, Inc. Chebfun is copyright the University of Oxford and
distributed under the 3 clause BSD license.  This project is not associated with either entity, although the author
has worked for the first one and has a DPhil in Physics from the other.

The original prompt given to Gemini 4 Neon within Google AI Pro — whose output became
[IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) to start work within JetBrains PyCharm using JetBrains Air —
is preserved in [doc/INITIAL_PROMPT.md](doc/INITIAL_PROMPT.md).

See [SUMMARY.md](SUMMARY.md) for an AI-generated overview of the project and links to the process summaries generated
as we went along, or try the live browser playground directly on GitHub Pages at
[mattmcd.github.io/chebfun_translation](https://mattmcd.github.io/chebfun_translation/) (powered by Pyodide WebAssembly;
no MATLAB install required).

Hopefully this will be useful to others in a couple of ways.  Firstly, as a way to [Explore ODEs](https://people.maths.ox.ac.uk/trefethen/Exploring.pdf) (pdf) within a browser without requiring a full 
MATLAB install.  Secondly, as an example of a general approach in using AI to translate a set of mathematical tools
between a source and target language.  In the author's humble opinion, and indeed large parts of career path, finding
the core math underlying a tool gives you a clearer understanding of what the tool does, and enables you to use it more
effectively as well as identify opportunities for to make use of the tool in more general contexts.

## Tools Created

Rather than translating MATLAB files one-by-one with ad-hoc LLM prompting, this repository demonstrates the feasibility of
putting **intermediate DSL tools** at the center of an AI-assisted translation toolchain:

1. **An internal compiler DSL (`matlab-ir`)**: a custom ANTLR4 MATLAB parser (`matlab-antlr`) lowers source files into a
   frozen, typed intermediate representation with directory-aware symbol resolution (`@ClassName/`, `+packages`, `private/`).
   Because the grammar parses **100% of all 3,435 `.m` files** in `vendor/chebfun`, **77.7% of all code in this repo
   (~102K lines)** is mechanically generated with zero hand edits, and multiple target backends (NumPy OOP, pure-functional
   JAX, and browser Pyodide WASM) share the exact same front end.
2. **An external mathematical DSL (`chebfun-dsl`)**: a declarative Python and YAML specification for linear BVPs, nonlinear
   BVPs, and differential eigenvalue problems (inspired by Disciplined Convex Programming) that targets both NumPy/SciPy
   and `jax.jit` / `jax.grad` parameter sensitivities, as well as the browser playground's YAML mode.

### End-to-End Intermediate-DSL Translation Pipeline

```mermaid
flowchart LR
  SRC["MATLAB Source\nvendor/chebfun (3,435 .m files)"]
  ANTLR["matlab-antlr\nANTLR4 Lexer & Parser\n(100% parse rate)"]
  IR["matlab-ir\nTyped IR & Symbol Table\n(Internal Compiler DSL)"]
  BACK["matlab-backends\nNumPy OOP & JAX Visitors"]
  RT["matlab-runtime-numpy\nRuntime + Array API Kernels"]
  CHEB["targets/chebfun\n35 classes, 83 functions\n(77.7% generated)"]
  WASM["targets/pyodide & demo/\nBrowser Playground\n(lite < 600 KB + lazy full1d)"]
  DSL["chebfun-dsl\nDeclarative Math DSL\n(Python & YAML)"]
  JAX["JAX Backend\njax.jit + jax.grad"]
  ORACLE["matlab-oracle\nLive MATLAB R2026a Parity\n(100/100 Exploring ODEs)"]

  SRC --> ANTLR --> IR --> BACK
  BACK --> RT --> CHEB --> WASM
  BACK --> JAX
  DSL --> RT
  DSL --> JAX
  DSL --> WASM
  SRC -.-> ORACLE
  CHEB -.-> ORACLE
```

### Main Artefacts

| Artefact | Role | Highlights |
|---|---|---|
| [`packages/matlab-antlr`](packages/matlab-antlr) | MATLAB Lexer & Parser | Standalone ANTLR4 grammar with full `classdef` OOP, attributes, `@Superclass` dispatch, anonymous handles, and cell arrays (**3,435 / 3,435 Chebfun `.m` files parse cleanly**). |
| [`packages/matlab-ir`](packages/matlab-ir) | Internal Compiler DSL (Typed IR) | Frozen AST/IR nodes, MATLAB directory-tree symbol table (`@ClassName/`, `+pkg`, `private/`), `end`/`nargout`/copy-on-write lowering passes. |
| [`packages/matlab-backends`](packages/matlab-backends) | Multi-Target Code Generators | Manifest-driven `NumpyBackendVisitor` & `@ClassName` OOP emitter alongside pure-functional `JaxBackendVisitor`. |
| [`packages/matlab-runtime-numpy`](packages/matlab-runtime-numpy) | Runtime & Array-API Kernels | MATLAB 2D-minimum column-major array semantics, 250+ stdlib shims, and Python Array API 2023.12 spectral kernels (`chebpts_xp`, `vals2coeffs_xp`, `ultraspherical_bvp_solve_xp`). |
| [`packages/chebfun-dsl`](packages/chebfun-dsl) | External Mathematical DSL | Declarative Python & YAML DSL for linear/nonlinear BVPs and differential eigenvalue problems on NumPy and JAX (`jax.jit` + `jax.grad`). |
| [`packages/matlab-oracle`](packages/matlab-oracle) | Oracle Verification Harness | Live MATLAB R2026a Engine parity bridge (**100 / 100** *Exploring ODEs* Appendix B examples passing; **455 / 595** native Chebfun tests). |
| [`targets/chebfun`](targets/chebfun) | Translated 1D Chebfun Library | Mechanically translated 35 classes + 83 root functions (`@chebtech*`, `@trigtech`, `@singfun`, `@deltafun`, `@chebfun`, `@chebop`, `@ultraS`, `aaa`, etc.) behind a Pythonic facade. |
| [`targets/pyodide`](targets/pyodide) & [`demo/`](demo) | Browser WASM Playground | Live client-side compiler & playground hosted at [mattmcd.github.io/chebfun_translation](https://mattmcd.github.io/chebfun_translation/): compact `< 600 KB` `lite` HTML + lazy-loaded `chebfun_full1d.zip` overlay (16 interactive examples; **14 / 14** Appendix B WASM checks). |

### Live In-Browser Compilation Flow

The [online playground](https://mattmcd.github.io/chebfun_translation/) embeds the compiler toolchain itself inside Pyodide WebAssembly, so every snippet you edit is compiled live in your browser (and the generated Python & IR can be inspected directly):

```mermaid
flowchart LR
  IN["User Snippet\n(MATLAB or YAML Math DSL)"]
  COMP["ANTLR4 + Typed IR\nor chebfun-dsl\n(inside Pyodide WASM)"]
  PY["Generated Python & NumPy\n(Inspectable Live)"]
  OUT["Translated Chebfun Core\n+ Interactive Plotly Chart"]

  IN --> COMP --> PY --> OUT
```

## Origin & Initial Prompt

This repository started from a single architectural prompt outlining the ANTLR4, internal/external DSL, and MATLAB oracle strategy. The original prompt is archived in [doc/INITIAL_PROMPT.md](doc/INITIAL_PROMPT.md), which led to [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) and the full milestone history indexed in [SUMMARY.md](SUMMARY.md).