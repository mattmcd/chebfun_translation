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

The sections below are a slightly modified version of the original prompt given to Gemini 4 Neon within Google AI 
Pro, the output of which was used as the [IMPLEMENTATION_PLAN](IMPLEMENTATION_PLAN.md) to start work within 
JetBrains PyCharm using JetBrains Air. 

See [SUMMARY](SUMMARY.md) for an AI-generated overview of the project and links to the process summaries generated
as we went along, or try the live browser playground directly on GitHub Pages at
[mattmcd.github.io/chebfun_translation](https://mattmcd.github.io/chebfun_translation/) (powered by Pyodide WebAssembly;
no MATLAB install required).

Hopefully this will be useful to others in a couple of ways.  Firstly, as a way to [Explore ODEs](https://people.maths.ox.ac.uk/trefethen/Exploring.pdf) (pdf) within a browser without requiring a full 
MATLAB install.  Secondly, as an example of a general approach in using AI to translate a set of mathematical tools
between a source and target language.  In the author's humble opinion, and indeed large parts of career path, finding
the core math underlying a tool gives you a clearer understanding of what the tool does, and enables you to use it more
effectively as well as identify opportunities for to make use of the tool in more general contexts.

# MATLAB and Chebfun
There is an extensive body of 3rd party MATLAB code for scientific and numerical computation. It would be useful
to create a tool chain for translating this into other languages such as Python using NumPy, JAX,
PyTorch etc to enable use online in Pyodide or as part of an AI model. 

Taking as a concrete example Nick Trefethen's group Chebfun www.chebfun.org we have:

* A MATLAB codebase including tests at https://github.com/chebfun/chebfun
* Extensive documentation https://www.chebfun.org/docs/guide/
* A book by Nick Trefethen 'Exploring ODEs' https://people.maths.ox.ac.uk/trefethen/Exploring.pdf that makes use of the
  chebfun library and documents the algorithm development in Appendix A
* A partial ANTLR4 parser for MATLAB https://github.com/antlr/grammars-v4/tree/master/matlab although this lacks the
  class syntax used in the chebfun library
* A local install of MATLAB 2026a that can be used to run the MATLAB code and tests
* The MATLAB Engine https://pypi.org/project/matlabengine/ to call MATLAB from within Python although some wrapping of
  code on the Python side is required

## Initial Thoughts on an Implementation

Proposed implementation: ANTLR4 translation of the codebase and tests, using multiple target tree visitors to target
different languages and deployment environments

* create a monorepo for the reference MATLAB code and tests, ANTLR4 code, visitor code and tests
* Start by checking that the MATLAB tests all parse when called from MATLAB R2026a
* Create a translator to wrap the test code so that all tests pass when calling the MATLAB tests from Python using the
  MATLAB Engine
* Create an ANTLR4 lexer and parser for the MATLAB code, iterating until it is able to parse the full reference codebase
  and tests. This may be useful enough to separate out as a PyPi install in its own right.
* Create Python visitor using NumPy that translates the MATLAB code into an internal Python DSL to output a python
  version of the codebase. The translated tests need to run against this in Python.
* Extract an external DSL representing the MATLAB codebase concepts, perhaps along the lines of Disciplined Convex
  Programming https://dcp.stanford.edu/rules. Reviewing 'Exploring ODEs' and coming up with a more natural mathematical
  notation may be useful.
* Create other visitors for either the MATLAB code or external DSL produced in previous point, targeting different
  deployment environments such as Pyodide or JAX.

## Initial Prompt

Taking the role of an experienced Python developer review the plan above and offer guidance on the repo structure and
package management needed to start. Also provide guidance on the feasibility of the plan and the proposed steps,
identifying any potential issues. You should not need to review the linked websites at this point, but they can be used
in output assuming this is a pattern we would want to repeat for other MATLAB codebases. Produce output plan in a form
that can be cut and paste into a Markdown file for use by an implementation AI agent, probably Gemini 4 Neon, or
multiple smaller independent Markdown files for use with Gemini 4 Hydrogen.