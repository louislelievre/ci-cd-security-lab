# ci-cd-security-lab

Application Flask minimaliste servant de support à un lab de sécurisation de chaîne CI/CD.

## Structure

- `app.py` — application Flask (`/` et `/health`)
- `tests/test_app.py` — tests `pytest`
- `Dockerfile` — build multi-stage, image finale non-root
- `requirements.txt` / `requirements-dev.txt` — dépendances épinglées

## Lancer localement

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest
flask --app app run --port 8000
```

## Construire et lancer l'image

```bash
docker build -t ci-cd-security-lab:local .
docker run --rm -p 8000:8000 ci-cd-security-lab:local
curl http://127.0.0.1:8000/health
```
