# Architecture

## High-Level Overview
A single Django project containing:
1. A web app (form + result pages, Django templates, RTL Persian UI)
2. A prediction service layer that wraps the trained ML model
3. A standalone ML training pipeline (separate from the web request cycle)
4. Django Admin for reviewing stored predictions

No separate frontend framework. No authentication layer.

## Project Structure
project/
├── config/                  # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py / asgi.py
│
├── apps/
│   └── prediction/
│       ├── models.py        # PredictionRecord model
│       ├── forms.py         # WellInputForm
│       ├── views.py         # Thin views only
│       ├── services.py      # PredictionService — business logic
│       ├── admin.py         # Admin registration for PredictionRecord
│       ├── templates/
│       │   └── prediction/
│       │       ├── form.html
│       │       └── result.html
│       └── tests/
│
├── ml/
│   ├── train.py             # Standalone training script (run manually / via CLI)
│   ├── features.py          # Single source of truth for feature column definitions
│   ├── model_utils.py       # Load/save model artifact helpers
│   └── artifacts/
│       └── model_latest.pkl # Trained model output (gitignored, generated locally)
│
├── data/
│   └── wells_dataset.csv    # Training dataset (gitignored — contains real data)
│
└── manage.py

## Request Flow (Prediction)
User fills form (form.html)
↓
Django View (views.py) — validates form only
↓
PredictionService (services.py)
↓
Loads trained model via ml/model_utils.py
↓
Runs inference → point estimate + low/high bound
↓
Saves PredictionRecord to DB
↓
Renders result.html with prediction + range

## Layering Rule
Views
↓
Services (business/ML orchestration logic)
↓
Model loading / inference (ml/ module)
↓
Database (Django ORM)

**Do not put ML inference logic or business logic directly inside views.** Views only:
- Validate the incoming form
- Call the service layer
- Render a template with the result

## Feature Column Contract
`ml/features.py` is the **single source of truth** for the list of well feature columns used by both:
- The training script (`ml/train.py`)
- The Django form (`forms.py`) and prediction service (`services.py`)

This prevents the training pipeline and the web form from drifting out of sync. Until the real dataset arrives, this file contains placeholder/TBD fields clearly marked as such.

## Training Pipeline (Offline)
- `ml/train.py` is run manually from the command line, not triggered by the web app in v1
- Reads `data/wells_dataset.csv`
- Trains and evaluates candidate models (e.g., Linear Regression, Random Forest, XGBoost)
- Selects the best-performing model based on a validation metric (metric TBD once data shape is known)
- Saves the trained model + any preprocessing pipeline (scalers/encoders) as a single artifact to `ml/artifacts/model_latest.pkl`
- The Django app only ever reads this artifact — it never trains models itself

## Confidence Interval Approach
Exact method TBD (options to evaluate once data is available: quantile regression, residual-based intervals, or ensemble prediction variance). Must be documented in `decisions.md` once chosen.

## Database
See `database.md` for the `PredictionRecord` schema.

## Deployment (Future)
Target environment TBD (VPS or cloud PaaS), to be finalized near project completion. Architecture should not assume a specific deployment target — keep configuration environment-driven (e.g., via environment variables) from the start.