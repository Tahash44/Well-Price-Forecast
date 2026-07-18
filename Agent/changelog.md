# Changelog

## [2026-07-18]

Added:
- Django project `config` and `prediction` app scaffolded under `apps/`
- Base RTL Persian template (`templates/base.html`) with minimal styling (`static/css/main.css`)
- `ml/`, `data/` folder structure with placeholder stub files (`features.py`, `model_utils.py`, `train.py`), all clearly marked TBD pending the real dataset
- `.gitignore` excluding dataset files, model artifacts, and local secrets
- Environment-driven settings (`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`) with safe local-dev defaults
- `requirements.txt` (Django 6.0.7)

Changed:
-

Fixed:
-
