# Task Management System

A web-based task manager built with Django 6 and SQLite. Users can create,
view, edit, and delete their own tasks, with priority, due date, and status
tracking. The Django admin is available for administrative task management.

## Requirements

- Python 3.14 or newer
- pip

## Setup

From the repository root, create and activate a virtual environment, then
install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Apply migrations and create an administrator:

```bash
cd ee/task_management
python manage.py migrate
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) to sign in and manage
tasks, or [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) for
the admin site. Task management requires authentication; each user sees and
modifies only their own tasks. Django's built-in login and logout views are
available under `/accounts/`.

The development settings use SQLite and an intentionally insecure fallback
secret key. Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, and
`DJANGO_ALLOWED_HOSTS` (a comma-separated list) before deploying.

## Tests

Run the Django checks and tests from `ee/task_management`:

```bash
python manage.py check
python manage.py test
```
