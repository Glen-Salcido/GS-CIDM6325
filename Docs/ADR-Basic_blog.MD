# ADR-0001: Simple Blog Page for Telehealth-Lite Project

Date: 2025-10-19  
Status: Proposed  
Version: 0.1  
Authors: Glen Salcido  
Reviewers: TODO  
Supersedes or amends: ADR-____ (optional)

---

## Links and traceability

PRD link: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\PDR.MD  
Scope IDs from PRD: F-001 (Patient Portal content), DOC-001 (Documentation deliverable), OPS-001 (Low-bandwidth assets)  
Functional requirements: FR-F-001 (patient-facing information pages), FR-F-002 (lightweight static pages)  
Related issues or PRs: TBD

---

## Intent and scope

Create and ship a minimal, accessible, low-bandwidth "Blog / News" page within the Telehealth-Lite patient portal to host project updates, deployment notes, and brief educational posts. The page is a simple list of posts with a single-post detail view, Markdown-backed content stored as files or simple models, and lightweight templates optimized for slow connections.

In scope:
- Add simple blog views, urls, templates, and minimal model (or flat-file rendering) in the existing Django project.
- Add administrative ability to create/edit posts (Django admin or markdown files).
- Ensure pages are mobile-friendly and WCAG AA conscious, and optimized for low bandwidth.

Out of scope:
- Full CMS features (rich media uploads, comments, tagging, search indexing).
- Heavy client-side frameworks; no single-page-app work.
- Integration with external publishing platforms.

---

## Problem and forces

- Problem: Project needs a low-effort channel to publish updates, instructions, and static educational content for rural users and stakeholders without adding operational complexity.
- Forces:
  - Low-bandwidth constraint — pages must be lightweight.
  - Team skill level — prefer simple Django-native approaches.
  - Security & privacy — content must not expose PHI.
  - Speed to deliver — MVP within pilot cycles.
- Constraints: Must integrate with existing Django app, run on current hosting, and be maintainable by a small team.

---

## Options considered

- A) Simple Django app with Post model (title, slug, excerpt, body, published_at)
  - Pros: familiar, searchable, manageable via admin, extensible.
  - Cons: requires migrations and DB usage.
  - Notes: Satisfies FR-F-001 and FR-F-002.

- B) Flat-file Markdown posts rendered at request
  - Pros: zero migrations, simple git-backed content, easier review workflow.
  - Cons: editing requires repo access or separate editor; pagination less dynamic.
  - Notes: Strong for low-bandwidth and simple ops (DOC-001).

- C) External headless CMS (eg. Netlify CMS)
  - Pros: non-developer editing, richer features.
  - Cons: additional hosting/integration, complexity, possible cost.
  - Notes: Not aligned with MVP pilot timeline.

---

## Decision

We choose Option A (Simple Django Post model) with an optional flat-file importer (B) for initial content because it balances manageability via admin, extensibility, and quick developer delivery. Flat-file content can be imported or kept for editorial drafts in Git.

Decision drivers ranked: D1 speed-to-MVP, D2 minimal operational complexity, D3 low-bandwidth rendering.

---

## Consequences

Positive
- Editors can add content via Django admin quickly.
- Lightweight templates meet low-bandwidth needs.
- Content is version-controlled via migrations and DB backups.

Negative and risks
- Requires a small DB migration and admin training.
- Risk of accidental PHI publishing — mitigated by editorial checklist.

Mitigations
- Add publishing checklist in admin or pre-publish review step.
- Provide a flat-file import/export to keep authoritative drafts in Git.

---

## Requirements binding

- FR-F-001-1 Patient-facing blog index lists published items (title, date, 0–2 line excerpt). (Trace FR-F-001)
- FR-F-001-2 Single-post view renders accessible HTML from Markdown with no external JS dependencies. (Trace FR-F-001, OPS-001)
- DOC-001 Documentation: docs/blog.md with editorial workflow and accessibility checklist.
- OPS-001 Pages must load under 1s on target slow network (verified by simple Lighthouse or curl/ttfb sample).

---

## Acceptance criteria snapshot

- AC1 Index page accessible at /blog/ and returns HTTP 200 for anonymous users.
- AC2 Single post pages render Markdown-to-HTML without external CDN dependencies.
- AC3 Admin can create/edit/publish posts and unpublished posts are not visible to anonymous users.
- AC4 Static assets for blog pages are below 150KB total (HTML + minimal CSS).

Evidence to collect
- URLs to /blog/ and /blog/<slug>/, test server logs, curl output with content-length, admin screenshots.

---

## Implementation outline

Plan
- Step 1: Create a new Django app or extend existing myblog app with Post model:
  - fields: title, slug (unique), excerpt, body_markdown, published_at, is_published, created_by.
- Step 2: Add migrations, register Post in admin with publish workflow.
- Step 3: Add views: BlogIndexView (ListView) and BlogDetailView (DetailView). Render Markdown server-side (python-markdown or markdown2) and sanitize output.
- Step 4: Add URLs: /blog/ and /blog/<slug>/ and minimal templates (responsive, semantic markup).
- Step 5: Add tests (unit and template), docs/docs/blog.md with editorial & accessibility checklist.
- Step 6: Optional: provide management command to import flat-file markdown posts from docs/blog_posts/.

Denied paths
- Using heavy front-end frameworks or client-side rendering for the MVP.
- Storing PHI in posts.

Artifacts to update
- myblog/models.py, myblog/views.py, myblog/urls.py, myblog/templates/myblog/blog_index.html, blog_detail.html
- docs/blog.md, README
- migrations/, tests/test_blog.py

---

## Test plan and invariants

Invariants
- INV-1 Only posts with is_published=True and published_at <= now are visible to anonymous users.
- INV-2 Rendered HTML contains no <script> tags and is sanitized.

Unit tests
- tests/test_models.py: Post slug uniqueness and publish flag behavior.
- tests/test_views.py: index and detail status codes, content presence.
- tests/test_rendering.py: markdown -> sanitized HTML conversion.

Behavioral tests
- Manual QA: access pages on simulated slow connection, confirm readability and accessibility.

Performance and accessibility checks
- Run Lighthouse or axe for one sample post; confirm basic WCAG AA contrast and semantic markup.

---

## Documentation updates

- docs/blog.md: editorial workflow, publishing checklist, how to add content via admin and via flat-file import.
- README: how to run blog locally and run migrations.
- CHANGELOG: add entry for blog feature.

---

## Rollback and contingency

Rollback trigger
- Observable condition: repeated accidental PHI exposure, performance regression > 20% on pages, or security issues from Markdown rendering.

Rollback steps
- git revert migration commit(s) and code change commits or set is_published=False for recent posts; re-deploy.
- Disable blog URL patterns temporarily and inform stakeholders.

Data and config safety
- Back up DB before migration; use feature flag (settings.BLOG_ENABLED) to disable quickly.

---

## Attestation plan

Human witness
- Editor or reviewer signs off on first three published posts using the editorial checklist.

Attestation record
- Commit hashes for initial implementation and migration.
- Path to proof: docs/attestations/ADR-0001.md (includes screenshots, curl output).

---

## Checklist seed

- [ ] Traceability fields complete (PRD link, F-/FR-/NF-/OPS-/DOC-)  
- [ ] Decision and drivers documented  
- [ ] Requirements binding lists testable behaviors  
- [ ] Acceptance criteria snapshot defined  
- [ ] Implementation steps and denied paths listed  
- [ ] Tests named with files and invariants specified  
- [ ] Docs updates and changelog listed  
- [ ] Rollback trigger and steps documented  
- [ ] Attestation plan recorded

---

## References

- PDR: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\PDR.MD  
- Project pitch: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\ProjectPitch.MD  
- Python-Markdown: https://python-markdown.github.io/ (suggested)

---

## Usage notes

- Implement as part of the myblog app in the repo root; favor server-side Markdown rendering and sanitization.
- Start with the simple model approach and allow flat-file import for editorial drafts.