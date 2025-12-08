# ADR-0.2.0 Align Models to PRD

Date: 2025-12-07  
Status: Accepted  
Version: 0.2  
Authors: Glen Salcido  
Reviewers: TBD  
Supersedes or amends: ADR-0.1.1-django

---

## Links and traceability

PRD link: ../PDR.MD  
Scope IDs from PRD: F-001, F-002, F-003, F-004, F-005, NF-001, NF-002  
Functional requirements: FR-F-001-1, FR-F-002-1, FR-F-003-1, FR-F-004-1, FR-F-005-1  
Related issues or PRs: #model-update, #admin-registration

---

## Intent and scope

Align Django models in portal and analytics apps to match the functional requirements and MVP features described in the PRD for Telehealth-Lite West Texas.  
In scope: Patient, Provider, Appointment, SymptomIntake, Evidence, UsageStat, SatisfactionReport models and admin registration.  
Out of scope: EHR integration, advanced AI diagnostics, broadband upgrades, gamified features.

---

## Problem and forces

- Existing models did not fully reflect PRD MVP features (patient, provider, triage, evidence, analytics, satisfaction).
- Need for traceable, testable data structures to support pilot goals and success metrics.
- Tradeoffs: database migration complexity, backward compatibility, admin usability, extensibility for future features.
- Assumptions: New pilot, minimal legacy data, SQLite for dev, Django admin for management.

---

## Options considered

- **A)** Expand models to match PRD (chosen)
  - Pros: Direct PRD traceability, supports all MVP features, easy admin management
  - Cons: Requires migration, breaks backward compatibility with old Appointment rows
  - Satisfies: All MVP functional requirements
- **B)** Keep minimal models, add features later
  - Pros: Simpler migration, less initial work
  - Cons: Delays PRD alignment, risks scope creep
- **C)** Use external EHR or analytics platform
  - Pros: Offloads complexity
  - Cons: Out of scope for MVP, not feasible for pilot

---

## Decision

We choose **A** (expand models to match PRD) because it enables direct traceability to PRD features, supports pilot success metrics, and is extensible for future needs.  
Decision drivers ranked: D1 - PRD traceability, D2 - MVP feature coverage, D3 - admin usability.

---

## Consequences

Positive  
- Models now support all MVP features and analytics
- Admin can manage all key entities
- Data is structured for future reporting and compliance

Negative and risks  
- Migration complexity (existing Appointment rows need default Patient/Provider)
- Potential for admin clutter if not filtered

Mitigations  
- Recommend clean DB for pilot, or provide migration defaults
- Use admin filters and search fields

---

## Requirements binding

- FR-F-001-1: Patient model with name, contact, digital literacy
- FR-F-002-1: Provider model with name, specialty, clinic
- FR-F-003-1: Appointment links patient, provider, symptoms, triage, evidence
- FR-F-004-1: SymptomIntake model for AI triage
- FR-F-005-1: Evidence model for compliance/citations
- NF-001: Analytics models for usage, satisfaction, compliance

---

## Acceptance criteria snapshot

- AC1: Admin can create/manage Patient, Provider, Appointment, SymptomIntake, Evidence, UsageStat, SatisfactionReport
- AC2: Migrations succeed and tables are created
- AC3: Data can be entered and exported for pilot reporting

Evidence to collect  
- Admin screenshots, migration logs, sample data exports

---

## Implementation outline

Plan  
- Step 1: Update models in portal and analytics apps
- Step 2: Register new models in admin.py
- Step 3: Run makemigrations and migrate
- Step 4: Document changes in ADR and README

Denied paths  
- No legacy Appointment rows without Patient/Provider
- No EHR integration for MVP

Artifacts to update  
- portal/models.py, portal/admin.py, analytics/models.py, analytics/admin.py, migrations, README, ADR

---

## Test plan and invariants

Invariants  
- INV-1: All models have required fields per PRD
- INV-2: Admin registration works for all models

Unit tests  
- Add/Update tests for model creation and admin registration

---

## Documentation updates

- Update README to reflect new models
- Add ADR for model alignment
- Note migration steps in docs

---

## Rollback and contingency

Rollback trigger  
- Migration fails, admin errors, pilot requirements change

Rollback steps  
- git revert model/admin changes
- Restore old DB if needed

Data and config safety  
- Backup DB before migration
- Use feature branches for changes

---

## Attestation plan

Human witness  
- Glen Salcido to attest via commit and admin screenshots

Attestation record  
- Commit hash to cite, screenshots in docs/attestations/ADR-0.2.0.md

---

## Checklist seed

- [x] Traceability fields complete (PRD link, F-/FR-/NF-/OPS-/DOC-)
- [x] Decision and drivers documented
- [x] Requirements binding lists testable behaviors
- [x] Acceptance criteria snapshot defined
- [x] Implementation steps and denied paths listed
- [x] Tests named with files and invariants specified
- [x] Docs updates and changelog listed
- [x] Rollback trigger and steps documented
- [x] Attestation plan recorded

---

## References

- PRD ../PDR.MD
- ADR-0.1.1-django
- Django docs on models, admin, migrations

