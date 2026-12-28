# Civic Issue Reporting System

An early-stage civic-tech prototype exploring how residents can submit local infrastructure issues (such as potholes or broken streetlights) and authorities can review reports.

## Current implementation

- Flask API for submitting and listing reports.
- Reports contain a title, description and location.
- Temporary in-memory data storage; reports reset when the backend restarts.
- React/Vite frontend scaffold (the reporting interface is not implemented yet).

A persistent database, image uploads, authentication and an authority dashboard are planned capabilities, not completed features.

## Technology

Python · Flask · Flask-CORS · React · Vite

## Run locally

```bash
git clone https://github.com/akashsamanta2569-a11y/civic-issue-reporting-system.git
cd civic-issue-reporting-system/backend
python -m venv .venv
```

Activate the environment, then run:

```bash
python -m pip install -r requirements.txt
python app.py
```

The local API normally runs at `http://localhost:5000`.

In a second terminal, from the repository root:

```bash
cd frontend
npm install
npm run dev
```

## API

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | API status |
| POST | `/api/report` | Create a report |
| GET | `/api/reports` | List reports |

Example request body for creating a report:

```json
{
  "title": "Broken streetlight",
  "description": "A streetlight is not working",
  "location": "Example locality"
}
```

## Roadmap

- Build the reporting interface and connect it to the API.
- Add persistent storage, validation, and error handling.
- Add image uploads and moderation.
- Add authentication and an issue-resolution workflow.

## License

[MIT](LICENSE).
