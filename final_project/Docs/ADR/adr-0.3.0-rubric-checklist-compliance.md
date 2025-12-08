# ADR-0.3.0 Rubric Checklist Compliance

Date: 2025-12-07
Status: Accepted
Version: 0.3
Authors: Glen Salcido
Reviewers: TBD
Supersedes or amends: ADR-0.2.0-align-models-prd

---

## Links and traceability

Rubric link: ../final_project_rubric.md
Scope IDs: Baseline, Good, Better, Best features
Related issues or PRs: #rubric-checklist, #documentation

---

## Intent and scope

Document the implementation and tracking of rubric-aligned features (Baseline, Good, Better, Best) in the project README. Ensure all required and selected features are visible and traceable for evaluation.

In scope: Checklist creation, README documentation, feature mapping
Out of scope: Feature implementation details (covered in other ADRs)

---

## Problem and forces

- Need to demonstrate rubric compliance for grading and transparency
- Checklist must be clear, up-to-date, and easy to audit
- Tradeoff: Manual tracking vs. automated reporting

---

## Options considered

- **A)** Add a markdown checklist to README (chosen)
  - Pros: Simple, visible, easy to update
  - Cons: Manual updates required
- **B)** Use automated tools/scripts to track features
  - Pros: Reduces manual work
  - Cons: Adds complexity, may miss context

---

## Decision

We choose **A** (markdown checklist in README) for its simplicity and clarity. It allows reviewers and the project owner to easily track progress and compliance.

---

## Consequences

Positive
- Rubric compliance is transparent and auditable
- Easy for reviewers to verify feature coverage

Negative and risks
- Manual updates may lag behind code changes

Mitigations
- Regularly review and update checklist as features are implemented

---

## Requirements binding

- All Baseline features must be checked off
- At least 4 Good, 2 Better, 1 Best features must be checked off and documented

---

## Acceptance criteria snapshot

- AC1: README contains rubric-aligned checklist
- AC2: Checklist is updated as features are implemented
- AC3: Selected Good/Better/Best features are documented

Evidence to collect
- README screenshots, commit history

---

## Implementation outline

- Step 1: Create checklist in README
- Step 2: Update checklist as features are completed
- Step 3: Document selected features for Good/Better/Best

Denied paths
- No automated checklist tools for this phase

Artifacts to update
- README.md
- ADRs

---

## Test plan and invariants

- INV-1: Checklist is present in README
- INV-2: Checklist matches implemented features

---

## Documentation updates

- Update README with checklist and feature documentation
- Reference ADR in project documentation

---

## Rollback and contingency

Rollback trigger
- Checklist is missing or incomplete

Rollback steps
- Restore previous README version

Data and config safety
- Use version control for all documentation changes

---

## Attestation plan

Human witness
- Glen Salcido to attest via commit and README review

Attestation record
- Commit hash, README screenshot

---

## Checklist seed

- [x] Checklist created in README
- [x] Baseline features checked off
- [ ] Good/Better/Best features checked off as implemented
- [x] ADR created for checklist compliance

---

## References

- final_project_rubric.md
- README.md
- Previous ADRs
