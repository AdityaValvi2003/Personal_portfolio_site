# Django Portfolio Website

A dynamic personal portfolio built with Django, reusable templates, and a custom responsive frontend.

## Features

- Admin-managed content for skills, projects, certificates, about section, and contact messages
- Django authentication with admin-only content editing
- Responsive frontend with dark/light mode, typing animation, scroll reveals, and project filtering
- Contact form that stores inquiries in the database and can optionally send email notifications
- Proper static/media setup for local development and production deployment

## Quick Start

1. Create or activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install the portfolio dependencies:

```bash
pip install -r requirements.txt
```

3. Run migrations:

```bash
python manage.py migrate
```

4. Create your admin user:

```bash
python manage.py createsuperuser
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Open:

- Portfolio: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Optional Email Notifications

Set these environment variables before running the server if you want contact-form email alerts:

```bash
export DEFAULT_FROM_EMAIL="noreply@example.com"
export CONTACT_NOTIFICATION_EMAIL="you@example.com"
```

You can also configure a real Django email backend for SMTP in `portfolio_site/settings.py` if needed.

## Content Workflow

After logging into `/admin/`, add:

- one active `About section`
- your `Skills`
- `Technologies` for project filtering
- `Projects` and attach technologies/images/links
- `Certificates`

Visitor messages submitted through the contact form will appear under `Contact messages`.

## Render Deployment

This project is prepared for deployment on Render with:

- `build.sh` as the build command
- `python -m gunicorn portfolio_site.wsgi:application` as the start command
- PostgreSQL via the `DATABASE_URL` environment variable
- WhiteNoise for static files

Recommended environment variables on Render:

```bash
DJANGO_SECRET_KEY=your-random-secret
DJANGO_DEBUG=false
DJANGO_ALLOWED_HOSTS=your-service.onrender.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://your-service.onrender.com
DATABASE_URL=postgres://...
```

After the first deploy, run these in the Render Shell:

```bash
python manage.py migrate
python manage.py createsuperuser
```
