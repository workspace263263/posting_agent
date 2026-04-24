# Modular AI Job Posting System

Minimal Django foundation for a modular workflow:

1. Create a job request through the dashboard.
2. Generate structured job content through the agent layer.
3. Post generated content to platform integrations through the service layer.

## Project Structure

- `core/` Django configuration and root URLs
- `jobs/` models, serializers, admin, and UI views
- `agents/` LangChain-ready job generation logic
- `services/` business orchestration for generation and posting
- `integrations/` platform-specific payload and posting adapters
- `automation/` Playwright browser automation skeletons

## MySQL Configuration

Edit `.env` to enable MySQL:

- `MYSQL_DATABASE`
- `MYSQL_USER`
- `MYSQL_PASSWORD`
- `MYSQL_HOST`
- `MYSQL_PORT`

Without `MYSQL_DATABASE`, the project falls back to SQLite for local bootstrapping.

## Run Locally

1. Create and activate a virtual environment.
2. Install dependencies from `requirements.txt`.
3. Update `.env` with your database settings.
4. Run migrations.
5. Start the Django server.

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

If you want Playwright browser automation later, also run:

```powershell
playwright install
```
