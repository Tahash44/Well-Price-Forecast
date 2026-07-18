# Tasks

## High Priority (Phase 0 & 1 — can start now)
- [x] Initialize Django project + `prediction` app
- [x] Set up base template with Persian RTL layout
- [x] Create `ml/` and `data/` folder skeleton
- [x] Set up `.gitignore` (exclude dataset files and model artifacts)
- [x] Build `WellInputForm` with placeholder fields
- [x] Build `form.html` (Persian, RTL)
- [x] Build `result.html` (Persian, RTL) — show price + range (with fake/hardcoded data for now)
- [x] Create `PredictionRecord` model + migration
- [x] Register `PredictionRecord` in Django Admin
- [x] Wire up view + URL routing, end-to-end clickable flow with fake result

## Medium Priority (Blocked — waiting on dataset)
- [ ] Finalize feature columns in `ml/features.py` once real data arrives
- [ ] Update `requirements.md` / `database.md` to remove TBD markers
- [ ] Exploratory data analysis on dataset
- [ ] Build `ml/train.py` (multi-model training + evaluation)
- [ ] Decide + implement confidence interval method
- [ ] Save trained model artifact

## Medium Priority (Depends on trained model)
- [ ] Implement `PredictionService` for real inference
- [ ] Replace fake result logic with real model output
- [ ] Manual QA against known data points

## Low Priority (Later)
- [ ] Document retraining workflow
- [ ] Model versioning approach for `model_version` field
- [ ] Choose production hosting + database
- [ ] Move settings to environment variables
- [ ] Deploy and smoke-test

## Backlog / Nice-to-have (not committed)
- [ ] Basic input-range validation tuned to real data distributions
- [ ] Simple analytics on stored predictions (e.g., admin dashboard)
