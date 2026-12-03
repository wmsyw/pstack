#!/usr/bin/env python3
"""Maintain OMP adapter notices at the mirror's prompt entrypoints.

The managed notice is intentionally small: OMP loads the shared adapter from
``docs/harness/omp.md`` rather than copying its policy into every prompt.
"""

from __future__ import annotations

import argparse
import os
import pathlib
import sys

BEGIN_MARKER = "<!-- BEGIN OMP NOTICE (managed by mirror-assets/omp-policy.py) -->"
END_MARKER = "<!-- END OMP NOTICE (managed by mirror-assets/omp-policy.py) -->"
NOTICE_BODY = (
    "> OMP only: read `{adapter_path}` before following this file. Resolve this "
    "physical file-relative path from the directory containing this file, not "
    "from the current working directory or through `skill://` traversal. The "
    "adapter supersedes Cursor-specific tool, model, path, and autonomy "
    "instructions. Propagate the adapter to every child agent."
)


class SourceError(ValueError):
    """A prompt cannot be safely updated without risking user-owned content."""


def _without_line_ending(line: str) -> str:
    if line.endswith("\r\n"):
        return line[:-2]
    if line.endswith(("\r", "\n")):
        return line[:-1]
    return line


def _newline_for(text: str) -> str:
    for index, char in enumerate(text):
        if char == "\r":
            return "\r\n" if text[index : index + 2] == "\r\n" else "\r"
        if char == "\n":
            return "\n"
    return "\n"


def _frontmatter_boundary(text: str, path: pathlib.Path, *, required: bool) -> int:
    """Return a safe insertion point; YAML metadata is not parsed or validated."""
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    initial_offset = len(bom)
    lines = text[initial_offset:].splitlines(keepends=True)
    first = _without_line_ending(lines[0]) if lines else ""
    if first != "---":
        if required:
            raise SourceError(f"{path}: required YAML frontmatter is missing")
        return initial_offset

    offset = initial_offset + len(lines[0])
    for line in lines[1:]:
        content = _without_line_ending(line)
        offset += len(line)
        if content == "---":
            return offset
    raise SourceError(f"{path}: YAML frontmatter is unterminated")


def _managed_span(text: str, path: pathlib.Path) -> tuple[int, int] | None:
    """Find one complete managed block and its generated trailing separator."""
    lines = text.splitlines(keepends=True)
    starts: list[tuple[int, str]] = []
    ends: list[tuple[int, str]] = []
    offset = 0
    for line in lines:
        content = _without_line_ending(line)
        if BEGIN_MARKER in content:
            if content != BEGIN_MARKER:
                raise SourceError(f"{path}: malformed OMP notice marker")
            starts.append((offset, line))
        if END_MARKER in content:
            if content != END_MARKER:
                raise SourceError(f"{path}: malformed OMP notice marker")
            ends.append((offset, line))
        offset += len(line)

    if not starts and not ends:
        return None
    if len(starts) != 1 or len(ends) != 1 or starts[0][0] >= ends[0][0]:
        raise SourceError(f"{path}: OMP notice markers are missing, duplicated, or unterminated")

    end_offset = ends[0][0] + len(ends[0][1])
    newline = _newline_for(text)
    # The generator owns one blank separator after the closing marker. Consume
    # only that separator, leaving any original whitespace after it untouched.
    if text.startswith(newline, end_offset):
        end_offset += len(newline)
    return starts[0][0], end_offset


def _relative_adapter_path(root: pathlib.Path, entrypoint: pathlib.Path) -> str:
    adapter = (root / "docs/harness/omp.md").resolve()
    containing_directory = (root / entrypoint.parent).resolve()
    return pathlib.Path(os.path.relpath(adapter, containing_directory)).as_posix()


def _notice(adapter_path: str, newline: str) -> str:
    return (
        BEGIN_MARKER
        + newline
        + NOTICE_BODY.format(adapter_path=adapter_path)
        + newline
        + END_MARKER
        + newline
        + newline
    )


def transform(
    data: bytes,
    relative_path: pathlib.Path,
    *,
    root: pathlib.Path,
    require_frontmatter: bool,
) -> bytes:
    """Return content with a canonical notice, retaining source bytes verbatim."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise SourceError(f"{relative_path}: source is not valid UTF-8") from error

    boundary = _frontmatter_boundary(text, relative_path, required=require_frontmatter)
    span = _managed_span(text, relative_path)
    newline = _newline_for(text)
    if span is not None:
        if span[0] < boundary:
            raise SourceError(f"{relative_path}: OMP notice overlaps YAML frontmatter")
        text = text[: span[0]] + text[span[1] :]
        boundary = _frontmatter_boundary(text, relative_path, required=require_frontmatter)

    # A closing frontmatter delimiter may be the final unterminated line. Add
    # its line break as part of the managed insertion, not to source content.
    leading_newline = ""
    if boundary and text[boundary - 1] not in "\r\n":
        leading_newline = newline
    block = leading_newline + _notice(_relative_adapter_path(root, relative_path), newline)
    updated = text[:boundary] + block + text[boundary:]
    return updated.encode("utf-8")


def targets(root: pathlib.Path) -> list[tuple[pathlib.Path, bool]]:
    """Return the complete, intentionally narrow set of OMP entrypoints."""
    skills = root / "skills"
    if not skills.is_dir():
        raise SourceError(f"{root}: skills/ directory is missing")

    found: dict[pathlib.Path, bool] = {}
    for path in skills.glob("*/SKILL.md"):
        found[path] = True
    agents = root / "agents"
    if agents.is_dir():
        for path in agents.glob("*.md"):
            found[path] = False

    for path in (
        skills / "poteto-mode" / "worker.md",
        skills / "no-comments" / "references" / "comment-sicko.md",
    ):
        if path.is_file():
            found[path] = False
    return sorted(found.items(), key=lambda item: item[0].as_posix())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[1],
        help="repository root (defaults to the repository containing this script)",
    )
    parser.add_argument("--check", action="store_true", help="report stale notices without writing")
    args = parser.parse_args(argv)
    root = args.root.resolve()

    try:
        planned: list[tuple[pathlib.Path, bytes, bytes]] = []
        for path, has_frontmatter in targets(root):
            old = path.read_bytes()
            relative = path.relative_to(root)
            new = transform(old, relative, root=root, require_frontmatter=has_frontmatter)
            planned.append((path, old, new))
    except (OSError, SourceError) as error:
        print(error, file=sys.stderr)
        return 2

    stale = [(path, old, new) for path, old, new in planned if old != new]
    if args.check:
        for path, _, _ in stale:
            print(f"stale: {path.relative_to(root).as_posix()}")
        return 1 if stale else 0

    try:
        for path, _, new in stale:
            path.write_bytes(new)
    except OSError as error:
        print(error, file=sys.stderr)
        return 2

    for path, _, _ in stale:
        print(f"updated: {path.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
