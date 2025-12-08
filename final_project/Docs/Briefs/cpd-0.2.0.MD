# CPD-0.2.0 Model Alignment Brief

Date: 2025-12-07
Version: 0.2.0
Authors: Glen Salcido

---

## Purpose

Summarize the alignment of Django models in the Telehealth-Lite West Texas project to the Product Requirement Document (PRD) and outline the impact on project scope, data structure, and pilot readiness.

---

## Scope

- Portal app: Patient, Provider, Appointment, SymptomIntake, Evidence models
- Analytics app: UsageStat, SatisfactionReport models
- Admin registration for all new models
- Database migration to support new fields and relationships

---

## Key Changes

- Added Patient and Provider models to support user and clinic data
- Expanded Appointment model to link Patient, Provider, symptoms, triage, and evidence
- Introduced SymptomIntake for AI-assisted triage and Evidence for compliance/citations
- Enhanced UsageStat for session and compliance tracking
- Added SatisfactionReport for pilot feedback and exportable reports
- Registered all models in Django admin for management and reporting

---

## Impact

- Enables direct traceability to PRD functional requirements
- Supports pilot success metrics: adoption, satisfaction, compliance
- Facilitates admin management and future analytics/reporting
- Requires database migration; recommend clean DB for pilot or migration defaults

---

## Next Steps

- Populate initial data for pilot clinics, providers, and patients
- Develop views, URLs, and templates for user workflows
- Implement AI triage logic and evidence drawer features
- Update documentation and test plans

---

## References

- PRD: ../PDR.MD
- ADR: ../ADR/adr-0.2.0-align-models-prd.md
- Django documentation

---

