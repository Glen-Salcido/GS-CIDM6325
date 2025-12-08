# ADR-0.5.0: Template & URL Structure Alignment

Date: 2025-12-07  
Status: Accepted  
Version: 0.5  
Authors: Glen Salcido  
Reviewers: TODO

---

## Links and traceability

PRD link: blog_site_prd.md, Checklist.md  
Scope IDs from PRD: F-005, DOC-003  
Functional requirements: FR-F-005, DOC-003  
Related issues or PRs: README.md, rubric checklist

---

## Intent and scope

Align template inheritance, directory structure, and root URL mapping for usability and rubric compliance. In scope: template inheritance, directory structure, root URL mapping. Out of scope: multi-site routing, advanced theming.

---

## Problem and forces

- Need for clear, maintainable template structure and root URL usability.
- Tradeoffs: balancing Django conventions with rubric requirements.
- Constraints: Django template loader, project directory layout.

---

## Options considered

- **A)** Use a single template directory per app (chosen)
- **B)** Flatten all templates into one directory (not chosen)

---

## Decision

Adopted Django best practices for template inheritance and directory structure, and mapped root URL to blog index for usability.

---

## Consequences

- Templates are easy to find and extend.
- Root URL is user-friendly and rubric-compliant.
