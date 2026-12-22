# Django POS System

**English** · [Português](README.pt-BR.md)

A point-of-sale and inventory system for small computer stores, built with Django. It was designed around a simple, fast checkout flow: find the product, register the sale, and keep stock and revenue up to date automatically.

## Features

- **Authentication required** — product and sales screens are protected with Django's `login_required`.
- **Product search** — filter the catalog by name from the main screen.
- **One-click sale** — registering a sale decrements stock and records the transaction with the current price.
- **Out-of-stock protection** — sales are blocked with feedback when stock reaches zero.
- **Sales overview** — the home screen shows total revenue and the 10 most recent sales.
- **Django admin** — manage products and sales through the built-in admin interface.

## Tech stack

- Python 3.12
- Django 6
- SQLite (development database)
- Django templates (server-rendered UI)

## Project structure

```text
setup/    Project settings and root URLs
vendas/   Sales app: models (Produto, Venda), views, templates and tests
```

## Getting started

```bash
git clone https://github.com/RamonBarbosaa/django-pos-system.git
cd django-pos-system

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env            # then set a real SECRET_KEY

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/produtos/ and sign in with the user you created. Products can be registered in the Django admin at http://127.0.0.1:8000/admin/.

## Configuration

Settings are read from environment variables (see `.env.example`):

| Variable | Purpose | Default |
| --- | --- | --- |
| `SECRET_KEY` | Django secret key | development placeholder |
| `DEBUG` | Debug mode (`True`/`False`) | `False` |
| `ALLOWED_HOSTS` | Comma-separated host list | `localhost,127.0.0.1` |

## Tests

```bash
python manage.py test
```

The test suite covers authentication protection, stock decrement on sale, sale recording, and out-of-stock handling.

## Roadmap

- Cart with multiple items per sale
- Sales reports by period with charts
- Product categories and barcode support
- Deploy with PostgreSQL

## Author

**Ramon Barbosa** — Python/Django developer focused on data and web systems, based in Brazil and open to remote roles.
[GitHub](https://github.com/RamonBarbosaa) · [LinkedIn](https://www.linkedin.com/in/ramon-barbosa-97b89825b)
