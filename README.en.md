# E-Commerce Web Application

**Language:** [English](README.en.md) | [Turkish](README.md)

A Django-based e-commerce web application that includes user registration,
login, profile management, product listing, cart, address, about, and
contact features.

## Features

- User registration and authentication
- Profile and address management
- Password change and reset
- Product categories and detail pages
- Multiple product image support
- Shopping cart operations
- Django administration panel
- Secret configuration through environment variables

## Technologies

- Python 3
- Django 4.2
- SQLite
- HTML, CSS, and JavaScript
- Bootstrap

## Requirements

- Python 3.10 or newer
- pip
- A virtual environment is recommended

## Installation

1. Clone the project:

```powershell
git clone https://github.com/erkutelk/django-store.git
cd django-store
```

2. Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell execution policy blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

3. Install the required packages:

```powershell
py -m pip install django pillow
```

4. Copy the environment template:

```powershell
Copy-Item .env.example .env
```

5. Open `.env` and enter your own secure values.

6. Apply database migrations:

```powershell
py manage.py migrate
```

7. Optionally create an administrator account:

```powershell
py manage.py createsuperuser
```

8. Start the development server:

```powershell
py manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

## Environment Variables

Sensitive values must be stored in `.env`. This file must not be committed
to Git.

| Variable | Description |
|---|---|
| `DJANGO_SECRET_KEY` | Django security key |
| `DEBUG` | `True` during development, `False` in production |
| `ALLOWED_HOSTS` | Comma-separated allowed domains or IP addresses |
| `EMAIL_BACKEND` | Django email backend |
| `EMAIL_HOST` | SMTP server |
| `EMAIL_PORT` | SMTP port |
| `EMAIL_USE_TLS` | Whether to use TLS |
| `EMAIL_HOST_USER` | Sender email address |
| `EMAIL_HOST_PASSWORD` | Gmail app password |

Generate a secure Django secret key:

```powershell
py -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Use `DEBUG=False` in production and add the real domain name to
`ALLOWED_HOSTS`.

## Gmail SMTP Configuration

In Google Account settings:

1. Enable two-step verification.
2. Generate an app password.
3. Add the generated password to `EMAIL_HOST_PASSWORD` in `.env`.

Do not use your normal Google account password or an expired app password
for `EMAIL_HOST_PASSWORD`.

## Security

- Never commit `.env` to GitHub.
- Never place real secrets in `.env.example`.
- Immediately rotate a secret key or app password if it is exposed.
- Clean Git history or recreate the repository if secrets were previously
  committed.
- Do not share `db.sqlite3` with production data.

## Verification

```powershell
py manage.py check
py manage.py test
```
