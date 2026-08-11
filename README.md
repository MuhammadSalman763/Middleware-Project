# Django Middleware Project

Django backend project implementing a custom email-based User model, Profile/Loyalty system, request logging, and role-based rate limiting.

## Features

* Custom User with email authentication
* Profile with Gold, Silver, and Bronze loyalty levels
* Request logging with IP and request time
* Rate limiting for `/home`
* JWT authentication
* Automated tests
* Pre-commit hooks
* `.env` configuration

## Rate Limits

| User            | Requests/Minute |
| --------------- | --------------: |
| Gold            |              10 |
| Silver          |               5 |
| Bronze          |               2 |
| Unauthenticated |               1 |

## Setup

```bash
git clone https://github.com/MuhammadSalman763/Django-Middleware.git
cd Django-Middleware
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
```

Create `.env`:

```env
SECRET_KEY=your-secret-key
```

Run:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Testing

```bash
python manage.py test
```

## Pre-Commit

```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

## URLs

```text
/       → Landing Page
/home   → Rate-Limited Home
/admin/ → Django Admin
```

## Author

Muhammad Salman
# Django-Middleware
