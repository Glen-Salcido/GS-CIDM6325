## Final Project Rubric Checklist
This checklist was created to keep myself in line with the final project rubric. 

### Baseline (Required)
- [x] Web request/response lifecycle
- [x] DNS → IP → HTTP context
- [x] HTTP methods & headers
- [x] WSGI integration
- [x] Django URLs and views
- [x] Django setup (venv, startproject)
- [x] URLconf basics: path()/urlpatterns
- [x] Route converters (<int:>, <slug:>)
- [x] Ordering/specificity of patterns
- [x] Function-Based Views (FBV)
- [x] HttpRequest/HttpResponse usage
- [x] TEMPLATES settings & loaders
- [x] Rendering from views (render)
- [x] Form classes: fields → HTML
- [x] GET vs POST, bound forms, is_valid()
- [x] Define models and fields
- [x] Migrations (makemigrations/migrate)
- [x] Enable admin and register models
- [x] App config and structure
- [x] Login/logout flow
- [x] What middleware is and order
- [x] STATIC_URL and finders
- [x] Django TestCase basics
- [x] Env vars and secret settings
- [x] DEBUG=False, ALLOWED_HOSTS hygiene
- [x] MEDIA_URL/ROOT and uploads
- [x] Use built-in manage.py commands
- [x] Paginate heavy lists
- [x] CSRF, XSS, and input sanitizing
- [x] Logging and error pages
- [x] Use request.session safely
- [x] Settings and configuration

### Good (Pick at least 4)
- [x] Named URLs & reversing (reverse, {% url %})
- [x] Intro to CBVs and Generic CBVs (ListView, DetailView)
- [x] Templates: Inheritance with {% extends %}, {% block %}, {% include %}
- [x] Forms: FormView with success redirect and CSRF
- [x] include() and namespacing (app_name)
- [x] DTL variables, filters, tags
- [x] {% include %} and partials
- [x] ModelAdmin list/search/filter
- [x] URLs/templates/static per app
- [x] GET vs POST, bound forms, is_valid()
- [ ] Static/media hosting plan
- [ ] RequestFactory, assertTemplateUsed

### Better (Pick at least 2)
- [x] Templates: Custom tag/filter and built-in helpers
- [x] Forms/CRUD: ModelForm mapping 1:1 to a model
- [x] re_path() and regex routes
- [x] View decorators (auth, cache, etc.)
- [x] Organizing view code for clarity
    - Views in `myblog/views.py` are grouped by section (utilities, public, staff-only CRUD), with clear section headers and standardized docstrings for each function. See [ADR 0.6.0](Docs/ADR/adr-0.6.0-view-organization.md) and [CPD 0.6.0](Docs/Briefs/cpd-0.6.0.md).
- [ ] Custom managers/QuerySet methods
- [ ] Aggregation/annotations
- [ ] Inlines and fieldsets
- [ ] Custom actions/export
- [ ] Whitenoise (no CDN) setup
- [ ] Factories/fixtures, coverage
- [ ] Efficient queries (select_related)
- [ ] DB indexes and EXPLAIN basics
- [ ] HTTPS + SECURE_* settings
- [ ] Rate limiting/CAPTCHA on auth forms
- [ ] Compose settings (base/local/prod)
- [ ] Validation (type/size), thumbnails
- [ ] Antivirus/scan pipeline for uploads
- [ ] Options, logging, idempotency
- [ ] Caching (per-view/low-level)
- [ ] Profiling (CPU/mem); query budgets
- [ ] Observability (logs, health checks)
- [ ] Zero-downtime migration strategy
- [ ] Signals/wiring within app

### Best (Pick at least 1)
- [x] Performance/Security/Deploy: Add simple caching for a list view, or observability (basic logs/health check), or HTTPS-secure settings
- [x] Template overrides/theming
- [ ] Packaging/releasing an app
- [ ] SSO/social auth integration
- [ ] CDN integration/versioning
- [ ] Infra as Code and blue/green
- [ ] Rollback + post-deploy smoke tests
- [ ] Security flags/expiry policy
- [ ] Privacy: minimize PII in session
- [ ] Distributed tracing (OpenTelemetry)

---

**Instructions:**
- Check off each item as you implement it in your project.
- Document which Good, Better, Best features you selected in your README.
- Use this checklist to guide your development and ensure rubric compliance.


