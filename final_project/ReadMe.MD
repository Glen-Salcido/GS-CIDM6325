# Telehealth-Lite West Texas Final Project

## Author & Course Information

- **Author:** Glen Salcido
- **Course:** CIDM 6325 – Advanced Topics in Information Systems
- **Professor:** Dr. Jeffry Babb
- **Institution:** West Texas A&M University
- **Semester:** Fall 2025

## Citations & AI Usage

- ChatGPT (OpenAI) for project planning, documentation, and code generation
- FCC: www.fcc.gov
- National Rural Health Association: www.ruralhealth.us
- Texas Department of State Health Services: www.dshs.texas.gov
- "The Evolution of Telehealth: Where Have We Been and Where Are We Going?" https://www.ncbi.nlm.nih.gov/books/NBK207141/

## Introduction

This final project delivers a secure, low-bandwidth telehealth platform tailored for rural West Texas. The solution addresses persistent healthcare access barriers, digital literacy gaps, and provider workflow challenges, aiming to improve patient outcomes and provider efficiency.

See [PDR.MD](../PDR.MD) for full context and requirements. See [ProjectPitch.MD](../ProjectPitch.MD) for initial vision and stakeholder analysis.


## Problem Statement

Rural West Texas communities face significant barriers to healthcare, including geographic isolation, physician shortages, limited broadband, and high rates of chronic disease. Patients often travel long distances for basic care, resulting in delayed diagnoses and poor outcomes. Providers struggle to scale telehealth services efficiently, and existing systems lack transparency and rural workflow alignment.

See [PDR.MD](../PDR.MD) and [ProjectPitch.MD](../ProjectPitch.MD) for detailed problem analysis.

## Stakeholders

- Rural patients and families
- Local clinics and healthcare providers
- University health programs
- State and federal agencies (HRSA, grant programs)
- Community navigators and support staff

Stakeholder mapping and engagement strategies are detailed in [ProjectPitch.MD](../ProjectPitch.MD).

## Scope

**In-Scope:**
- Patient portal
- Provider dashboard
- AI triage assistant
- Evidence drawer
- Analytics dashboard

**Out-of-Scope (Pilot Phase):**
- Full EHR integration
- Broadband infrastructure upgrades
- Advanced AI diagnostics
- Patient accounts and gamified features

Scope boundaries and rationale are defined in [PDR.MD](../PDR.MD).

## Minimal Viable Artifact (MVA)

A Django-based telehealth platform supporting secure login, AI-assisted symptom intake, appointment scheduling, evidence drawer, and basic analytics. The MVA is designed for rapid deployment in 3–5 rural clinics.

See [PDR.MD](../PDR.MD) and ADRs in [Docs/ADR/](../Docs/ADR/) for MVA definition and architectural decisions.

## How to Access the Blog

1. **Start the Django development server:**
   ```powershell
   python manage.py runserver
   ```
   (Run this command in the `final_project` directory.)

2. **Open your web browser and go to:**
   [http://127.0.0.1:8000/blog/](http://127.0.0.1:8000/blog/)

   - This will take you to the main blog page.
   - You can view posts, add comments, and explore blog features.

3. **Admin access:**
   - Visit [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) to manage blog content.
   - Log in with your superuser credentials.

---

For troubleshooting or more details, see the documentation in the `Docs/` folder.

## Success Metrics

- At least 10 successful telehealth sessions completed during pilot
- Reduction in patient travel for clinic visits
- Positive feedback from patients and providers
- Engagement across 3+ counties
- No HIPAA violations or privacy breaches

Metrics and validation criteria are specified in [PDR.MD](../PDR.MD) and tracked in [Checklist.md](Checklist.md).

## Dataset Description

The dataset includes fictional, AI-generated records for patients, providers, appointments, symptom intake, and evidence. All data is for educational use only and does not contain real personal health information.

See [portal/fixtures/initial_data.json](portal/fixtures/initial_data.json) for full dataset structure and [Data Disclaimer](#data-disclaimer).

## System Sketch

- Patient Portal: Secure login, symptom intake, appointment booking
- Provider Dashboard: View appointments, triage results, evidence drawer
- AI Triage Assistant: Symptom categorization and confidence scoring
- Evidence Drawer: Compliance documentation and citations
- Analytics Dashboard: Session metrics and exportable reports

System architecture and workflow diagrams are described in [ProjectPitch.MD](../ProjectPitch.MD) and ADRs in [Docs/ADR/](../Docs/ADR/).

## Evidence Base

- FCC, NRHA, DSHS, and NCBI resources (see citations above)
- Project requirements and design decisions documented in [PDR.MD](../PDR.MD), [ProjectPitch.MD](../ProjectPitch.MD), ADRs, and Briefs
- Rubric checklist and compliance evidence tracked in [Docs/](../Docs/) and [Checklist.md](Checklist.md)

## Data Disclaimer

All patient and provider data in the fixture files are fictional and were AI generated for educational purposes. No real personal health information is included.

## Project Work Summary

This project implements a telehealth platform for rural West Texas, following the requirements and goals outlined in the Product Requirement Document ([PDR.MD](../PDR.MD)) and Project Pitch ([ProjectPitch.MD](../ProjectPitch.MD)). All major architectural decisions and implementation steps are documented in the ADRs (Architectural Decision Records) and Briefs located in the [Docs/](../Docs/) directory. These documents ensure that the project is consistent with the stated goals, scope, and success metrics.

### Key Work Completed

- Monorepo structure established for all coursework and final project components ([Docs/ADR/](../Docs/ADR/))
- Django project setup and configuration (see ADRs for decisions on project structure and settings)
- Models, forms, and admin interfaces aligned to PRD and rubric requirements ([PDR.MD](../PDR.MD), [Checklist.md](Checklist.md))
- Initial fixture data created and expanded for patients, providers, appointments, and evidence ([portal/fixtures/initial_data.json](portal/fixtures/initial_data.json))
- Custom template tags, admin theming, and caching implemented ([Docs/Briefs/](../Docs/Briefs/))
- Rubric checklist tracked and validated for feature compliance ([Checklist.md](Checklist.md))
- All major features (secure login, AI triage, evidence drawer, analytics dashboard) implemented per PRD ([PDR.MD](../PDR.MD))
- Health checks and migrations performed to ensure project stability ([Docs/Briefs/](../Docs/Briefs/))
- Documentation and compliance notes added throughout ([Docs/Briefs/](../Docs/Briefs/), [Docs/ADR/](../Docs/ADR/))
- Implemented GET vs POST, bound forms, and is_valid() pattern in post_create and post_edit views ([myblog/views.py], [myblog/forms.py], [myblog/post_form.html])
- Organized `myblog/views.py` for clarity: added section headers to group utilities, public views, and staff-only CRUD views; standardized and expanded docstrings for all view functions. See [ADR 0.6.0](Docs/ADR/adr-0.6.0-view-organization.md) and [CPD 0.6.0](Docs/Briefs/cpd-0.6.0.md).

### Documentation References

- **ADRs**: Architectural decisions ([Docs/ADR/](../Docs/ADR/)) covering project structure, model alignment, feature expansion, and compliance
- **Briefs**: Project briefs ([Docs/Briefs/](../Docs/Briefs/)) summarizing requirements, implementation, and review
- **PRD**: Product Requirement Document ([PDR.MD](../PDR.MD)) for scope, goals, and acceptance criteria
- **Project Pitch**: Initial project vision and stakeholder analysis ([ProjectPitch.MD](../ProjectPitch.MD))
- **Checklist**: Rubric compliance and feature tracking ([Checklist.md](Checklist.md))
- **Fixtures**: Sample dataset ([portal/fixtures/initial_data.json](portal/fixtures/initial_data.json))

For detailed implementation steps, rationale, and compliance evidence, please refer to the ADRs, Briefs, PRD, Project Pitch, Checklist, and fixture files in the repository.

## Rubric Feature Selection

This project implements the following rubric features (see [Checklist.md](Checklist.md) for full status):

### Good
- Named URLs & reversing (reverse, {% url %}) ([Docs/Briefs/], [Checklist.md])
- Intro to CBVs and Generic CBVs (ListView, DetailView) ([Docs/Briefs/], [Checklist.md])
- Templates: Inheritance with {% extends %}, {% block %}, {% include %} ([Docs/Briefs/], [Checklist.md])
- include() and namespacing (app_name) ([telehealth_lite_wtx/urls.py], [myblog/urls.py], [Checklist.md])
- DTL variables, filters, tags ([blog/templatetags/blog_extras.py], [myblog/blog_index.html], [Checklist.md])
- {% include %} and partials ([myblog/blog_index.html], [myblog/blog_post_partial.html], [Checklist.md])
- URLs/templates/static per app ([myblog/urls.py], [myblog/templates/myblog/], [myblog/static/myblog/style.css], [Checklist.md])
- GET vs POST, bound forms, is_valid() ([myblog/views.py], [myblog/forms.py], [myblog/post_form.html], [Checklist.md])
- Forms: FormView with success redirect and CSRF ([Docs/Briefs/], [Checklist.md])
- ModelAdmin list/search/filter ([Docs/Briefs/], [Checklist.md])

### Better
- Templates: Custom tag/filter and built-in helpers ([Docs/Briefs/], [Checklist.md])
- Forms/CRUD: ModelForm mapping 1:1 to a model ([Docs/Briefs/], [Checklist.md])
- re_path() and regex routes ([Docs/Briefs/], [Checklist.md])
- View decorators (auth, cache, etc.) ([Docs/Briefs/], [Checklist.md])
- Organizing view code for clarity ([myblog/views.py], [Checklist.md], [Docs/ADR/adr-0.6.0-view-organization.md], [Docs/Briefs/cpd-0.6.0.md])
    - Views are grouped by section (utilities, public, staff-only CRUD), with clear section headers and standardized docstrings for each function.

### Best
- Performance/Security/Deploy: Added simple caching for a list view ([Docs/Briefs/], [Checklist.md])
- Template overrides/theming ([Docs/Briefs/], [Checklist.md])

For a full checklist and implementation status, see [Checklist.md](Checklist.md) in the project root.

## References (APA Format)

Layman, W. (2023). *Understand Django* (Chapters 4, 7–11). https://understanddjango.com/

Django Software Foundation. (2024). *Django Documentation: Class-Based Views*. https://docs.djangoproject.com/en/4.2/topics/class-based-views/

Django Software Foundation. (2024). *Django Documentation: Managing Static Files*. https://docs.djangoproject.com/en/4.2/howto/static-files/

Django Software Foundation. (2024). *Django Documentation: Managing Media Files*. https://docs.djangoproject.com/en/4.2/topics/files/

Django Software Foundation. (2024). *Django Documentation: Project Structure*. https://docs.djangoproject.com/en/4.2/topics/projects/

Django Software Foundation. (2024). *Django Documentation: Reusable Apps*. https://docs.djangoproject.com/en/4.2/ref/applications/

Django REST Framework. (2025). *Generic API Views (CBVs)*. https://github.com/encode/django-rest-framework

Ahuimanu, A. (2025). *TravelMathLite Repository*. https://github.com/ahuimanu/CIDM6325/tree/FALL2025/travelmathlite

OpenAI. (2025). *GPT-4.1* [Large language model]. https://openai.com/gpt-4

Anthropic. (2025). *Claude* [Large language model]. https://www.anthropic.com/claude

Google. (2025). *Gemini* [Large language model]. https://deepmind.google/technologies/gemini/

---

**AI Disclosure:**

This project and its documentation were developed in active conversation between the author (Glen Salcido) and AI tools (OpenAI GPT-4.1, Anthropic Claude, Google Gemini) via interactive prompts and responses. All code, documentation, and analysis reflect collaborative work and guidance from these AI models.


