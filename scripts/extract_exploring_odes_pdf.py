#!/usr/bin/env python3
"""Extract MATLAB/Chebfun code snippets from *Exploring ODEs* PDF via Poppler XML.

Uses ``pdftohtml -xml -i -stdout`` (no image files created) to read the exact
Computer Modern Typewriter font blocks (``CMTT10`` for Chapters 1-22 & Appendix A;
``CMTT9`` for Appendix B's 100 examples) and chains incremental chapter blocks
into self-contained runnable MATLAB snippets.

By default, writes to the gitignored local cache
``targets/chebfun/tests/exploring_odes/.book_corpus_local.json`` so copyrighted
textbook text is never committed to git.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

# 1-indexed PDF page starts for *Exploring ODEs* (SIAM 2018 PDF, 343 pages)
CHAPTER_STARTS: tuple[tuple[int, int, str], ...] = (
    (9, 1, "Ch 01: Introduction"),
    (19, 2, "Ch 02: First-order scalar linear ODEs"),
    (33, 3, "Ch 03: First-order scalar nonlinear ODEs"),
    (47, 4, "Ch 04: Second-order ODEs and damped oscillations"),
    (59, 5, "Ch 05: Boundary-value problems"),
    (71, 6, "Ch 06: Eigenvalues of linear BVPs"),
    (85, 7, "Ch 07: Variable coefficients and adjoints"),
    (99, 8, "Ch 08: Resonance"),
    (111, 9, "Ch 09: Second-order equations in the phase plane"),
    (123, 10, "Ch 10: Systems of equations"),
    (137, 11, "Ch 11: The fundamental existence theorem"),
    (149, 12, "Ch 12: Random functions and random ODEs"),
    (163, 13, "Ch 13: Chaos"),
    (179, 14, "Ch 14: Linear systems and linearization"),
    (193, 15, "Ch 15: Stable and unstable fixed points"),
    (203, 16, "Ch 16: Multiple solutions of nonlinear BVPs"),
    (217, 17, "Ch 17: Bifurcation"),
    (233, 18, "Ch 18: Continuation and path-following"),
    (245, 19, "Ch 19: Periodic ODEs"),
    (261, 20, "Ch 20: Boundary and interior layers"),
    (275, 21, "Ch 21: Into the complex plane"),
    (289, 22, "Ch 22: Time-dependent PDEs"),
    (305, 23, "App A: Chebfun and its ODE algorithms"),
    (317, 24, "App B: 100 more examples"),
    (337, 99, "Index"),
)

_MATLAB_KEYWORDS: frozenset[str] = frozenset(
    {
        "for",
        "end",
        "if",
        "else",
        "elseif",
        "while",
        "switch",
        "case",
        "otherwise",
        "function",
        "return",
        "break",
        "continue",
        "try",
        "catch",
        "true",
        "false",
        "on",
        "off",
        "all",
        "in",
    }
)

_MATLAB_BUILTINS: frozenset[str] = frozenset(
    {
        "chebop",
        "chebfun",
        "chebmatrix",
        "chebpref",
        "chebfunpref",
        "cheboppref",
        "randnfun",
        "spin",
        "spinop",
        "spin2",
        "spin3",
        "spinpref",
        "followpath",
        "sin",
        "cos",
        "tan",
        "sec",
        "csc",
        "cot",
        "asin",
        "acos",
        "atan",
        "atan2",
        "sinh",
        "cosh",
        "tanh",
        "exp",
        "log",
        "log10",
        "log2",
        "sqrt",
        "abs",
        "sign",
        "round",
        "floor",
        "ceil",
        "fix",
        "mod",
        "rem",
        "real",
        "imag",
        "conj",
        "angle",
        "heaviside",
        "dirac",
        "erf",
        "erfc",
        "gamma",
        "gammaln",
        "besselj",
        "bessely",
        "besseli",
        "besselk",
        "airy",
        "diff",
        "cumsum",
        "sum",
        "mean",
        "norm",
        "roots",
        "min",
        "max",
        "minandmax",
        "eigs",
        "eig",
        "expm",
        "svd",
        "svds",
        "qr",
        "null",
        "feval",
        "solvebvp",
        "solveivp",
        "ode45",
        "ode113",
        "ode15s",
        "ode23",
        "odeset",
        "deval",
        "plot",
        "plot3",
        "arrowplot",
        "quiver",
        "semilogy",
        "semilogx",
        "loglog",
        "subplot",
        "figure",
        "clf",
        "hold",
        "grid",
        "axis",
        "xlim",
        "ylim",
        "zlim",
        "title",
        "xlabel",
        "ylabel",
        "zlabel",
        "legend",
        "view",
        "contour",
        "surf",
        "mesh",
        "waterfall",
        "comet",
        "fill",
        "text",
        "shg",
        "drawnow",
        "pause",
        "disp",
        "fprintf",
        "sprintf",
        "num2str",
        "format",
        "length",
        "size",
        "numel",
        "linspace",
        "logspace",
        "zeros",
        "ones",
        "eye",
        "diag",
        "flipud",
        "fliplr",
        "sort",
        "find",
        "rng",
        "rand",
        "randn",
        "pi",
        "inf",
        "Inf",
        "nan",
        "NaN",
        "eps",
        "i",
        "j",
        "ans",
        "clear",
        "clearvars",
        "close",
        "tic",
        "toc",
        "domain",
        "jump",
        "delta",
        "ultraS",
        "chebcolloc2",
        "chebcolloc1",
        "trigcolloc",
        "trigspec",
        "chebpts",
        "legpts",
        "chebcoeffs",
        "trigcoeffs",
        "plotcoeffs",
        "aaa",
        "minimax",
        "padeapprox",
        "splitting",
        "trig",
        "periodic",
        "vectorize",
        "poly",
        "conv",
        "fred",
        "volt",
        "bary",
        "kron",
        "repmat",
        "reshape",
        "polyval",
        "polyfit",
        "interp1",
        "complex",
        "isfinite",
        "isnan",
        "isinf",
        "isempty",
        "deal",
        "cell",
        "struct",
        "warning",
        "error",
        "dbstop",
    }
)


@dataclass(frozen=True, slots=True)
class ExtractedSnippet:
    snippet_id: str
    chapter_num: int
    chapter_name: str
    page_start: int
    page_end: int
    tier: str  # tier1_core | tier2_randnfun | tier2_plot3 | tier3_*
    matlab_code: str
    raw_block_count: int
    has_plot: bool
    features: tuple[str, ...]


def _chapter_for_page(pnum: int) -> tuple[int, str]:
    cur_num, cur_name = 0, "Front matter"
    for start_p, ch_num, name in CHAPTER_STARTS:
        if pnum >= start_p:
            cur_num, cur_name = ch_num, name
    return cur_num, cur_name


def _normalize_matlab_line(line: str) -> str:
    """Clean minor PDF typography artifacts while preserving exact MATLAB syntax."""
    s = (
        line.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u2212", "-")
        .replace("\u2013", "-")
        .replace("\xa0", " ")
    )
    return s.rstrip()


def _looks_like_non_matlab_line(s: str) -> bool:
    st = s.strip()
    if not st:
        return True
    if st.startswith(("www.", "http://", "https://", "chebfun.org")):
        return True
    # Pure numeric output echoed from MATLAB command window (including concatenated columns)
    if re.fullmatch(
        r"[-+]?\d+(\.\d+)?([eE][-+]?\d+)?(\s*[-+]?\d*\.\d+([eE][-+]?\d+)?|\s+[-+]?\d+)*", st
    ):
        return True
    # Echoed MATLAB output headers: "ans =", "period =", "pol =", "Ibifurc ="
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*\s*=", st):
        return True
    # Echoed complex/numeric MATLAB output lines: "ans = 0.5403 + 0.8415i", "A = -111.2836"
    if re.fullmatch(
        r"(?:ans\s*=\s*)?[-+]?\d+\.\d+([eE][-+]?\d+)?(?:\s*[+-]\s*\d+\.\d+([eE][-+]?\d+)?i)?",
        st,
    ):
        return True
    if re.fullmatch(
        r"[A-Za-z_][A-Za-z0-9_]*\s*=\s*[-+]?\d+\.\d+([eE][-+]?\d+)?\s*[+-]\s*\d+\.\d+([eE][-+]?\d+)?i",
        st,
    ):
        return True
    # Bare single word that's not a standalone MATLAB command
    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*\.?", st) and st not in {
        "end",
        "else",
        "clf",
        "shg",
        "tic",
        "toc",
        "clear",
    }:
        return True
    return False


def _control_depth_delta(line: str) -> int:
    """Approximate MATLAB block nesting delta (for/if/while/switch vs end)."""
    # Strip comments & strings
    clean = re.sub(r"%.*$", "", line)
    clean = re.sub(r"'[^']*'", "''", clean)
    opens = len(re.findall(r"\b(for|if|while|switch|try|function)\b", clean))
    # Exclude 'end' inside indexing like x(end) or y(1:end)
    no_idx_end = re.sub(r"\([^)]*\)", "()", clean)
    closes = len(re.findall(r"\bend\b", no_idx_end))
    return opens - closes


def _strip_strings_and_comments(code: str) -> str:
    lines = []
    for ln in code.splitlines():
        ln = re.sub(r"%.*$", "", ln)
        ln = re.sub(r"'[^']*'", "''", ln)
        lines.append(ln)
    return "\n".join(lines)


def _find_defined_vars(code: str) -> set[str]:
    clean = _strip_strings_and_comments(code)
    defs: set[str] = set()
    # Simple assignments: var = ..., [a, b] = ..., for var = ...
    for m in re.finditer(r"(?<![.<>=~!])([A-Za-z][A-Za-z0-9_]*)\s*=(?!=)", clean):
        defs.add(m.group(1))
    for m in re.finditer(r"\[([A-Za-z0-9_,\s]+)\]\s*=(?!=)", clean):
        for v in re.findall(r"[A-Za-z][A-Za-z0-9_]*", m.group(1)):
            defs.add(v)
    for m in re.finditer(r"\bfor\s+([A-Za-z][A-Za-z0-9_]*)\s*=", clean):
        defs.add(m.group(1))
    return defs


def _find_free_vars(code: str) -> set[str]:
    """Find top-level identifiers used before assignment in *code*."""
    clean = _strip_strings_and_comments(code)
    # Remove anonymous function parameter lists & their bodies conservatively
    # Track bound params from @(t,y) etc.
    bound: set[str] = set()
    for m in re.finditer(r"@\s*\(([^)]*)\)", clean):
        for p in re.findall(r"[A-Za-z][A-Za-z0-9_]*", m.group(1)):
            bound.add(p)

    defined: set[str] = set()
    free: set[str] = set()
    # Walk statement by statement (splitting on ; or newline)
    for stmt in re.split(r"[;\n]", clean):
        stmt = stmt.strip()
        if not stmt:
            continue
        # Check for field assignment: L.op = ... -> L is used!
        field_lhs = re.match(r"^([A-Za-z][A-Za-z0-9_]*)\.[A-Za-z0-9_.]+\s*=(?!=)(.*)$", stmt)
        if field_lhs:
            obj_name, rhs = field_lhs.group(1), field_lhs.group(2)
            if obj_name not in defined and obj_name not in _MATLAB_BUILTINS:
                free.add(obj_name)
            rhs_tokens = re.findall(r"(?<!\.)\b([A-Za-z][A-Za-z0-9_]*)\b", rhs)
            for tok in rhs_tokens:
                if (
                    tok not in defined
                    and tok not in bound
                    and tok not in _MATLAB_KEYWORDS
                    and tok not in _MATLAB_BUILTINS
                ):
                    free.add(tok)
            continue

        # Simple assignment: x = rhs or [a,b] = rhs
        assign = re.match(
            r"^(?:\[([A-Za-z0-9_,\s]+)\]|([A-Za-z][A-Za-z0-9_]*))\s*=(?!=)(.*)$", stmt
        )
        if assign:
            lhs_multi, lhs_single, rhs = assign.group(1), assign.group(2), assign.group(3)
            rhs_tokens = re.findall(r"(?<!\.)\b([A-Za-z][A-Za-z0-9_]*)\b", rhs)
            for tok in rhs_tokens:
                if (
                    tok not in defined
                    and tok not in bound
                    and tok not in _MATLAB_KEYWORDS
                    and tok not in _MATLAB_BUILTINS
                ):
                    free.add(tok)
            if lhs_single:
                defined.add(lhs_single)
            elif lhs_multi:
                for v in re.findall(r"[A-Za-z][A-Za-z0-9_]*", lhs_multi):
                    defined.add(v)
            continue

        for_m = re.match(r"^for\s+([A-Za-z][A-Za-z0-9_]*)\s*=(.*)$", stmt)
        if for_m:
            rhs_tokens = re.findall(r"(?<!\.)\b([A-Za-z][A-Za-z0-9_]*)\b", for_m.group(2))
            for tok in rhs_tokens:
                if (
                    tok not in defined
                    and tok not in bound
                    and tok not in _MATLAB_KEYWORDS
                    and tok not in _MATLAB_BUILTINS
                ):
                    free.add(tok)
            defined.add(for_m.group(1))
            continue

        # General expression statement (e.g. plot(y))
        tokens = re.findall(r"(?<!\.)\b([A-Za-z][A-Za-z0-9_]*)\b", stmt)
        for tok in tokens:
            if (
                tok not in defined
                and tok not in bound
                and tok not in _MATLAB_KEYWORDS
                and tok not in _MATLAB_BUILTINS
            ):
                free.add(tok)

    return free


def _classify_snippet(code: str, chapter_num: int) -> tuple[str, tuple[str, ...]]:
    clean = _strip_strings_and_comments(code)
    feats: list[str] = []
    for tok in (
        "chebop",
        "chebfun",
        "chebmatrix",
        "randnfun",
        "spin",
        "spinop",
        "spin2",
        "followpath",
        "plot3",
        "quiver",
        "arrowplot",
        "subplot",
        "eigs",
        "ode45",
        "ode113",
        "ode15s",
        "sign",
        "round",
        "heaviside",
        "splitting",
        "periodic",
        "trig",
        "complex",
    ):
        if re.search(rf"\b{tok}\b", clean):
            feats.append(tok)

    if re.search(r"\b(spin|spinop|spin2|spin3|spinpref)\b", clean) or chapter_num == 22:
        return "tier3_spin_pde", tuple(feats)
    if re.search(r"\bfollowpath\b", clean):
        return "tier3_followpath", tuple(feats)
    if re.search(r"\brandnfun\b", clean):
        return "tier2_randnfun", tuple(feats)
    if re.search(r"\bplot3\b", clean):
        return "tier2_plot3", tuple(feats)
    return "tier1_core", tuple(feats)


def _strip_plot_only_statements(code: str) -> str:
    """Remove pure plot commands and expensive sweep loops when reusing blocks as setup."""
    out: list[str] = []
    skip_loop_depth = 0
    for line in code.splitlines():
        st = line.strip()
        if skip_loop_depth > 0:
            skip_loop_depth = max(0, skip_loop_depth + _control_depth_delta(st))
            continue
        if re.match(r"^for\s+", st):
            skip_loop_depth = max(1, _control_depth_delta(st))
            continue
        if re.match(
            r"^(plot|plot3|arrowplot|quiver|semilogy|semilogx|loglog|subplot|figure|"
            r"hold|grid|axis|xlim|ylim|title|xlabel|ylabel|legend|shg|clf|view)\b",
            st,
        ):
            continue
        # Remove trailing ", plot(...)" or ", hold on" on assignment lines
        cleaned = re.sub(
            r"[,;]\s*(plot|plot3|arrowplot|quiver|semilogy|loglog|hold|grid|axis|shg)\b[^;]*$",
            ";",
            line,
        )
        out.append(cleaned)
    return "\n".join(out)


def _has_solve_or_output(code: str) -> bool:
    clean = _strip_strings_and_comments(code)
    return bool(
        re.search(
            r"\\|\b(plot|plot3|arrowplot|quiver|semilogy|loglog|eigs|solvebvp|solveivp|"
            r"ode45|ode113|ode15s|roots|sum|norm|min|max|feval|spin|followpath|disp|fprintf)\b",
            clean,
        )
    )


def _is_fresh_example_start(line: str) -> bool:
    st = line.strip()
    return bool(
        re.match(
            r"^(?:[A-Za-z]\w*\s*=\s*chebop\s*\(|clear\b|clf\b|rng\s*\(|"
            r"(?:d|dom)\s*=\s*\[|t12\s*=|S\s*=\s*spinop)",
            st,
        )
    )


def extract_from_xml(xml_text: str) -> list[ExtractedSnippet]:
    """Parse Poppler ``pdftohtml -xml`` output into grouped chapter & Appendix B snippets."""
    root = ET.fromstring(xml_text)
    font_families: dict[str, str] = {}

    # Collect raw display lines per page: (pnum, top, left, font_tag, text)
    chapter_raw_lines: dict[int, list[tuple[int, int, int, str]]] = {}
    app_b_raw_lines: list[tuple[int, int, int, str]] = []

    for page in root.findall("page"):
        pnum = int(page.attrib["number"])
        for fs in page.findall("fontspec"):
            font_families[fs.attrib["id"]] = fs.attrib["family"]

        ch_num, _ = _chapter_for_page(pnum)
        if ch_num == 0 or ch_num == 99:
            continue

        rows: list[tuple[int, int, str, str]] = []
        for t in page.findall("text"):
            fam = font_families.get(t.attrib["font"], "")
            txt = "".join(t.itertext())
            top = int(t.attrib["top"])
            left = int(t.attrib["left"])
            rows.append((top, left, fam, txt))

        rows.sort(key=lambda r: (r[0], r[1]))
        grouped: list[list[tuple[int, int, str, str]]] = []
        for r in rows:
            if grouped and abs(r[0] - grouped[-1][0][0]) <= 3:
                grouped[-1].append(r)
            else:
                grouped.append([r])

        for line in grouped:
            non_empty = [r for r in line if r[3].strip()]
            if not non_empty:
                continue

            if ch_num == 24:
                # Appendix B: CMTT9 code sits on the left beside right-side plot tick labels.
                tt9_spans = [r for r in non_empty if "CMTT9" in r[2] and r[1] >= 188]
                if tt9_spans:
                    tt9_text = _normalize_matlab_line("".join(r[3] for r in tt9_spans))
                    if not _looks_like_non_matlab_line(tt9_text):
                        app_b_raw_lines.append((pnum, tt9_spans[0][0], tt9_spans[0][1], tt9_text))
            else:
                # Chapters 1-22 & App A: CMTT10 display blocks starting at x>=190
                # Ignore Helvetica plot axis ticks on the same y row if any
                non_tick = [r for r in non_empty if "Helvetica" not in r[2]]
                non_tick_fams = {r[2] for r in non_tick}
                if (
                    non_tick
                    and all("CMTT10" in f for f in non_tick_fams)
                    and non_tick[0][1] >= 188
                ):
                    tt10_text = _normalize_matlab_line("".join(r[3] for r in non_tick))
                    if not _looks_like_non_matlab_line(tt10_text):
                        chapter_raw_lines.setdefault(ch_num, []).append(
                            (pnum, non_tick[0][0], non_tick[0][1], tt10_text)
                        )

    snippets: list[ExtractedSnippet] = []

    # 1. Group Chapters 1-22 & Appendix A
    for ch_num in sorted(chapter_raw_lines):
        _, ch_name = next((c, n) for _, c, n in CHAPTER_STARTS if c == ch_num)
        lines = chapter_raw_lines[ch_num]

        # Step 1a: Split into contiguous visual blocks (handling inline fresh starts at depth 0)
        raw_blocks: list[list[tuple[int, int, int, str]]] = []
        depth = 0
        for item in lines:
            pnum, top, left, txt = item
            start_new = False
            if not raw_blocks:
                start_new = True
            else:
                prev_p, prev_top, _, prev_txt = raw_blocks[-1][-1]
                # Same page & close y -> same block unless depth==0 & fresh example after output
                if pnum != prev_p:
                    start_new = depth <= 0 and not prev_txt.rstrip().endswith("...")
                elif top - prev_top > 26:
                    start_new = depth <= 0 and not prev_txt.rstrip().endswith("...")
                elif (
                    depth <= 0
                    and _is_fresh_example_start(txt)
                    and _has_solve_or_output("\n".join(x[3] for x in raw_blocks[-1]))
                ):
                    start_new = True
            if start_new:
                raw_blocks.append([item])
                depth = max(0, _control_depth_delta(txt))
            else:
                raw_blocks[-1].append(item)
                depth = max(0, depth + _control_depth_delta(txt))

        # Step 1b: Chain setup-only blocks forward & attach minimal prior context for free vars
        merged_examples: list[tuple[int, int, str, int]] = []  # (p_start, p_end, code, n_blocks)
        pending_setup: list[tuple[int, int, str]] = []
        recent_history: list[tuple[set[str], str]] = []  # (defined_vars, cleaned_setup_code)

        for blk in raw_blocks:
            p_start = blk[0][0]
            p_end = blk[-1][0]
            blk_code = "\n".join(x[3] for x in blk)

            if not _has_solve_or_output(blk_code):
                # Pure setup block (e.g. "L = chebop(0,3);" or "t = chebfun('t',[-2,24]);")
                pending_setup.append((p_start, p_end, blk_code))
                continue

            # Combine any pending setup blocks with this runnable block
            parts = [s[2] for s in pending_setup] + [blk_code]
            combined_start = pending_setup[0][0] if pending_setup else p_start
            n_blks = len(pending_setup) + 1
            pending_setup = []
            combined = "\n".join(parts)

            # Resolve any free variables from recent examples in the same chapter
            free = _find_free_vars(combined)
            if free and recent_history:
                prepends: list[str] = []
                remaining = set(free)
                for def_vars, hist_code in reversed(recent_history[-4:]):
                    if remaining & def_vars:
                        prepends.append(hist_code)
                        remaining -= def_vars
                        remaining |= _find_free_vars(hist_code)
                        remaining -= def_vars
                    if not remaining:
                        break
                if prepends:
                    prepends.reverse()
                    combined = "\n".join(prepends) + "\n" + combined

            merged_examples.append((combined_start, p_end, combined, n_blks))
            setup_clean = _strip_plot_only_statements(combined)
            recent_history.append((_find_defined_vars(setup_clean), setup_clean))

        for idx, (p_start, p_end, code, n_blks) in enumerate(merged_examples, start=1):
            tier, feats = _classify_snippet(code, ch_num)
            has_plot = bool(
                re.search(
                    r"\b(plot|plot3|arrowplot|quiver|semilogy|semilogx|loglog|contour|surf|waterfall)\b",
                    _strip_strings_and_comments(code),
                )
            )
            prefix = f"ch{ch_num:02d}" if ch_num <= 22 else "appA"
            snippets.append(
                ExtractedSnippet(
                    snippet_id=f"{prefix}_{idx:02d}",
                    chapter_num=ch_num,
                    chapter_name=ch_name,
                    page_start=p_start,
                    page_end=p_end,
                    tier=tier,
                    matlab_code=code,
                    raw_block_count=n_blks,
                    has_plot=has_plot,
                    features=feats,
                )
            )

    # 2. Group Appendix B (100 self-contained examples in CMTT9)
    app_b_blocks: list[list[tuple[int, int, int, str]]] = []
    depth = 0
    for item in app_b_raw_lines:
        pnum, top, left, txt = item
        start_new = False
        if not app_b_blocks:
            start_new = True
        else:
            prev_p, prev_top, _, prev_txt = app_b_blocks[-1][-1]
            if pnum != prev_p:
                start_new = depth <= 0 and not prev_txt.rstrip().endswith("...")
            elif top - prev_top > 30:
                start_new = depth <= 0 and not prev_txt.rstrip().endswith("...")
        if start_new:
            app_b_blocks.append([item])
            depth = max(0, _control_depth_delta(txt))
        else:
            app_b_blocks[-1].append(item)
            depth = max(0, depth + _control_depth_delta(txt))

    for idx, blk in enumerate(app_b_blocks, start=1):
        code = "\n".join(x[3] for x in blk)
        tier, feats = _classify_snippet(code, 24)
        has_plot = bool(
            re.search(
                r"\b(plot|plot3|arrowplot|quiver|semilogy|semilogx|loglog|contour|surf|waterfall)\b",
                _strip_strings_and_comments(code),
            )
        )
        snippets.append(
            ExtractedSnippet(
                snippet_id=f"appB_{idx:03d}",
                chapter_num=24,
                chapter_name="App B: 100 more examples",
                page_start=blk[0][0],
                page_end=blk[-1][0],
                tier=tier,
                matlab_code=code,
                raw_block_count=1,
                has_plot=has_plot,
                features=feats,
            )
        )

    return snippets


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract MATLAB/Chebfun code snippets from Exploring ODEs PDF via Poppler XML"
    )
    src_grp = parser.add_mutually_exclusive_group(required=True)
    src_grp.add_argument("--pdf", type=Path, help="Path to Exploring ODEs.pdf")
    src_grp.add_argument("--xml", type=Path, help="Pre-extracted pdftohtml -xml -i file")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("targets/chebfun/tests/exploring_odes/.book_corpus_local.json"),
        help="Output JSON path (gitignored local cache by default)",
    )
    args = parser.parse_args()

    if args.xml is not None:
        xml_text = args.xml.read_text(encoding="utf-8")
    else:
        proc = subprocess.run(
            ["pdftohtml", "-xml", "-i", "-stdout", str(args.pdf)],
            capture_output=True,
            text=True,
            check=True,
        )
        xml_text = proc.stdout

    snippets = extract_from_xml(xml_text)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "source": str(args.pdf or args.xml),
        "snippet_count": len(snippets),
        "snippets": [asdict(s) for s in snippets],
    }
    args.out.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    by_tier = Counter(s.tier for s in snippets)
    by_ch = Counter((s.chapter_num, s.chapter_name) for s in snippets)
    print(f"Extracted {len(snippets)} runnable snippets -> {args.out}")
    print("By tier:", dict(sorted(by_tier.items())))
    for (_ch_num, ch_name), cnt in sorted(by_ch.items()):
        print(f"  {ch_name:50s}: {cnt:3d} snippets")


if __name__ == "__main__":
    main()
