# Blog Project

This project uses FastAPI, SQLAlchemy, and PostgreSQL.

## Run locally

1. Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

2. Install dependencies if needed:

```powershell
pip install -r requirements.txt
```

3. Start the FastAPI app with auto-reload:

```powershell
python -m uvicorn main:app --reload
```

4. Open the API docs at:

- http://127.0.0.1:8000/docs

### Local database note

When running locally, the app uses the values from the `.env` file. For local development, the default host is `localhost`.

## Run with Docker

1. Make sure Docker Desktop is running.

2. Start the app and database containers:

```powershell
docker compose up --build
```

3. Open the API docs at:

- http://127.0.0.1:8000/docs

### Docker database note

Inside the container, the app uses the database host `db`, which is the Compose service name for PostgreSQL.

## Environment variables

The app reads database settings from `.env`.

Example structure:

```env
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_PORT=5432
DB_HOST=localhost
DB_HOST_DOCKER=db

POSTGRES_DB=your_db_name
POSTGRES_USER=your_db_user
POSTGRES_PASSWORD=your_db_password
```

> If you run the app locally while also running the Docker PostgreSQL container, make sure you understand which database instance you want to connect to.

## Alembic migrations

This project uses Alembic for schema migrations.

### Install

```powershell
pip install -r requirements.txt
```

### Run migrations

```powershell
alembic upgrade head
```

### Create a new migration

When you change models, run:

```powershell
alembic revision --autogenerate -m "describe change"
```

Then apply it with:

```powershell
alembic upgrade head
```

### Helper script

Use the helper script from the project root:

```powershell
./migrate.ps1 upgrade head
./migrate.ps1 revision "add image field to blog"
./migrate.ps1 downgrade -1
```

Or on macOS/Linux:

```bash
./migrate.sh upgrade head
./migrate.sh revision "add image field to blog"
./migrate.sh downgrade -1
```

### Notes

- `Base.metadata.create_all()` only creates missing tables and does not change existing columns.
- Use Alembic to keep the database schema aligned with SQLAlchemy models.
