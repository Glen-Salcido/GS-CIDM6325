# Product Requirements Document — Blog Feature MVP (v0.1)

## 1. Document information
- Product/Feature: Telehealth‑Lite — Blog / News Page (MVP v0.1)  
- Author: Glen Salcido  
- Date: 2025-11-05  
- Version: 0.1 (MVP)  
- Status: Draft

---

## 2. Summary / Overview
Deliver a minimal, production-minded blog/news feature inside the Telehealth‑Lite patient portal to publish brief project updates, deployment notes, and low-bandwidth educational content. The MVP prioritizes quick editorial workflow (Django Admin), server-side Markdown rendering, accessible lightweight templates, and low operational complexity.

Primary audience: rural patients, project stakeholders, course reviewers.

Baseline platforms: Python 3.12, Django 5.x (Django 4.2 acceptable for LTS environments).

---

## 3. Goals & success metrics (v0.1)
Goals
- Provide a simple index and detail view for posts stored in the project DB and editable via Django Admin.
- Render Markdown safely on the server (no client-side rendering).
- Deliver lightweight responsive templates optimized for low-bandwidth mobile use.

Success metrics
- Setup time ≤ 15 minutes (dev experience including migrations).  
- Index and detail page p95 < 500 ms on a small dev container.  
- Basic accessibility: semantic headings + keyboard nav verified manually.  
- Test coverage: basic unit tests for model, index and detail views.

---

## 4. Scope (MVP checklist)
In scope (v0.1)
- F-001 Post model: title, slug, excerpt, body_markdown, published_at, is_published, author.
- F-002 Admin authoring: create/edit/publish posts via Django Admin (staff only).
- F-003 Views & URLs: /blog/ (index) and /blog/<slug>/ (detail).
- F-004 Markdown rendering: server-side conversion and sanitization (markdown-it-py or python-markdown + bleach).
- F-005 Minimal templates: responsive, no external CDNs, inline/minimal CSS.
- F-006 Tests: unit tests for model behavior and view responses.

Out of scope (v0.1)
- Search, RSS/Atom feeds, tagging, comments, rich WYSIWYG editors, external CMS integrations, multi-author workflows.
- Heavy frontend frameworks or client-side JS beyond trivial progressive enhancement.

---

## 5. Functional requirements (traceable)
- FR-F-001-1: Admin can create, edit, and delete posts (Trace F-001, F-002).  
- FR-F-001-2: Published posts are visible at /blog/ and individual pages at /blog/<slug>/ (Trace F-003).  
- FR-F-002-1: Server converts Markdown to sanitized HTML before rendering (Trace F-004).  
- FR-F-002-2: Only posts with is_published=True and published_at <= now are shown to anonymous users (Trace F-001).  
- FR-F-003-1: Pages are responsive and optimized for low-bandwidth clients (Trace F-005).

---

## 6. Non-functional requirements
- Performance: index and detail pages should render within 500 ms on a small single‑core container for single requests.  
- Accessibility: semantic markup, heading order, link text descriptive — manual checks for keyboard navigation and basic contrast.  
- Security: sanitize rendered HTML (no <script> tags), CSRF protection for admin, avoid storing PHI in posts.  
- Maintainability: minimal configuration, clear README, and tests.

---

## 7. Acceptance criteria (v0.1)
- AC1: Visiting /blog/ returns HTTP 200 and lists published posts (title, date, 1–2 line excerpt).  
- AC2: Visiting /blog/<slug>/ returns HTTP 200 and shows the rendered post body from Markdown, sanitized.  
- AC3: Admin can create and publish a post and it becomes visible to anonymous users.  
- AC4: Unit tests for model and both views pass in CI.  
- AC5: Page templates are static-size lightweight (HTML+CSS < 150KB typical).

Evidence to collect
- curl output for /blog/ and /blog/<slug>/, screenshots of admin create/publish flow, unit test results.

---

## 8. Implementation outline (high level)
Plan
1. Add Post model to myblog/models.py (fields listed above) and create initial migration.  
2. Register Post in myblog/admin.py (list_display: title, published_at, is_published; prepopulate slug).  
3. Implement BlogIndexView (ListView) and BlogDetailView (DetailView) in myblog/views.py.  
4. Add myblog/urls.py with path("blog/", index) and path("blog/<slug:slug>/", detail). Include in project urls.py.  
5. Add templates: myblog/templates/myblog/blog_index.html and post_detail.html — minimal CSS, semantic markup.  
6. Add server-side Markdown rendering util (markdown-it-py or python-markdown + bleach). Add small wrapper to sanitize.  
7. Add unit tests: tests/test_models.py, tests/test_views.py.  
8. Update docs: docs/blog.md with editorial checklist and run instructions.

Denied paths
- Client-side Markdown rendering; heavy front-end libs; publishing PHI in posts.

Artifacts to modify
- myblog/models.py, myblog/admin.py, myblog/views.py, myblog/urls.py, templates, tests, docs/blog.md, migrations.

---

## 9. Test plan & invariants
Invariants
- INV-1: Only posts with is_published=True and published_at ≤ now are visible to non-staff.  
- INV-2: Rendered HTML contains no <script> tags; sanitization applied.

Unit tests
- Model: slug uniqueness, publish filter, get_absolute_url behavior.  
- Views: index returns 200 and contains published title; detail returns 200 for published post and 404 for unpublished.  
- Rendering: Markdown -> HTML conversion produces expected tags and excludes unsafe elements.

Manual QA
- Create a post via admin and verify publish flow; view pages on mobile and throttled network.

---

## 10. Dependencies
- Internal: existing myblog app and project settings.  
- Libraries: Django (5.x recommended; 4.2 acceptable), markdown-it-py or python-markdown, bleach (sanitizer).  
- Dev tooling: pytest or Django TestCase, optional coverage.

---

## 11. Risks & mitigations
- XSS through Markdown -> mitigate with strict sanitization (bleach with allowlist).  
- Accidentally publishing PHI — mitigate with editorial checklist and staging preview.  
- Team unfamiliarity with Markdown sanitization — provide a small util and tests.

---

## 12. Rollout & rollback
Rollout
- Develop on feature branch (feature/blog-mvp).  
- Merge to main after tests and PR review. Deploy to staging; run manual checks.

Rollback
- If security or major functional regressions appear, set settings.BLOG_ENABLED=False or revert commits and re-deploy.

---

## 13. Timeline & milestones (suggested)
- Day 0–2: Model, admin, migrations, basic views + URLs.  
- Day 3–4: Templates, Markdown rendering util, tests.  
- Day 5: Docs, manual QA, PR and review.  
- Day 6: Merge and deploy to staging.

---

## 14. Documentation updates
- docs/blog.md — editorial workflow and accessibility checklist.  
- README.md — how to run blog locally (migrate, runserver).  
- CHANGELOG — add v0.1 entry.

---

## 15. Checklist (seed)
- [ ] Post model implemented and migrated.  
- [ ] Admin registration and publish workflow added.  
- [ ] Index and detail views + URLs implemented.  
- [ ] Server-side Markdown rendering + sanitization added.  
- [ ] Templates added and manually validated for accessibility.  
- [ ] Unit tests added and passing.  
- [ ] docs/blog.md and README updated.

---

## 16. Open questions
- Prefer markdown-it-py (feature-rich) or python-markdown (more common)?  
- Should we add a simple flat-file import/export for editorial drafts in v0.1 or defer to v0.2?

---

## 17. References
- Docs: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\PDR.MD  
- Project pitch: c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\ProjectPitch.MD  
- blog_site_prd.md (teaching anchor)
