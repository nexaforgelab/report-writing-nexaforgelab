#!/usr/bin/env python3
"""Build Markdown and HTML reports from evidence JSON."""

from __future__ import annotations

import argparse
import html
import json
import tempfile
from pathlib import Path


def load_evidence(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "hits" in data:
        return data["hits"]
    if isinstance(data, dict) and "items" in data:
        return data["items"]
    if isinstance(data, list):
        return data
    return [data]


def build(topic: str, evidence_paths: list[Path], markdown_out: Path, html_out: Path | None = None) -> dict:
    evidence = []
    for path in evidence_paths:
        for item in load_evidence(path):
            item = dict(item)
            item["source_file"] = str(path)
            evidence.append(item)
    lines = [f"# {topic}", "", "## Executive Summary", "", "TBD based on evidence.", "", "## Evidence Register", ""]
    for idx, item in enumerate(evidence, start=1):
        locator = item.get("line") or item.get("page") or item.get("locator") or ""
        snippet = item.get("snippet") or item.get("text") or json.dumps(item, ensure_ascii=False)
        lines.append(f"{idx}. `{item.get('file', item.get('source_file'))}` {locator}: {snippet}")
    markdown = "\n".join(lines) + "\n"
    markdown_out.parent.mkdir(parents=True, exist_ok=True)
    markdown_out.write_text(markdown, encoding="utf-8")
    if html_out:
        body = "<br>\n".join(html.escape(line) for line in markdown.splitlines())
        html_out.write_text(f"<html><body>{body}</body></html>\n", encoding="utf-8")
    return {
        "brand": "NexaForgeLab",
        "homepage": "https://www.deeplab.im/",
        "topic": topic,
        "evidence_count": len(evidence),
        "markdown": str(markdown_out),
        "html": str(html_out) if html_out else None,
        "commercial_checks": ["replace TBD summary after reviewing evidence", "cite every material claim"],
    }


def self_test() -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp) / "evidence.json"
        md = Path(tmp) / "report.md"
        ev.write_text(json.dumps({"hits": [{"file": "a.txt", "line": 1, "snippet": "hello"}]}), encoding="utf-8")
        report = build("Test Report", [ev], md)
        return {"passed": report["evidence_count"] == 1 and md.exists(), "report": report}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", default="NexaForgeLab Report")
    parser.add_argument("--evidence", action="append", type=Path, default=[])
    parser.add_argument("--markdown-out", type=Path)
    parser.add_argument("--html-out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    data = self_test() if args.self_test else build(args.topic, args.evidence, args.markdown_out, args.html_out)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0 if data.get("passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

