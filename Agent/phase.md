# Project Phases

## Phase 0: Setup (Blocked on nothing — can start immediately)
Status: Complete

Tasks:
- [x] Initialize Django project (`config/`) and `prediction` app
- [x] Set up base templates with Persian RTL layout
- [x] Create `ml/`, `data/` folder structure (empty placeholders)
- [x] Set up `.gitignore` (exclude `data/*.csv`, `ml/artifacts/*.pkl`, local settings/secrets)

## Phase 1: Static Form Skeleton (No ML yet)
Status: Not Started

Tasks:
- [ ] Build `WellInputForm` with placeholder fields (from `requirements.md`)
- [ ] Build `form.html` and `result.html` templates (Persian, RTL)
- [ ] Wire up view + URL routing (form submits, shows a fake/hardcoded result)
- [ ] `PredictionRecord` model + migration (with placeholder fields)
- [ ] Register `PredictionRecord` in Django Admin

> Goal of this phase: have a fully clickable app end-to-end, without a real model, so the UI/data flow is proven before ML work starts.

## Phase 2: Data Arrives → Finalize Contract
Status: Blocked — waiting on real dataset

Tasks:
- [ ] Receive real dataset (CSV/Excel)
- [ ] Finalize feature columns in `ml/features.py`
- [ ] Update `requirements.md` and `database.md` to remove "TBD" markers
- [ ] Update `WellInputForm` and `PredictionRecord` to match final columns
- [ ] Resolve open question: does location affect price?

## Phase 3: Model Training
Status: Blocked — depends on Phase 2

Tasks:
- [ ] Exploratory data analysis on the dataset
- [ ] Build `ml/train.py`: train + evaluate candidate models (Linear Regression, Random Forest, XGBoost, etc.)
- [ ] Decide confidence-interval method (document in `decisions.md`)
- [ ] Select best model by evaluation metric (document in `decisions.md`)
- [ ] Save trained artifact to `ml/artifacts/model_latest.pkl`

## Phase 4: Wire Real Model Into the App
Status: Blocked — depends on Phase 3

Tasks:
- [ ] Implement `PredictionService` to load the real model artifact
- [ ] Replace hardcoded/fake result logic with real inference
- [ ] Ensure predictions are saved to `PredictionRecord` with correct `model_version`
- [ ] Manual QA: sanity-check predictions against known data points

## Phase 5: Retraining Workflow
Status: Not Started

Tasks:
- [ ] Document how to re-run `ml/train.py` with updated data
- [ ] Confirm new `model_version` naming/versioning approach
- [ ] Verify old predictions remain traceable to their original model version

## Phase 6: Deployment
Status: Not Started — deployment target TBD near project end

Tasks:
- [ ] Choose production hosting (VPS or PaaS)
- [ ] Move settings to environment variables
- [ ] Choose/configure production database
- [ ] Deploy and smoke-test
