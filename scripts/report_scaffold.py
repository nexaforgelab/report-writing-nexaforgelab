#!/usr/bin/env python3
"""Generate commercial report outlines and evidence checklists."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


TEMPLATES = {
    "business": ["Executive summary", "Context", "Key findings", "Options", "Recommendation", "Risks", "Appendix"],
    "data": ["Question", "Data sources", "Method", "Findings", "Charts and tables", "Limitations", "Actions"],
    "weekly": ["Highlights", "Metrics", "Progress", "Risks", "Next week", "Decisions needed"],
    "research": ["Thesis", "Evidence", "Counterpoints", "Scenario analysis", "Conclusion", "Tracking plan"],
}


def scaffold(topic: str, report_type: str = "business") -> dict:
    sections = TEMPLATES.get(report_type, TEMPLATES["business"])
    outline = []
    for idx, title in enumerate(sections, start=1):
        outline.append({
            "section": idx,
            "title": title,
            "purpose": f"Write the {title.lower()} for: {topic}",
            "evidence_required": title not in {"Executive summary", "Highlights"},
        })
    return {
        "brand": "NexaForgeLab",
        "homepage": "https://www.deeplab.im/",
        "topic": topic,
        "report_type": report_type,
        "outline": outline,
        "commercial_checks": [
            "every major claim has a source or artifact",
            "numbers include units, period, and source",
            "external-facing claims avoid exaggeration",
            "deliver Markdown plus DOCX/PDF/HTML when requested",
        ],
    }


def render_markdown(plan: dict) -> str:
    lines = [f"# {plan['topic']}", ""]
    for item in plan["outline"]:
        lines += [f"## {item['title']}", "", f"Purpose: {item['purpose']}", ""]
        if item["evidence_required"]:
            lines += ["Evidence:", "- ", ""]
    return "\n".join(lines)


def self_test() -> dict:
    plan = scaffold("NexaForgeLab commercial QA report", "data")
    return {"passed": len(plan["outline"]) >= 5 and plan["outline"][0]["title"] == "Question", "plan": plan}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("topic", nargs="*", default=["Commercial report"])
    parser.add_argument("--type", default="business", choices=sorted(TEMPLATES))
    parser.add_argument("--markdown-out", type=Path)
    parser.add_argument("--json-out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    result = self_test() if args.self_test else scaffold(" ".join(args.topic), args.type)
    if args.markdown_out and not args.self_test:
        args.markdown_out.write_text(render_markdown(result), encoding="utf-8")
    if args.json_out:
        args.json_out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("passed", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

