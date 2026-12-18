import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
