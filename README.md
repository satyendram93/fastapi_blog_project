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
