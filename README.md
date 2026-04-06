# SOCEnv

SOCEnv is a small OpenEnv-style security operations environment built with FastAPI. It simulates a SOC analyst workflow where an agent investigates an alert, uses a small set of investigation actions, and then classifies the alert as a true positive or false positive.

The current repo includes:

- A FastAPI app exposing `reset`, `step`, `state`, `health`, and `set_task`
- Three tasks with increasing difficulty: easy, medium, and hard
- Docker and Docker Compose configs for both normal and live-reload development runs

## Project Layout

```text
.
├── Dockerfile
├── Dockerfile.dev
├── docker-compose.yml
├── docker-compose.dev.yml
├── requirements.txt
├── requirements.dev.txt
├── openenv.yaml
├── baseline_inference.py
└── src/
    └── socenv/
        ├── app.py
        ├── environment.py
        ├── models.py
        ├── tasks.py
        └── alert_data.py
```

## What The API Does

The server starts a single SOC environment instance and exposes these endpoints:

- `GET /health`: simple health check
- `POST /reset`: starts a fresh episode for the currently selected task
- `POST /step`: submits an investigation or classification action
- `GET /state`: returns current environment state
- `POST /set_task`: switches the active task before calling `reset`

## Current Tasks

- `task_easy`: internal vulnerability scanner activity that should be classified as a false positive
- `task_medium`: repeated failed SSH logins that should be classified as a true positive
- `task_hard`: low-noise outbound HTTPS beaconing that should be classified as a true positive

## Prerequisites

For a clean machine, install:

- `git`
- Docker Engine with Docker Compose plugin
- Python `3.11` if you also want to run the app without Docker

Check versions:

```bash
docker --version
docker compose version
python3.11 --version
```

## Quick Start With Docker

This is the simplest way to run the repo from scratch.

1. Clone the repo and enter it:

```bash
git clone <your-repo-url>
cd socenv
```

2. Build and start the app:

```bash
docker compose up --build
```

3. In another terminal, verify the server:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/state
curl -X POST http://localhost:8000/reset
```

4. Stop the server with `Ctrl+C`.

## Development Mode With Live Reload

Use this when you want source changes to reload automatically inside the container.

1. Clone the repo and enter it:

```bash
git clone <your-repo-url>
cd socenv
```

2. Create an empty `.env` file before first run.
   The development compose file references `.env`, even if you are not using secrets yet.

```bash
touch .env
```

3. Start the dev container:

```bash
docker compose -f docker-compose.dev.yml up --build
```

4. Verify the server:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/state
curl -X POST http://localhost:8000/reset
```

5. Edit files under `src/` and Uvicorn will reload automatically.

## Run Without Docker

If you prefer a local Python environment:

1. Clone the repo and enter it:

```bash
git clone <your-repo-url>
cd socenv
```

2. Create and activate a virtual environment:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

For normal runtime:

```bash
pip install -r requirements.txt
```

For development tools as well:

```bash
pip install -r requirements.dev.txt
```

4. Export `PYTHONPATH`:

```bash
export PYTHONPATH=$PWD
```

5. Start the server:

Normal run:

```bash
uvicorn src.socenv.app:app --host 0.0.0.0 --port 8000
```

Live reload:

```bash
uvicorn src.socenv.app:app --host 0.0.0.0 --port 8000 --reload --reload-dir src
```

6. Verify the app:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/reset
curl http://localhost:8000/state
```

## Example API Usage

Reset the current task:

```bash
curl -X POST http://localhost:8000/reset
```

Switch to another task:

```bash
curl -X POST http://localhost:8000/set_task \
  -H "Content-Type: application/json" \
  -d '{"task_id":"task_medium"}'
```

Run an investigation step:

```bash
curl -X POST http://localhost:8000/step \
  -H "Content-Type: application/json" \
  -d '{"action_type":"query_logs","parameters":{}}'
```

Classify the alert:

```bash
curl -X POST http://localhost:8000/step \
  -H "Content-Type: application/json" \
  -d '{"action_type":"classify","parameters":{"verdict":"true_positive"}}'
```

Read current environment state:

```bash
curl http://localhost:8000/state
```

## Action Format

The current environment accepts actions shaped like this:

```json
{
  "action_type": "query_logs",
  "parameters": {}
}
```

Supported `action_type` values:

- `lookup_ip`
- `query_logs`
- `correlate_alerts`
- `check_threat_intel`
- `classify`

For `classify`, the expected parameter is:

```json
{
  "verdict": "true_positive"
}
```

or

```json
{
  "verdict": "false_positive"
}
```

## Troubleshooting

If `curl http://localhost:8000/state` returns an error:

- make sure the app is actually running and listening on port `8000`
- if using Docker, rebuild with `docker compose up --build`
- if using dev compose, confirm `.env` exists

If imports fail when running locally:

- confirm you activated the virtual environment
- confirm `PYTHONPATH` is set to the repo root
- confirm dependencies were installed from `requirements.txt` or `requirements.dev.txt`

If port `8000` is already in use:

- stop the other process using that port, or change the published port in the compose file / Uvicorn command

## Notes

- `README.md` now documents the current runnable state of the repo.
- `openenv.yaml` and `baseline_inference.py` exist in the repository but are not yet documented here beyond setup because they still need submission-specific implementation.
