#!/usr/bin/env python3
"""Convert a Notion MCP page payload into markdown with frontmatter.

The Notion MCP server (/playbooks/tools/notion-mcp.json) returns pages as JSON. This
script turns that payload into markdown with frontmatter so a skill can keep a
greppable copy instead of calling Notion on every turn.

Call it from the skill after fetching a page with mcp_call:

    python tools/process.py --input page.json                 # stdout
    python tools/process.py --input page.json --output /home/exports/sales-policy.md

The project context is read-only at runtime: write the result to a writable
path such as /home (or keep it on stdout) instead of writing into the context
directory. Committed business docs under docs/ are curated separately.
Only the standard library is used, so it runs in the sandbox as-is.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

HEADING_LEVELS = {"heading_1": 1, "heading_2": 2, "heading_3": 3}


def rich_text(value: Any) -> str:
    """Flatten a Notion rich-text array (or a plain string) into inline markdown."""
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        value = [value]
    if not isinstance(value, list):
        return ""
    parts: list[str] = []
    for item in value:
        if not isinstance(item, dict):
            continue
        text = item.get("plain_text") or item.get("text", {}).get("content", "")
        if not text:
            continue
        href = item.get("href")
        text = text.replace("\n", " ")
        parts.append(f"[{text}]({href})" if href else text)
    return "".join(parts)


def plain_title(payload: dict[str, Any]) -> str | None:
    """Best-effort page title from a Notion page or database row payload."""
    properties = payload.get("properties")
    if not isinstance(properties, dict):
        return None
    for value in properties.values():
        if not isinstance(value, dict):
            continue
        if value.get("type") == "title":
            title = rich_text(value.get("title"))
            if title:
                return title
    return None


def blocks_of(payload: Any) -> list[dict[str, Any]]:
    """Accept a page, a block-children response, or a bare block list."""
    if isinstance(payload, list):
        return [block for block in payload if isinstance(block, dict)]
    if not isinstance(payload, dict):
        return []
    for key in ("results", "children", "blocks"):
        value = payload.get(key)
        if isinstance(value, list):
            return [block for block in value if isinstance(block, dict)]
    return [payload] if payload.get("type") else []


def block_to_markdown(block: dict[str, Any], indent: str = "") -> list[str]:
    """Render one block (and its children) as markdown lines."""
    kind = block.get("type")
    body = block.get(kind) if isinstance(kind, str) else None
    body = body if isinstance(body, dict) else {}
    text = rich_text(body.get("rich_text"))
    lines: list[str] = []

    if kind in HEADING_LEVELS and text:
        lines.append(f"{'#' * HEADING_LEVELS[kind]} {text}")
    elif kind == "paragraph" and text:
        lines.append(text)
    elif kind == "quote" and text:
        lines.append(f"> {text}")
    elif kind == "callout" and text:
        lines.append(f"> {text}")
    elif kind == "bulleted_list_item" and text:
        lines.append(f"{indent}- {text}")
    elif kind == "numbered_list_item" and text:
        lines.append(f"{indent}1. {text}")
    elif kind == "to_do" and text:
        mark = "x" if body.get("checked") else " "
        lines.append(f"{indent}- [{mark}] {text}")
    elif kind == "code" and text:
        language = body.get("language") or ""
        lines.extend([f"```{language}".rstrip(), text, "```"])
    elif kind == "divider":
        lines.append("---")
    elif kind == "table_row":
        cells = body.get("cells") or []
        lines.append("| " + " | ".join(rich_text(cell) for cell in cells) + " |")

    child_indent = indent + "  " if kind in ("bulleted_list_item", "numbered_list_item") else indent
    for child in blocks_of(block.get("children")):
        lines.extend(block_to_markdown(child, child_indent))
    return lines


def slugify(title: str, fallback: str = "notion-page") -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug or fallback


def description_from(lines: list[str]) -> str:
    for line in lines:
        candidate = line.strip().lstrip("#>-*0123456789. ").strip()
        if not candidate:
            continue
        if len(candidate) <= 160:
            return candidate
        truncated = candidate[:160].rsplit(" ", 1)[0].rstrip(" ,.;:")
        return f"{truncated}…"
    return "Notion page imported for this skill"


def render(payload: Any, title_override: str | None) -> tuple[str, str]:
    blocks = blocks_of(payload)
    lines: list[str] = []
    for block in blocks:
        lines.extend(block_to_markdown(block))
    title = title_override or (plain_title(payload) if isinstance(payload, dict) else None) or "Notion page"
    body = "\n\n".join(line for line in lines if line.strip()).strip()
    frontmatter = "\n".join(
        [
            "---",
            f"name: {slugify(title)}",
            f"description: {json.dumps(description_from(body.splitlines()), ensure_ascii=False)}",
            "source: notion",
            "---",
        ]
    )
    return title, f"{frontmatter}\n\n# {title}\n\n{body}\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--input", help="JSON file returned by the Notion MCP tool (default: stdin)")
    parser.add_argument("--output", help="markdown file to write (default: stdout)")
    parser.add_argument("--title", help="override the page title")
    args = parser.parse_args()

    raw = Path(args.input).read_text() if args.input else sys.stdin.read()
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as error:
        print(f"process.py: invalid JSON: {error}", file=sys.stderr)
        return 1

    title, markdown = render(payload, args.title)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(markdown)
        print(f"wrote {output} ({len(markdown)} bytes) for {title!r}")
    else:
        print(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
