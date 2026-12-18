# Writing Clear RFCs and Architecture Decision Records (ADRs) (Viết tài liệu RFC và nhật ký quyết định kiến trúc (ADR) rõ ràng)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-rfc-adr-architecture-decisions` | **License:** MIT

- **EN:** Drafts structured Request for Comments (RFC) proposals and immutable Architecture Decision Records (ADRs) to align product and engineering on technical trade-offs, system boundaries, and long-term architectural rationale.
- **VI:** **Viết tài liệu RFC và nhật ký quyết định kiến trúc (ADR) rõ ràng** - Soạn thảo đề xuất RFC có cấu trúc và bản ghi quyết định kiến trúc (ADR) bất biến giúp đội sản phẩm và kỹ thuật thống nhất về đánh đổi công nghệ, ranh giới hệ thống và lý do thiết kế dài hạn.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Clear RFCs and Architecture Decision Records (ADRs)** (**Viết tài liệu RFC và nhật ký quyết định kiến trúc (ADR) rõ ràng**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Proposing a cross-cutting technical change, new data model, API contract, or third-party vendor integration.
- Needing async written alignment across multiple engineering squads before writing production code.
- Recording why a major architectural choice was made so future teams understand the constraints and trade-offs.
- Comparing 2 to 3 concrete technical options with explicit cost, latency, and migration implications.

**Sample Prompts (EN / VI):**
- *"Use `pmg-rfc-adr-architecture-decisions` to execute Writing Clear RFCs and Architecture Decision Records (ADRs) for my current project."*
- *"Áp dụng skill `pmg-rfc-adr-architecture-decisions` (Viết tài liệu RFC và nhật ký quyết định kiến trúc (ADR) rõ ràng) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Clear RFCs and Architecture Decision Records (ADRs)."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Use RFCs to invite feedback before a decision is made; use ADRs to record the final decision immutably afterward.
- Always evaluate at least two viable alternatives, including 'do nothing' or incremental evolution.
- Make non-functional trade-offs explicit: latency, cost, operational complexity, security, and reversibility.
- Keep documents concise and scannable so reviewers can leave high-signal comments within a defined review window.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Problem & Decision Scope** | What technical or product constraint triggered this proposal and what systems are affected. |
| **Proposed Solution & Alternatives** | Recommended approach plus at least 1 to 2 alternative options considered. |
| **Constraints & Scale Targets** | Expected QPS, data volume, SLA/latency budgets, compliance rules, and team skill constraints. |
| **Reviewers & Decision Deadline** | Named approvers, consulted teams, and the target date for locking the decision. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Problem & Decision Scope": "<What technical or product constraint triggered t>",
  "Proposed Solution & Alternatives": "<Recommended approach plus at least 1 to 2 altern>",
  "Constraints & Scale Targets": "<Expected QPS, data volume, SLA/latency budgets, >",
  "Reviewers & Decision Deadline": "<Named approvers, consulted teams, and the target>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Frame Context and Decision Drivers
  - Summarize the problem, relevant PRD/business drivers, and hard constraints in under half a page.
  - List the explicit evaluation criteria (e.g., p99 latency < 100ms, zero-downtime migration, < $500/mo infra).

### Step 2: Detail the Proposal and Alternatives
  - Describe the recommended architecture with a simple data-flow or sequence diagram and API/schema sketch.
  - Compare the proposal against 2 alternatives in a pros/cons/cost matrix so trade-offs are objective.

### Step 3: Assess Risks, Rollout, and Reversibility
  - Document failure modes, backward-compatibility strategy, observability needs, and rollback plan.
  - Classify the decision as a one-way door (hard to reverse) or two-way door (easy to reverse).

### Step 4: Run Time-Boxed Async RFC Review
  - Share the RFC with a clear review deadline (e.g., 3 to 5 business days) and ask reviewers to tag comments as [Blocking] or [Nit].
  - Hold a short 25-minute sync only if unresolved [Blocking] disagreements remain at the deadline.

### Step 5: Publish the Final ADR
  - Create a numbered ADR (`ADR-NNNN-short-title.md`) with Status (`Accepted`, `Superseded`), Context, Decision, and Consequences.
  - Commit the ADR to the repository's `docs/adr/` directory and link it from the originating RFC and PRD.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- RFC vs. ADR Separation: RFCs are mutable proposals for discussion; ADRs are immutable historical records (never edit an Accepted ADR - write a new one that supersedes it).
- Alternatives Rule: An RFC with only one option is a mandate, not a request for comments.
- Review SLA: Every RFC must state a decision owner and a review close date (default 5 business days).
- Consequences Balance: Every ADR must list both positive outcomes and negative trade-offs or newly incurred tech debt.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing 15-page encyclopedias that nobody reads before the review deadline.
- [!] Presenting a foregone conclusion without genuinely evaluating simpler alternatives.
- [!] Letting RFCs linger in 'Draft' status forever with no decision owner or close date.
- [!] Forgetting to document operational ownership, monitoring, and migration cleanup after rollout.

### Verification Checklist
- [ ] Structured RFC document with Context, Evaluation Criteria, Options Matrix, and Rollback Plan.
- [ ] Time-boxed async review summary with resolved blocking comments.
- [ ] Numbered, immutable ADR (`ADR-XXXX`) committed to version control with Status and Consequences.
- [ ] Updated links between PRD, RFC, ADR, and implementation epic.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-rfc-adr-architecture-decisions.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-rfc-adr-architecture-decisions` (Windows) or `~/.gemini/config/plugins/pmg-rfc-adr-architecture-decisions` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-rfc-adr-architecture-decisions/` into `.agents/skills/pmg-rfc-adr-architecture-decisions` or `.claude/skills/pmg-rfc-adr-architecture-decisions`.

### Repository Layout / Cấu trúc tệp
```text
pmg-rfc-adr-architecture-decisions/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-rfc-adr-architecture-decisions/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
