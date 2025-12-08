# ADR 0.7.0 – Data Model and Fixture Updates

## Status
Accepted – December 7, 2025

## Context
Recent work focused on aligning the Django data models, admin, and fixtures for rubric compliance and successful data loading. The project encountered JSON syntax errors, missing models, and field mismatches between the fixture and codebase. These were resolved through iterative patching, model updates, and admin configuration.

## Decision
- Patched and validated `initial_data.json` for correct JSON structure and model references.
- Added missing `Triage` model to `portal/models.py` to match fixture data.
- Updated `Evidence` model to include `title`, `description`, `file`, and `created_at` fields, removing legacy fields.
- Synced migrations and applied one-off defaults for new non-nullable fields.
- Updated `portal/admin.py` to match new model fields for `Evidence`.
- Successfully loaded fixture data with `python manage.py loaddata`.
- Improved README with deployment instructions, blog access guide, and rubric compliance notes.

## Consequences
- All sample data loads without errors, supporting demo and rubric validation.
- Models and admin are fully aligned with the fixture and rubric requirements.
- Documentation is clear for reviewers and instructors.
- The project is ready for final review and grading.

---
