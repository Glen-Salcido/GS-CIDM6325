# Request Flow: Browser → Django → Template → Response

This document explains the path a browser request takes to return an HTML response from Django and how to observe this flow in development.

## Summary
- Browser makes an HTTP request (e.g. `GET /blog/`).
- Django URL dispatcher matches the path to a view in `myblog/urls.py`.
- The view (function or class) executes, building a queryset and context.
- The view renders a template (e.g. `myblog/blog_index.html`) producing an `HttpResponse`.
- The server sends the HTML response back to the browser.

## Quick diagram

Browser (GET /blog/) → URLconf (`myblog/urls.py`) → view (`myblog.views.blog_index`) → template (`myblog/blog_index.html`) → HttpResponse (HTML) → Browser

```
+---------+      +-----------+      +-------------+      +-----------------+      +--------+
| Browser | ---> | URLconf   | ---> | View        | ---> | Template Render | ---> | Browser|
| (GET /) |      | (urls.py) |      | (views.py)  |      | (templates/)    |      | (HTML) |
+---------+      +-----------+      +-------------+      +-----------------+      +--------+
```

## How to run and watch console logs
1. Activate your virtual environment (PowerShell):

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate
```

2. Run the development server:

```powershell
python manage.py runserver
```

3. Open the blog pages in your browser:

- Root /: `http://127.0.0.1:8000/`
- Posts alias: `http://127.0.0.1:8000/posts/`
- Blog index: `http://127.0.0.1:8000/blog/`
- Create post: `http://127.0.0.1:8000/blog/create/`

4. Watch the development server terminal. With the logging configuration added to `blog_project/settings.py`, the server will display lines like:

```
INFO myblog.views GET /blog/ 200
INFO myblog.views POST /blog/create/ 302
INFO myblog.views POST created by glen: my-first-post
```

These log lines show the request method, path, and response status — ideal for debugging the request/response cycle.

## Code pointers
- `myblog/urls.py` — maps URL paths to views.
- `myblog/views.py` — contains `blog_index` function view and class-based views; docstrings annotate the request→response steps.
- `myblog/templates/myblog/blog_index.html` — template used to render the index.

## Notes
- The logging configuration in `blog_project/settings.py` prints INFO-level messages to the console. For production, adjust logging appropriately and avoid verbose logs.
