## Backend API for managing and exploring a music playlist

## SETUP

* Make sure Python 3 (or above) is installed.
* Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ENVIRONMENT VARIABLES
* Copy the .env.example file into your .env file.
* replace the placeholders for JWT_SECRET and DATABASE_URL with your actual information

## DATABASE MIGRATIONS
* This project uses Flask-Migrate / Alembic
* Typical migration commands:
```bash
flask db init      # only once for the project
flask db migrate   # when models change
flask db upgrade   # apply migrations
```