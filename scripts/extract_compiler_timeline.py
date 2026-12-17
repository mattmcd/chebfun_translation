#!/usr/bin/env python3
"""Extract a cross-session timeline of compiler/parser/codegen changes from Antigravity logs.

Scans local Antigravity conversation transcripts under ``~/.gemini/antigravity-cli/brain/``
(falling back gracefully if only a subset of conversations are readable), identifies edits
to ``packages/matlab-antlr``, ``packages/matlab-ir``, ``packages/matlab-backends`` (and
optionally ``packages/matlab-runtime-numpy``), links each edit to the preceding MATLAB
source files / test failures that prompted it, and annotates triggering ``vendor/chebfun``
files with their Chebfun git authors and line-range ``git blame`` attribution.

Usage:
    python scripts/extract_compiler_timeline.py
    python scripts/extract_compiler_timeline.py --include-runtime
    python scripts/extract_compiler_timeline.py --conversation-id <uuid>
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

DEFAULT_BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain"
REPO_ROOT = Path(__file__).resolve().parent.parent

EDIT_TOOLS = frozenset(
    {
        "edit_file",
        "write_file",
        "replace_file_content",
        "multi_replace_file_content",
        "write_to_file",
    }
)
READ_TOOLS = frozenset({"read_file", "view_file"})

SCOPE_PREFIXES: dict[str, tuple[str, ...]] = {
    "parser": ("packages/matlab-antlr/",),
    "ir": ("packages/matlab-ir/",),
    "codegen": ("packages/matlab-backends/",),
    "runtime": ("packages/matlab-runtime-numpy/",),
}

MATLAB_REF_RE = re.compile(
    r"(?:vendor/chebfun/)?"
    r"((?:@[A-Za-z_]\w*/[A-Za-z_]\w*\.m)|"
    r"(?:tests/[A-Za-z0-9_/@-]+/[A-Za-z0-9_]+\.m)|"
    r"(?:\+[A-Za-z_]\w*/[A-Za-z0-9_/@-]+\.m))"
)
TRANSLATED_SRC_RE = re.compile(
    r"targets/chebfun/src/chebfun_target/translated/([A-Za-z0-9_/]+)\.py"
)
TRANSLATED_TEST_RE = re.compile(
    r"targets/chebfun/tests/translated/([A-Za-z0-9_]+)/(test_[A-Za-z0-9_]+)\.py"
)
ERROR_LINE_RE = re.compile(
    r"(?:^|\n)([^\n]*(?:Error|Exception|AssertionError|FAILED|FAIL\b|ParseError|"
    r"SyntaxError|NameError|TypeError|AttributeError|ValueError|KeyError|IndexError)"
    r"[^\n]{0,200})"
)


@dataclass
class MatlabTrigger:
    """A MATLAB source file (and optional line range) associated with a compiler edit."""

    rel_path: str
    source: str  # "read_file" | "translated_file" | "text_mention"
    start_line: int | None = None
    end_line: int | None = None
    file_authors: list[str] = field(default_factory=list)
    created_by: str | None = None
    created_date: str | None = None
    blame_authors: list[str] = field(default_factory=list)


@dataclass
class DiffChunk:
    """A compact representation of a single edit chunk."""

    target: str
    replacement: str


@dataclass
class TimelineEvent:
    """A single compiler/parser/codegen/runtime edit recorded in an agent transcript."""

    timestamp: str
    conversation_id: str
    step_index: int
    scope: str
    tool_name: str
    target_file: str
    rationale: str
    diff_chunks: list[DiffChunk] = field(default_factory=list)
    matlab_triggers: list[MatlabTrigger] = field(default_factory=list)
    preceding_errors: list[str] = field(default_factory=list)


@dataclass
class SessionSummary:
    """Token and edit statistics for one Antigravity conversation."""

    conversation_id: str
    transcript_path: str
    first_timestamp: str
    last_timestamp: str
    models: list[str]
    turns: int
    uncached_input_tokens: int
    cache_read_tokens: int
    output_tokens: int
    compiler_edits: int
    first_prompt: str


@dataclass
class GitCommitRecord:
    """A git commit touching compiler/parser/codegen packages."""

    sha: str
    date: str
    subject: str
    files: list[str]


def _decode_arg(value: Any) -> Any:
    """Unwrap JSON-encoded tool argument strings produced by transcript logs."""
    if not isinstance(value, str):
        return value
    stripped = value.strip()
    if not stripped:
        return ""
    if (stripped.startswith('"') and stripped.endswith('"')) or (
        stripped.startswith("[") and stripped.endswith("]")
    ) or (stripped.startswith("{") and stripped.endswith("}")):
        try:
            return json.loads(stripped)
        except json.JSONDecodeError:
            return value
    return value


def _decode_int(value: Any) -> int | None:
    """Decode an optional integer argument from a transcript tool call."""
    unwrapped = _decode_arg(value)
    if unwrapped is None or unwrapped == "":
        return None
    try:
        return int(unwrapped)
    except (TypeError, ValueError):
        return None


def _rel_to_repo(path_str: str, repo_root: Path) -> str | None:
    """Convert an absolute or relative path inside ``repo_root`` to a POSIX repo-relative path."""
    if not path_str:
        return None
    cleaned = path_str.strip()
    root_str = str(repo_root.resolve())
    if cleaned.startswith(root_str + "/"):
        return cleaned[len(root_str) + 1 :]
    if cleaned == root_str:
        return ""
    # Handle relative paths or alternate repo prefixes containing packages/ or vendor/
    for anchor in ("packages/", "targets/", "vendor/", "doc/", "scripts/"):
        idx = cleaned.find(anchor)
        if idx >= 0 and (idx == 0 or cleaned[idx - 1] == "/"):
            return cleaned[idx:]
    return None


def _classify_scope(rel_path: str, enabled_scopes: set[str]) -> str | None:
    """Return the scope name if ``rel_path`` falls in an enabled package prefix."""
    for scope, prefixes in SCOPE_PREFIXES.items():
        if scope not in enabled_scopes:
            continue
        if any(rel_path.startswith(prefix) for prefix in prefixes):
            return scope
    return None


def _map_translated_to_matlab(rel_path: str, vendor_chebfun: Path) -> str | None:
    """Map a translated Python source or test path back to its ``vendor/chebfun`` ``.m`` file."""
    m_src = TRANSLATED_SRC_RE.search(rel_path)
    if m_src:
        parts = m_src.group(1).split("/")
        candidates: list[str] = []
        if len(parts) == 1:
            candidates.append(f"{parts[0]}.m")
        elif len(parts) == 2:
            cls_name, method_name = parts
            if method_name == "_class":
                candidates.append(f"@{cls_name}/{cls_name}.m")
            elif method_name != "__init__":
                candidates.append(f"@{cls_name}/{method_name}.m")
                candidates.append(f"@{cls_name}/{cls_name}.m")
        for cand in candidates:
            if (vendor_chebfun / cand).is_file():
                return cand

    m_test = TRANSLATED_TEST_RE.search(rel_path)
    if m_test:
        suite, test_name = m_test.group(1), m_test.group(2)
        cand = f"tests/{suite}/{test_name}.m"
        if (vendor_chebfun / cand).is_file():
            return cand
    return None


def _extract_matlab_mentions(text: str, vendor_chebfun: Path) -> list[str]:
    """Find validated ``vendor/chebfun`` relative ``.m`` paths mentioned in free text."""
    found: list[str] = []
    seen: set[str] = set()
    for match in MATLAB_REF_RE.finditer(text):
        rel = match.group(1)
        if rel not in seen and (vendor_chebfun / rel).is_file():
            seen.add(rel)
            found.append(rel)
    for match in TRANSLATED_SRC_RE.finditer(text):
        mapped = _map_translated_to_matlab(match.group(0), vendor_chebfun)
        if mapped and mapped not in seen:
            seen.add(mapped)
            found.append(mapped)
    for match in TRANSLATED_TEST_RE.finditer(text):
        mapped = _map_translated_to_matlab(match.group(0), vendor_chebfun)
        if mapped and mapped not in seen:
            seen.add(mapped)
            found.append(mapped)
    return found


def _extract_error_snippets(text: str, limit: int = 3) -> list[str]:
    """Pull up to ``limit`` concise error lines from a command output string."""
    snippets: list[str] = []
    seen: set[str] = set()
    for match in ERROR_LINE_RE.finditer(text):
        line = " ".join(match.group(1).strip().split())
        if not line or line in seen:
            continue
        if len(line) > 180:
            line = line[:177] + "..."
        seen.add(line)
        snippets.append(line)
        if len(snippets) >= limit:
            break
    return snippets


def _extract_rationale(thinking: str, max_len: int = 260) -> str:
    """Condense a planner step's thinking into a single readable sentence/summary."""
    if not thinking:
        return ""
    cleaned = " ".join(thinking.strip().split())
    if len(cleaned) <= max_len:
        return cleaned
    cut = cleaned[:max_len]
    # Prefer cutting at sentence boundary if reasonably close to the end.
    for sep in (". ", "; "):
        idx = cut.rfind(sep)
        if idx >= max_len // 2:
            return cut[: idx + 1]
    return cut.rstrip() + "..."


def _extract_diff_chunks(tool_name: str, args: dict[str, Any]) -> list[DiffChunk]:
    """Extract compact target/replacement chunks from an edit/write tool call."""
    chunks: list[DiffChunk] = []
    if tool_name in ("edit_file", "replace_file_content", "multi_replace_file_content"):
        edits_raw = _decode_arg(args.get("Edits") or args.get("ReplacementChunks"))
        if isinstance(edits_raw, list):
            for item in edits_raw:
                if isinstance(item, dict):
                    tgt = str(item.get("Target") or item.get("TargetContent") or "")
                    rep = str(item.get("Replacement") or item.get("ReplacementContent") or "")
                    chunks.append(DiffChunk(target=tgt, replacement=rep))
        else:
            tgt = str(_decode_arg(args.get("Target") or args.get("TargetContent") or ""))
            rep = str(_decode_arg(args.get("Replacement") or args.get("ReplacementContent") or ""))
            if tgt or rep:
                chunks.append(DiffChunk(target=tgt, replacement=rep))
    elif tool_name in ("write_file", "write_to_file"):
        content = str(_decode_arg(args.get("Content") or args.get("CodeContent") or ""))
        preview = content[:300] + ("..." if len(content) > 300 else "")
        chunks.append(DiffChunk(target="<new/overwritten file>", replacement=preview))
    return chunks


class ChebfunGitAttributor:
    """Cached ``git log`` / ``git blame`` lookup for ``vendor/chebfun`` files."""

    def __init__(self, vendor_chebfun: Path, enabled: bool = True) -> None:
        self._root = vendor_chebfun
        self._enabled = enabled and (vendor_chebfun / ".git").exists()
        self._file_cache: dict[str, tuple[list[str], str | None, str | None]] = {}
        self._blame_cache: dict[tuple[str, int, int], list[str]] = {}
        self._git_available: bool | None = None

    def _run_git(self, args: list[str]) -> str | None:
        if not self._enabled or self._git_available is False:
            return None
        try:
            proc = subprocess.run(
                ["git", "-C", str(self._root), *args],
                capture_output=True,
                text=True,
                check=False,
                timeout=10,
            )
        except (OSError, subprocess.SubprocessError):
            self._git_available = False
            return None
        if proc.returncode != 0:
            if "xcode-select" in proc.stderr or "Operation not permitted" in proc.stderr:
                self._git_available = False
            return None
        self._git_available = True
        return proc.stdout

    def file_info(self, rel_path: str) -> tuple[list[str], str | None, str | None]:
        """Return ``(top_authors, created_by, created_date)`` for a Chebfun file."""
        if rel_path in self._file_cache:
            return self._file_cache[rel_path]
        out = self._run_git(
            ["log", "--follow", "--format=%aN|%ad", "--date=short", "--", rel_path]
        )
        if not out:
            result: tuple[list[str], str | None, str | None] = ([], None, None)
            self._file_cache[rel_path] = result
            return result
        lines = [line.strip() for line in out.splitlines() if "|" in line]
        counts: Counter[str] = Counter()
        for line in lines:
            author, _ = line.split("|", 1)
            counts[author.strip()] += 1
        top_authors = [f"{name} ({n})" for name, n in counts.most_common(4)]
        created_by, created_date = (lines[-1].split("|", 1) if lines else (None, None))
        result = (top_authors, created_by, created_date)
        self._file_cache[rel_path] = result
        return result

    def blame_authors(self, rel_path: str, start_line: int, end_line: int) -> list[str]:
        """Return line-range ``git blame`` authors sorted by line count."""
        key = (rel_path, start_line, end_line)
        if key in self._blame_cache:
            return self._blame_cache[key]
        out = self._run_git(
            [
                "blame",
                "--line-porcelain",
                "-L",
                f"{start_line},{end_line}",
                "--",
                rel_path,
            ]
        )
        if not out:
            self._blame_cache[key] = []
            return []
        counts: Counter[str] = Counter()
        for line in out.splitlines():
            if line.startswith("author "):
                counts[line[len("author ") :].strip()] += 1
        authors = [f"{name} ({n}L)" for name, n in counts.most_common(4)]
        self._blame_cache[key] = authors
        return authors


def _discover_transcripts(
    brain_dir: Path,
    conversation_ids: list[str] | None,
) -> list[tuple[str, Path]]:
    """Find readable transcript JSONL files under ``brain_dir``."""
    results: list[tuple[str, Path]] = []
    if conversation_ids:
        candidates = [brain_dir / cid for cid in conversation_ids]
    else:
        try:
            candidates = sorted(
                (p for p in brain_dir.iterdir() if p.is_dir()),
                key=lambda p: p.stat().st_mtime,
            )
        except OSError as exc:
            print(
                f"Warning: could not list {brain_dir}: {exc}",
                file=sys.stderr,
            )
            return results

    for conv_dir in candidates:
        logs_dir = conv_dir / ".system_generated" / "logs"
        full_path = logs_dir / "transcript_full.jsonl"
        compact_path = logs_dir / "transcript.jsonl"
        chosen = full_path if full_path.is_file() else compact_path
        if chosen.is_file():
            results.append((conv_dir.name, chosen))
    return results


def _transcript_matches_repo(transcript_path: Path, repo_root: Path) -> bool:
    """Fast check whether a transcript references this repository."""
    needles = (str(repo_root.resolve()), "chebfun-translation", "packages/matlab-")
    try:
        with transcript_path.open("r", encoding="utf-8", errors="replace") as fh:
            for idx, line in enumerate(fh):
                if any(needle in line for needle in needles):
                    return True
                if idx > 80:
                    # Also scan remaining lines quickly in case repo appears later
                    for rest in fh:
                        if any(needle in rest for needle in needles):
                            return True
                    return False
    except OSError:
        return False
    return False


def _parse_transcript(
    conv_id: str,
    transcript_path: Path,
    repo_root: Path,
    vendor_chebfun: Path,
    enabled_scopes: set[str],
    lookback_steps: int,
    attributor: ChebfunGitAttributor,
) -> tuple[SessionSummary | None, list[TimelineEvent]]:
    """Parse one conversation transcript into a session summary and timeline events."""
    steps: list[dict[str, Any]] = []
    try:
        with transcript_path.open("r", encoding="utf-8", errors="replace") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    steps.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    except OSError as exc:
        print(f"Warning: could not read {transcript_path}: {exc}", file=sys.stderr)
        return None, []

    if not steps:
        return None, []

    turns = 0
    uncached_in = 0
    cache_read = 0
    out_tok = 0
    models: set[str] = set()
    first_ts = ""
    last_ts = ""
    first_prompt = ""

    for step in steps:
        ts = str(step.get("created_at") or "")
        if ts:
            if not first_ts:
                first_ts = ts
            last_ts = ts
        if not first_prompt and step.get("type") == "USER_INPUT":
            content = str(step.get("content") or "")
            m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", content, re.DOTALL)
            raw_prompt = m.group(1) if m else content
            first_prompt = " ".join(raw_prompt.strip().split())[:140]
        if step.get("type") == "PLANNER_RESPONSE":
            turns += 1
            model = step.get("model")
            if isinstance(model, str) and model:
                models.add(model)
            uncached_in += int(step.get("input_tokens") or 0)
            cache_read += int(step.get("cache_read_tokens") or 0)
            out_tok += int(step.get("output_tokens") or 0)

    events: list[TimelineEvent] = []
    # Track recent reads & errors within a rolling window (reset on explicit user prompt)
    recent_reads: list[tuple[int, MatlabTrigger]] = []
    recent_errors: list[tuple[int, list[str]]] = []

    for idx, step in enumerate(steps):
        step_idx = int(step.get("step_index") or idx)
        step_type = str(step.get("type") or "")

        if step_type == "USER_INPUT":
            # Keep reads from right before if user just asked a follow-up, else trim tightly
            recent_reads = [item for item in recent_reads if step_idx - item[0] <= 4]
            recent_errors = [item for item in recent_errors if step_idx - item[0] <= 4]
            continue

        if step_type == "GENERIC":
            content = str(step.get("content") or "")
            errs = _extract_error_snippets(content)
            if errs:
                recent_errors.append((step_idx, errs))
            for rel_m in _extract_matlab_mentions(content, vendor_chebfun):
                recent_reads.append(
                    (step_idx, MatlabTrigger(rel_path=rel_m, source="text_mention"))
                )
            continue

        if step_type != "PLANNER_RESPONSE":
            continue

        thinking = str(step.get("thinking") or "")
        timestamp = str(step.get("created_at") or "")
        tool_calls = step.get("tool_calls") or []
        if not isinstance(tool_calls, list):
            continue

        # First record any read_file calls in this turn so same-turn edits see them too
        for tc in tool_calls:
            if not isinstance(tc, dict):
                continue
            name = str(tc.get("name") or "")
            args = tc.get("args") or {}
            if not isinstance(args, dict):
                continue
            if name in READ_TOOLS:
                raw_path = str(_decode_arg(args.get("Path") or args.get("AbsolutePath") or ""))
                rel = _rel_to_repo(raw_path, repo_root)
                if not rel:
                    continue
                start_line = _decode_int(args.get("StartLine"))
                end_line = _decode_int(args.get("EndLine"))
                if rel.startswith("vendor/chebfun/") and rel.endswith(".m"):
                    m_rel = rel[len("vendor/chebfun/") :]
                    recent_reads.append(
                        (
                            step_idx,
                            MatlabTrigger(
                                rel_path=m_rel,
                                source="read_file",
                                start_line=start_line,
                                end_line=end_line,
                            ),
                        )
                    )
                else:
                    mapped = _map_translated_to_matlab(rel, vendor_chebfun)
                    if mapped:
                        recent_reads.append(
                            (
                                step_idx,
                                MatlabTrigger(rel_path=mapped, source="translated_file"),
                            )
                        )

        # Now inspect compiler/parser/codegen/runtime edits in this turn
        for tc in tool_calls:
            if not isinstance(tc, dict):
                continue
            name = str(tc.get("name") or "")
            if name not in EDIT_TOOLS:
                continue
            args = tc.get("args") or {}
            if not isinstance(args, dict):
                continue
            raw_path = str(_decode_arg(args.get("Path") or args.get("TargetFile") or ""))
            rel = _rel_to_repo(raw_path, repo_root)
            if not rel:
                continue
            scope = _classify_scope(rel, enabled_scopes)
            if scope is None:
                continue

            # Gather MATLAB triggers from lookback window + current thinking
            trigger_map: dict[str, MatlabTrigger] = {}
            for r_step, trig in recent_reads:
                if step_idx - r_step > lookback_steps:
                    continue
                existing = trigger_map.get(trig.rel_path)
                # Prefer direct read_file with line range over text_mention
                if existing is None or (
                    existing.source != "read_file" and trig.source == "read_file"
                ):
                    trigger_map[trig.rel_path] = MatlabTrigger(
                        rel_path=trig.rel_path,
                        source=trig.source,
                        start_line=trig.start_line,
                        end_line=trig.end_line,
                    )
            for rel_m in _extract_matlab_mentions(thinking, vendor_chebfun):
                if rel_m not in trigger_map:
                    trigger_map[rel_m] = MatlabTrigger(rel_path=rel_m, source="text_mention")

            triggers: list[MatlabTrigger] = []
            for trig in trigger_map.values():
                file_authors, created_by, created_date = attributor.file_info(trig.rel_path)
                trig.file_authors = file_authors
                trig.created_by = created_by
                trig.created_date = created_date
                if trig.start_line is not None and trig.end_line is not None:
                    trig.blame_authors = attributor.blame_authors(
                        trig.rel_path, trig.start_line, trig.end_line
                    )
                triggers.append(trig)

            # Gather recent error snippets
            err_list: list[str] = []
            err_seen: set[str] = set()
            for e_step, errs in recent_errors:
                if step_idx - e_step > lookback_steps:
                    continue
                for err in errs:
                    if err not in err_seen:
                        err_seen.add(err)
                        err_list.append(err)

            events.append(
                TimelineEvent(
                    timestamp=timestamp,
                    conversation_id=conv_id,
                    step_index=step_idx,
                    scope=scope,
                    tool_name=name,
                    target_file=rel,
                    rationale=_extract_rationale(thinking),
                    diff_chunks=_extract_diff_chunks(name, args),
                    matlab_triggers=triggers,
                    preceding_errors=err_list[:3],
                )
            )

    summary = SessionSummary(
        conversation_id=conv_id,
        transcript_path=str(transcript_path),
        first_timestamp=first_ts,
        last_timestamp=last_ts,
        models=sorted(models),
        turns=turns,
        uncached_input_tokens=uncached_in,
        cache_read_tokens=cache_read,
        output_tokens=out_tok,
        compiler_edits=len(events),
        first_prompt=first_prompt,
    )
    return summary, events


def _collect_repo_commits(
    repo_root: Path,
    enabled_scopes: set[str],
    use_git: bool,
) -> list[GitCommitRecord]:
    """Collect git commits touching the selected compiler/runtime packages."""
    if not use_git:
        return []
    paths: list[str] = []
    for scope in enabled_scopes:
        paths.extend(p.rstrip("/") for p in SCOPE_PREFIXES[scope])
    if not paths:
        return []
    try:
        proc = subprocess.run(
            [
                "git",
                "-C",
                str(repo_root),
                "log",
                "--reverse",
                "--name-only",
                "--format=COMMIT|%h|%ad|%s",
                "--date=short",
                "--",
                *paths,
            ],
            capture_output=True,
            text=True,
            check=False,
            timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if proc.returncode != 0:
        return []

    records: list[GitCommitRecord] = []
    current: GitCommitRecord | None = None
    for raw_line in proc.stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("COMMIT|"):
            _, sha, date, subject = line.split("|", 3)
            current = GitCommitRecord(sha=sha, date=date, subject=subject, files=[])
            records.append(current)
        elif current is not None:
            current.files.append(line)
    return records


def _truncate_code(text: str, max_lines: int = 8, max_chars: int = 420) -> str:
    """Truncate a diff target/replacement block for clean Markdown rendering."""
    lines = text.splitlines()
    if len(lines) > max_lines:
        text = "\n".join(lines[:max_lines]) + f"\n... ({len(lines) - max_lines} more lines)"
    if len(text) > max_chars:
        text = text[:max_chars] + "..."
    return text


def _render_markdown(
    sessions: list[SessionSummary],
    events: list[TimelineEvent],
    commits: list[GitCommitRecord],
    enabled_scopes: set[str],
) -> str:
    """Render the extracted timeline and author correlation summary as Markdown."""
    out: list[str] = []
    scopes_label = ", ".join(sorted(enabled_scopes))
    out.append("# Compiler, Parser & Codegen Change Timeline")
    out.append("")
    out.append(
        f"Extracted across **{len(sessions)}** Antigravity session(s) "
        f"(scopes: `{scopes_label}`; **{len(events)}** edit events)."
    )
    out.append("")

    # 1. Session overview & token usage
    out.append("## 1. Scanned Sessions & Token Usage")
    out.append("")
    out.append(
        "| Conversation | Window (UTC) | Models | Turns | Uncached In | Cache Read | "
        "Output | Compiler Edits | Initial Prompt |"
    )
    out.append("|---|---|---|---:|---:|---:|---:|---:|---|")
    for s in sessions:
        short_id = s.conversation_id[:8]
        window = (
            f"{s.first_timestamp[:16]} → {s.last_timestamp[11:16]}" if s.first_timestamp else ""
        )
        models = ", ".join(s.models) or "-"
        prompt = s.first_prompt.replace("|", "\\|")
        out.append(
            f"| `{short_id}` | {window} | `{models}` | {s.turns} | "
            f"{s.uncached_input_tokens:,} | {s.cache_read_tokens:,} | "
            f"{s.output_tokens:,} | {s.compiler_edits} | {prompt} |"
        )
    out.append("")

    # 2. Git commit overview
    if commits:
        out.append("## 2. Repository Git Commits Touching Compiler Packages")
        out.append("")
        out.append("| Commit | Date | Files | Subject |")
        out.append("|---|---|---:|---|")
        for c in commits:
            subj = c.subject.replace("|", "\\|")
            out.append(f"| `{c.sha}` | {c.date} | {len(c.files)} | {subj} |")
        out.append("")

    # 3. MATLAB file & author correlation summary
    file_hits: Counter[str] = Counter()
    author_hits: Counter[str] = Counter()
    subsystem_hits: Counter[str] = Counter()
    file_to_authors: dict[str, list[str]] = {}
    for ev in events:
        seen_authors_in_ev: set[str] = set()
        for trig in ev.matlab_triggers:
            file_hits[trig.rel_path] += 1
            subsystem = trig.rel_path.split("/", 1)[0]
            subsystem_hits[subsystem] += 1
            if trig.file_authors and trig.rel_path not in file_to_authors:
                file_to_authors[trig.rel_path] = trig.file_authors
            # Prefer line-range blame authors when present, otherwise primary file author
            raw_authors = trig.blame_authors or trig.file_authors[:2]
            for entry in raw_authors:
                name = entry.split(" (", 1)[0]
                if name and name not in seen_authors_in_ev:
                    seen_authors_in_ev.add(name)
                    author_hits[name] += 1

    out.append("## 3. Triggering MATLAB Subsystems, Files & Chebfun Authors")
    out.append("")
    if subsystem_hits:
        out.append("### Top Triggering Subsystems")
        out.append("")
        out.append("| Chebfun Subsystem | Linked Compiler Edits |")
        out.append("|---|---:|")
        for sub, count in subsystem_hits.most_common(15):
            out.append(f"| `{sub}` | {count} |")
        out.append("")

    if file_hits:
        out.append("### Top Triggering MATLAB Files")
        out.append("")
        out.append("| MATLAB File (`vendor/chebfun/`) | Linked Edits | Primary Chebfun Authors |")
        out.append("|---|---:|---|")
        for path, count in file_hits.most_common(25):
            authors = ", ".join(file_to_authors.get(path, [])) or "*(git history unavailable)*"
            out.append(f"| `{path}` | {count} | {authors} |")
        out.append("")

    if author_hits:
        out.append("### Chebfun Authors Associated With Triggering Files / Line Ranges")
        out.append("")
        out.append(
            "> Note: High-volume core Chebfun maintainers naturally appear more often; "
            "pair this with the detailed timeline below to spot specific MATLAB idioms."
        )
        out.append("")
        out.append("| Chebfun Author | Linked Compiler Edits |")
        out.append("|---|---:|")
        for author, count in author_hits.most_common(20):
            out.append(f"| {author} | {count} |")
        out.append("")

    # 4. Full chronological timeline
    out.append("## 4. Chronological Timeline of Compiler Changes")
    out.append("")
    if not events:
        out.append("*No matching compiler edit events found in the scanned transcripts.*")
        out.append("")
        return "\n".join(out)

    for idx, ev in enumerate(events, start=1):
        ts = ev.timestamp.replace("T", " ").replace("Z", " UTC")
        out.append(
            f"### {idx}. [{ev.scope.upper()}] `{ev.target_file}` "
            f"({ts} — conv `{ev.conversation_id[:8]}`, step {ev.step_index})"
        )
        out.append("")
        if ev.rationale:
            out.append(f"- **Agent rationale:** {ev.rationale}")
        if ev.preceding_errors:
            out.append("- **Preceding error(s):**")
            for err in ev.preceding_errors:
                out.append(f"  - `{err}`")
        if ev.matlab_triggers:
            out.append("- **Triggering MATLAB source(s):**")
            for trig in ev.matlab_triggers:
                loc = (
                    f":{trig.start_line}-{trig.end_line}"
                    if trig.start_line is not None and trig.end_line is not None
                    else ""
                )
                meta_parts: list[str] = [trig.source]
                if trig.blame_authors:
                    meta_parts.append("blame: " + ", ".join(trig.blame_authors))
                elif trig.file_authors:
                    meta_parts.append("authors: " + ", ".join(trig.file_authors[:3]))
                if trig.created_by and trig.created_date:
                    meta_parts.append(f"created {trig.created_date} by {trig.created_by}")
                meta = "; ".join(meta_parts)
                out.append(f"  - `vendor/chebfun/{trig.rel_path}{loc}` ({meta})")
        if ev.diff_chunks:
            out.append(f"- **Edit summary ({len(ev.diff_chunks)} hunk(s)):**")
            for chunk in ev.diff_chunks[:2]:
                rep = _truncate_code(chunk.replacement, max_lines=6, max_chars=320)
                if rep:
                    out.append("  ```python")
                    for line in rep.splitlines():
                        out.append(f"  {line}")
                    out.append("  ```")
        out.append("")

    return "\n".join(out)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Extract a cross-session timeline of MATLAB compiler/codegen changes.",
    )
    parser.add_argument(
        "--brain-dir",
        type=Path,
        default=DEFAULT_BRAIN_DIR,
        help=f"Antigravity brain directory (default: {DEFAULT_BRAIN_DIR})",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=REPO_ROOT,
        help=f"Repository root (default: {REPO_ROOT})",
    )
    parser.add_argument(
        "--conversation-id",
        action="append",
        dest="conversation_ids",
        default=None,
        help="Specific conversation UUID to inspect (repeatable; default: scan all matching).",
    )
    parser.add_argument(
        "--include-runtime",
        action="store_true",
        help="Also include edits to packages/matlab-runtime-numpy/.",
    )
    parser.add_argument(
        "--scopes",
        type=str,
        default=None,
        help="Comma-separated scopes from {parser,ir,codegen,runtime} (overrides default).",
    )
    parser.add_argument(
        "--lookback-steps",
        type=int,
        default=18,
        help=(
            "Transcript step window before each edit to attribute MATLAB files/errors "
            "(default: 18)."
        ),
    )
    parser.add_argument(
        "--no-git",
        action="store_true",
        help="Skip git log / git blame lookups (useful inside restricted sandboxes).",
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=REPO_ROOT / "doc" / "llm" / "compiler_change_timeline.md",
        help="Output Markdown path.",
    )
    parser.add_argument(
        "--output-json",
        type=Path,
        default=REPO_ROOT / "doc" / "llm" / "compiler_change_timeline.json",
        help="Output JSON path.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_args(argv)
    if args.scopes:
        enabled_scopes = {s.strip() for s in args.scopes.split(",") if s.strip()}
        unknown = enabled_scopes - set(SCOPE_PREFIXES)
        if unknown:
            print(f"Unknown scopes: {sorted(unknown)}", file=sys.stderr)
            return 2
    else:
        enabled_scopes = {"parser", "ir", "codegen"}
        if args.include_runtime:
            enabled_scopes.add("runtime")

    repo_root = args.repo_root.resolve()
    vendor_chebfun = repo_root / "vendor" / "chebfun"
    attributor = ChebfunGitAttributor(vendor_chebfun, enabled=not args.no_git)

    transcripts = _discover_transcripts(args.brain_dir, args.conversation_ids)
    sessions: list[SessionSummary] = []
    all_events: list[TimelineEvent] = []

    for conv_id, t_path in transcripts:
        if not args.conversation_ids and not _transcript_matches_repo(t_path, repo_root):
            continue
        summary, events = _parse_transcript(
            conv_id=conv_id,
            transcript_path=t_path,
            repo_root=repo_root,
            vendor_chebfun=vendor_chebfun,
            enabled_scopes=enabled_scopes,
            lookback_steps=args.lookback_steps,
            attributor=attributor,
        )
        if summary is not None:
            sessions.append(summary)
            all_events.extend(events)

    sessions.sort(key=lambda s: s.first_timestamp)
    all_events.sort(key=lambda e: (e.timestamp, e.conversation_id, e.step_index))
    commits = _collect_repo_commits(repo_root, enabled_scopes, use_git=not args.no_git)

    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.parent.mkdir(parents=True, exist_ok=True)

    markdown = _render_markdown(sessions, all_events, commits, enabled_scopes)
    args.output_md.write_text(markdown, encoding="utf-8")

    payload = {
        "scopes": sorted(enabled_scopes),
        "sessions": [asdict(s) for s in sessions],
        "commits": [asdict(c) for c in commits],
        "events": [asdict(e) for e in all_events],
    }
    args.output_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(
        f"Wrote {args.output_md} and {args.output_json} "
        f"({len(sessions)} session(s), {len(all_events)} event(s), {len(commits)} git commit(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
