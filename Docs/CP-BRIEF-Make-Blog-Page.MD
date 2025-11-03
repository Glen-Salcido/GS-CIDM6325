# BRIEF (cpb-0.1.6): Implement Blog Index View, URLs, and Template

PRD Anchor
- c:\Users\glens\Documents\WTA&M Masters\Fall 2025\Glen-Salcido\PDR.MD §1–§3 (Patient Portal, low-bandwidth content)

ADR Anchor
- ADR-0001 (Simple Blog Page)

Goal
- Add a minimal, accessible blog index page to the existing Django project: view, URL, and template that list published posts.

Scope (single PR; ≲150 LOC)
- Create a ListView-based index view that shows published posts sorted by published date.
- Add app URL pattern for /blog/ and wire into project urls.py (include).
- Add a lightweight, responsive template (myblog/templates/myblog/blog_index.html) with no external CDN dependencies.

Standards
- Server-side rendering of Markdown (if model stores Markdown) or plain text excerpt.
- No JS frameworks; keep markup semantic and small.
- Respect accessibility (semantic headings, link text, alt where needed).

Files to touch
- myblog/views.py
- myblog/urls.py
- myblog/templates/myblog/blog_index.html
- project root urls.py (include myblog.urls)
- tests/test_views.py (small smoke test)

Migration plan
- None (unless Post model changes are required).

Rollback
- Revert commit(s) that add view/urls/templates.

Acceptance
- Visiting /blog/ returns HTTP 200 and lists published posts.
- Page HTML contains accessible headings and post links.
- Static/CSS additions total < 25KB.

How to Test (local)
1) python -m venv .venv && .venv\Scripts\activate
2) pip install -r requirements.txt
3) python manage.py runserver
4) Visit http://localhost:8000/blog/ or run:
   curl -sS http://127.0.0.1:8000/blog/ | grep -i "<h"

Prompts for Copilot
- Create BlogIndexView (ListView) using Post model with is_published and published_at.
- Add URL pattern path("blog/", BlogIndexView.as_view(), name="blog-index").
- Create simple template listing title, date, and excerpt with accessible markup.