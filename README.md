# Automatic Block Planning

An open-source planning dashboard for railway maintenance teams. It combines maintenance reports, defects, overdue work, and corridor availability into a prioritized block schedule.

## Features

- Maintenance report and product feedback collection with visitor contact details
- SQLite persistence for submitted information
- Priority scoring and corridor-aware block scheduling
- Responsive React dashboard with FastAPI backend
- Docker and Railway deployment files

## Repository Layout

| Directory   | Purpose                                            |
| ----------- | -------------------------------------------------- |
| `backend/`  | FastAPI API, planning services, and SQLite storage |
| `frontend/` | React and TypeScript dashboard                     |
| `tests/`    | Backend service tests                              |
| `ml/`       | Feature engineering and model training experiments |

## Run Locally

### Backend

```powershell
cd backend
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m app.main
```

The API runs at `http://localhost:8000`.

### Frontend

```powershell
cd frontend
npm install
$env:NODE_OPTIONS="--openssl-legacy-provider"
npm start
```

The dashboard runs at `http://localhost:3000`.

Set `REACT_APP_API_URL` when the API is not local. The backend accepts `FRONTEND_ORIGIN` for deployed CORS configuration.

## API

- `GET /maintenance-data` returns current planning data
- `POST /prioritize-tasks` returns prioritized work
- `POST /optimize-blocks` returns generated blocks
- `POST /submissions` stores a maintenance report
- `POST /feedback` stores product feedback
- Submissions are stored privately and are not exposed through a public listing endpoint

## Deploy

Both `backend/` and `frontend/` include a `Dockerfile` and `railway.toml` for separate Railway services.

For the frontend service, set:

```text
REACT_APP_API_URL=https://<backend-domain>
```

For the backend service, set:

```text
FRONTEND_ORIGIN=https://<frontend-domain>
DATABASE_PATH=/data/submissions.db
```

Attach a persistent Railway volume at `/data` so collected submissions survive redeployments.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Security concerns should be reported privately using [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
