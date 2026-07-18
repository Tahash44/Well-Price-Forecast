# Changelog

## [2026-07-18]

Added:
- Django project `config` and `prediction` app scaffolded under `apps/`
- Base RTL Persian template (`templates/base.html`) with minimal styling (`static/css/main.css`)
- `ml/`, `data/` folder structure with placeholder stub files (`features.py`, `model_utils.py`, `train.py`), all clearly marked TBD pending the real dataset
- `.gitignore` excluding dataset files, model artifacts, and local secrets
- Environment-driven settings (`DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`) with safe local-dev defaults
- `requirements.txt` (Django 6.0.7)
- `WellInputForm` (dynamically built from `ml/features.py`): depth, flow_rate, land_area, well_age, pump_type (free text), area (free text) — all placeholder fields per requirements.md/database.md
- `PredictionRecord` model + initial migration, mirroring the feature columns
- `PredictionService.predict_and_save()` — Phase 1 fake/hardcoded prediction logic (fixed price, ±20% band, placeholder qualitative confidence label)
- Thin `predict_view` wiring form → service → result template
- `form.html` / `result.html` templates (Persian, RTL), result page explicitly flags the data as fake
- `PredictionRecord` registered in Django Admin
- Test suite: form field/validation tests, service layer tests, model↔features.py drift-guard test (9 tests, all passing)
- Three Phase 1 decisions logged in `decisions.md`: `area` field included as placeholder, `pump_type` is free text (no enumerated choices yet), fake confidence shown as a placeholder qualitative label

Changed:
-

Fixed:
-

## Unreleased
(nothing yet)

Format for future entries:

## [Date]

Added:
-

Changed:
-

Fixed:
-