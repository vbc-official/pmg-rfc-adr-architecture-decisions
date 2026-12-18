#!/usr/bin/env python3
"""Python runner and input validator for pmg-rfc-adr-architecture-decisions."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "258",
  "slug": "pmg-rfc-adr-architecture-decisions",
  "title": "Writing Clear RFCs and Architecture Decision Records (ADRs)",
  "description": "Drafts structured Request for Comments (RFC) proposals and immutable Architecture Decision Records (ADRs) to align product and engineering on technical trade-offs, system boundaries, and long-term architectural rationale.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Problem & Decision Scope",
      "detail": "What technical or product constraint triggered this proposal and what systems are affected."
    },
    {
      "field": "Proposed Solution & Alternatives",
      "detail": "Recommended approach plus at least 1 to 2 alternative options considered."
    },
    {
      "field": "Constraints & Scale Targets",
      "detail": "Expected QPS, data volume, SLA/latency budgets, compliance rules, and team skill constraints."
    },
    {
      "field": "Reviewers & Decision Deadline",
      "detail": "Named approvers, consulted teams, and the target date for locking the decision."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Frame Context and Decision Drivers",
      "actions": [
        "Summarize the problem, relevant PRD/business drivers, and hard constraints in under half a page.",
        "List the explicit evaluation criteria (e.g., p99 latency < 100ms, zero-downtime migration, < $500/mo infra)."
      ]
    },
    {
      "stepTitle": "Detail the Proposal and Alternatives",
      "actions": [
        "Describe the recommended architecture with a simple data-flow or sequence diagram and API/schema sketch.",
        "Compare the proposal against 2 alternatives in a pros/cons/cost matrix so trade-offs are objective."
      ]
    },
    {
      "stepTitle": "Assess Risks, Rollout, and Reversibility",
      "actions": [
        "Document failure modes, backward-compatibility strategy, observability needs, and rollback plan.",
        "Classify the decision as a one-way door (hard to reverse) or two-way door (easy to reverse)."
      ]
    },
    {
      "stepTitle": "Run Time-Boxed Async RFC Review",
      "actions": [
        "Share the RFC with a clear review deadline (e.g., 3 to 5 business days) and ask reviewers to tag comments as [Blocking] or [Nit].",
        "Hold a short 25-minute sync only if unresolved [Blocking] disagreements remain at the deadline."
      ]
    },
    {
      "stepTitle": "Publish the Final ADR",
      "actions": [
        "Create a numbered ADR (`ADR-NNNN-short-title.md`) with Status (`Accepted`, `Superseded`), Context, Decision, and Consequences.",
        "Commit the ADR to the repository's `docs/adr/` directory and link it from the originating RFC and PRD."
      ]
    }
  ],
  "rules": [
    "RFC vs. ADR Separation: RFCs are mutable proposals for discussion; ADRs are immutable historical records (never edit an Accepted ADR - write a new one that supersedes it).",
    "Alternatives Rule: An RFC with only one option is a mandate, not a request for comments.",
    "Review SLA: Every RFC must state a decision owner and a review close date (default 5 business days).",
    "Consequences Balance: Every ADR must list both positive outcomes and negative trade-offs or newly incurred tech debt."
  ],
  "pitfalls": [
    "Writing 15-page encyclopedias that nobody reads before the review deadline.",
    "Presenting a foregone conclusion without genuinely evaluating simpler alternatives.",
    "Letting RFCs linger in 'Draft' status forever with no decision owner or close date.",
    "Forgetting to document operational ownership, monitoring, and migration cleanup after rollout."
  ],
  "checklist": [
    "Structured RFC document with Context, Evaluation Criteria, Options Matrix, and Rollback Plan.",
    "Time-boxed async review summary with resolved blocking comments.",
    "Numbered, immutable ADR (`ADR-XXXX`) committed to version control with Status and Consequences.",
    "Updated links between PRD, RFC, ADR, and implementation epic."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
