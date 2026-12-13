# CI/CD demo with GitHub Actions

Flask app with a three-job pipeline: test, build and push to GHCR, smoke test.

## Run locally
    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements-dev.txt
    ruff check .
    pytest
    flask --app app run

## Pipeline
See `.github/workflows/ci-cd.yml`. Pull requests run tests only.
Pushes to `main` also publish an image and smoke-test it.
