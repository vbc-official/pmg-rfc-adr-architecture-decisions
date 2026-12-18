#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="258"
SKILL_SLUG="pmg-rfc-adr-architecture-decisions"
REPO_URL="https://github.com/vbc-official/pmg-rfc-adr-architecture-decisions.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Problem & Decision Scope" "What technical or product constraint triggered this proposal and what systems are affected."
  printf '  - %s: %s\n' "Proposed Solution & Alternatives" "Recommended approach plus at least 1 to 2 alternative options considered."
  printf '  - %s: %s\n' "Constraints & Scale Targets" "Expected QPS, data volume, SLA/latency budgets, compliance rules, and team skill constraints."
  printf '  - %s: %s\n' "Reviewers & Decision Deadline" "Named approvers, consulted teams, and the target date for locking the decision."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Structured RFC document with Context, Evaluation Criteria, Options Matrix, and Rollback Plan."
  printf '%s\n' "2. [ ] Time-boxed async review summary with resolved blocking comments."
  printf '%s\n' "3. [ ] Numbered, immutable ADR (`ADR-XXXX`) committed to version control with Status and Consequences."
  printf '%s\n' "4. [ ] Updated links between PRD, RFC, ADR, and implementation epic."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
