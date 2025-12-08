# ADR-0.1.1: Final Project Feature Set and Scoring

Date: 2025-12-07  
Status: Proposed  
Version: 0.1.1  
Authors: Glen Salcido  
Reviewers: TODO  
Supersedes or amends: ADR-0001 (if applicable)

---

## Links and traceability

- PRD link: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\final_project\final_project_rubric.md
- Scope IDs: See rubric for Baseline, Good, Better, Best features
- Functional requirements: As mapped in rubric and project README
- Related issues or PRs: TBD

---

## Intent and scope

This ADR documents the feature selection and scoring approach for the final project, based on the course rubric. The goal is to ensure the project meets all Baseline requirements and selects a mix of Good, Better, and Best features to achieve a high score, while maintaining clarity, maintainability, and alignment with project goals.

In scope:
- Implement all Baseline features as defined in the rubric
- Select and implement at least 4 Good, 2 Better, and 1 Best features
- Clearly document which features are implemented in the README
- Ensure features are traceable to rubric topics and project requirements

Out of scope:
- Features not required by the rubric or not aligned with project goals
- Unnecessary complexity or deviation from maintainable Django practices

---

## Problem and forces

- Problem: The final project must demonstrate a breadth and depth of Django knowledge, mapped to the rubric, to achieve a high grade and serve as a portfolio-quality artifact.
- Forces:
  - Rubric compliance: Must meet Baseline and selected advanced features
  - Project relevance: Features should serve the app's purpose and user needs
  - Maintainability: Avoid overengineering or unnecessary complexity
  - Documentation: Clear mapping of features to rubric and codebase
- Constraints: Must be implemented in Django 4.2+ and documented in the README

---

## Options considered

- A) Implement only Baseline features
  - Pros: Simpler, less risk
  - Cons: Only meets minimum requirements, lower grade
- B) Implement Baseline + Good/Better/Best features as per rubric
  - Pros: Higher grade, more robust and feature-rich app, better learning
  - Cons: More work, requires careful planning and documentation
- C) Attempt all possible features
  - Pros: Maximum coverage
  - Cons: Risk of incomplete or buggy implementation, loss of focus

---

## Decision

We choose Option B: Implement all Baseline features and select a balanced set of Good, Better, and Best features that align with the project’s goals and can be completed and documented to a high standard. This approach maximizes learning, project value, and grading potential while maintaining focus and quality.

Decision drivers ranked: D1 rubric compliance, D2 project relevance, D3 maintainability, D4 documentation clarity.

---

## Consequences

Positive:
- Project will be well-aligned with grading rubric and course objectives
- Clear documentation of feature selection and implementation
- Higher likelihood of a strong grade and portfolio-ready project

Negative and risks:
- Increased workload and complexity
- Risk of incomplete features if scope is not managed

Mitigations:
- Prioritize features that best serve the project and are feasible
- Use checklists and traceability in README and docs

---

## Requirements binding

- All Baseline features from rubric implemented and tested
- At least 4 Good, 2 Better, 1 Best features implemented and documented
- README includes a table or checklist mapping features to rubric
- Code and documentation updated to reflect feature set

---

## Acceptance criteria snapshot

- AC1: All Baseline features are present and functional
- AC2: Selected Good, Better, Best features are implemented and documented
- AC3: README clearly identifies and explains each feature and its rubric mapping
- AC4: Project passes all tests and manual QA for selected features

Evidence to collect:
- README feature checklist
- Screenshots or logs of feature usage
- Test results for implemented features

---

## Implementation outline

Plan:
1. Review rubric and select features to implement (document in README)
2. Implement Baseline features (models, views, templates, admin, etc.)
3. Implement selected Good, Better, Best features
4. Update README with feature mapping and evidence
5. Test all features and collect evidence for submission

Artifacts to update:
- README.md, code files for features, tests, documentation

---

## Test plan and invariants

- All implemented features are covered by unit or integration tests
- Manual QA for advanced features (screenshots, logs)
- README and docs updated with evidence and mapping

---

## Documentation updates

- README: feature checklist and rubric mapping
- Docs: implementation notes, test results, evidence

---

## Rollback and contingency

- If a selected feature cannot be completed, replace with another from the same rubric category
- Document any changes in README and ADR

---

## Attestation plan

- Reviewer or instructor verifies feature checklist and evidence
- Commit hashes and PRs recorded for traceability

---

## Checklist seed

- [ ] Baseline features implemented and tested
- [ ] Good/Better/Best features selected, implemented, and documented
- [ ] README updated with feature mapping
- [ ] Tests and evidence collected
- [ ] ADR and docs updated

---

## References

- Final project rubric: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\final_project\final_project_rubric.md
- Project requirements and PRD
- Previous ADRs and implementation docs

---
