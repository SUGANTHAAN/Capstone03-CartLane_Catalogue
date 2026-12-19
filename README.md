# Capstone 03 starter kit — CartLane catalogue service

Capstone brief: **Capstone 03 – Product Catalogue** (PDF from your trainer).

> **You do not write or change application code.** Everything under `app/` is provided. You containerise it, deploy
> it to AWS and Azure, secure it, automate it, monitor it, break it on purpose, and tear it down.

## What the application does

A product catalogue API with a built-in web frontend served from the same container (open / in a browser). The footer shows the build SHA, cloud and region. BROKEN_HEALTH=true makes /health return 500 so you can test your pipeline's automatic rollback.

## What's in this kit

| Path | What it is |
|---|---|
| `app/` | Application source: `main.py`, `platform_lib.py` (shared logging/secrets/storage helpers) |
| `requirements.txt` | Python dependencies (pinned) |
| `scripts/` | Smoke tests, scenario tests and k6 load scripts |
| `README.md` | This file |

You add: `Dockerfile`, `.dockerignore`, `infra/aws`, `infra/azure`, `.github/workflows/`, and the evidence folders listed in your brief.

## Run it locally first (no Docker)

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
KIT=$PWD; cd app && GIT_SHA=local uvicorn main:app --host 0.0.0.0 --port 8080
# new terminal, from the kit root:
./scripts/smoke.sh http://localhost:8080
```

## How to run it in a container (what your Dockerfile must achieve)

- Python 3.12 base image; install `requirements.txt`; copy `app/` into the working directory.
- Start command: `uvicorn main:app --host 0.0.0.0 --port <PORT>` (use the port your trainer assigned).
- Run as a non-root user; add a `HEALTHCHECK` on the health path; pass `GIT_SHA` as a build argument → environment variable.
- Logs go to stdout as JSON — don't write log files.

## Settings (environment variables)

| Variable | Purpose | Default |
|---|---|---|
| `BROKEN_HEALTH` | true makes /health fail (rollback drill only) | false |
| `GIT_SHA` | Short commit SHA, reported by /version | unknown |
| `IMAGE_DIGEST` | Image digest you deployed (set by your pipeline), reported by /version | unknown |
| `CLOUD / REGION` | aws or azure / region name, reported by /version and in every log line | local |
| `LOG_FORMAT` | json (one JSON object per line on stdout) or text | json |
| `SEED` | Your learner seed from the trainer; makes your synthetic data unique | 1000 |
| `FAULT_RATE` | 0.0–1.0 share of API requests that return 500 (never /health or /version) | 0 |

## Endpoints you will test (not build)

| Endpoint | Behaviour |
|---|---|
| `GET /` | web frontend |
| `GET /health · GET /version` | ops |
| `GET /products?q=&category=&page=&size=` | search; size 1–50 |
| `GET /products/{sku}` | detail |

Seed data: 200 products SKU-1…SKU-200 across 5 categories.

## Scripts

| Script | Purpose |
|---|---|
| `scripts/smoke.sh BASE_URL` | 9 checks incl. frontend |
| `Dockerfile.vulnerable` | old base image with CRITICAL CVEs — your scan gate must block it; never push it |
| `scripts/load.js (k6)` | search load |

All shell scripts need `bash`, `curl` and `python3`. k6 scripts need [k6](https://k6.io). Run scripts from the kit root.

## Rules

- Never commit secrets, key files or `local-secrets/`. Run `gitleaks detect` before every push.
- Synthetic data only. Deploy only in your approved sandbox, regions and budget.
