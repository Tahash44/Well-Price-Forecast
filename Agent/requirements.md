# Product Requirements

## Project
Agricultural Well Price Predictor — a single-purpose web tool for predicting the market price of agricultural water wells in a small county/town in Iran, based on well characteristics.

## Problem Statement
There is no reliable, data-driven way to estimate the price of an agricultural well in this local market. Prices are currently guessed informally. This tool uses historical transaction data to produce a data-backed price estimate.

## Target Users
- The project owner (primary user)
- A small number of additional people (e.g., colleagues, clients) — no formal accounts, just shared access to the tool
- No public/anonymous mass usage expected, but the tool must not require login

## Core Features

### 1. Prediction Form (public, no auth)
- A single page with a form where the user enters well characteristics
- Exact fields are **TBD** — pending the real dataset. Placeholder candidate fields (to be confirmed):
  - Depth of well (عمق چاه)
  - Water flow rate / debi (دبی آب)
  - Land area (مساحت زمین)
  - Age of well (سن چاه)
  - Pump type (نوع پمپ)
  - Location/area within the county (منطقه) — importance not yet confirmed
- Form must validate input types and reasonable ranges before submission (exact ranges TBD once data is available)

### 2. Prediction Result
- Displays a single predicted price (نقطه‌ای)
- Displays a predicted price range: lower bound and upper bound
- Displays a confidence/certainty indicator alongside the range
- All labels and content in Persian, RTL layout

### 3. Prediction Storage
- Every prediction (input features + predicted price + range + timestamp) is saved to the database
- Purpose: later analysis of where the model over/under-predicts

### 4. Admin Panel
- Django Admin used to view stored predictions
- Also intended for managing/reviewing training data records over time

### 5. Model Training (offline, not part of the request cycle)
- A separate training script/pipeline (not triggered from the web UI in the first version)
- Trained on a CSV/Excel dataset of historical well sales (not yet available)
- Regression model producing a point estimate + interval estimate
- Must be retrainable later when new data arrives, without rebuilding the whole app
- Best-accuracy model wins — algorithm choice (Linear Regression / Random Forest / XGBoost / etc.) is decided based on actual data performance, not fixed in advance

## Non-Functional Requirements
- UI fully in Persian, RTL layout
- Codebase, comments, and all `.md` docs in English
- No authentication / no user accounts for the public-facing form
- Reasonable response time for prediction (should feel instant — model inference only, no heavy real-time computation)
- Must run locally during development; production deployment target (VPS/cloud) TBD, to be decided near project completion

## Out of Scope (for now)
- User accounts / login
- Payment or transactions
- Real-time retraining triggered from the UI (v1 uses a manual/offline script)
- Mobile app (web only, but should be mobile-friendly/responsive)

## Open Questions (must be resolved before Phase 2 can be considered complete)
- [ ] Final list of well feature columns (waiting on real dataset)
- [ ] Whether geographic location within the county materially affects price
- [ ] Size of training dataset (affects model choice and validation strategy)
- [ ] Acceptable/target prediction accuracy or error margin