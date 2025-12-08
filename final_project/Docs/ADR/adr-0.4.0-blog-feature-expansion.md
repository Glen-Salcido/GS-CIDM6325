# ADR-0.4.0: Blog Feature Expansion & Rubric Compliance

Date: 2025-12-07  
Status: Accepted  
Version: 0.4  
Authors: Glen Salcido  
Reviewers: TODO

---

## Links and traceability

PRD link: PDR.MD, blog_site_prd.md  
Scope IDs from PRD: F-002, F-003, F-004, DOC-002, OPS-002  
Functional requirements: FR-F-002, FR-F-003, FR-F-004, DOC-002  
Related issues or PRs: rubric checklist, README.md, Checklist.md

---

## Intent and scope

Expand the blog feature set to meet rubric compliance for Good, Better, and Best items. In scope: ModelForm CRUD, CBVs, FormView, custom template tags, admin theming, caching, regex routes, decorators, and rubric-driven organization. Out of scope: advanced CMS, external integrations.

---

## Problem and forces

- Need to meet rubric requirements for grading and feature completeness.
- Tradeoffs: balancing simplicity, maintainability, and rubric-driven complexity.
- Constraints: Django 5.x, Python 3.12, student project scope.

---

## Options considered

- **A)** Implement all rubric features in a single app (chosen)
- **B)** Split features across multiple apps (not chosen)

---

## Decision

Implemented all rubric-driven features in the blog app, with clear documentation and checklist alignment.

---

## Consequences

- Project is rubric-compliant and ready for review.
- Codebase is organized and features are documented for grading.
