# Database

## Engine
- Development: SQLite (Django default) — simple, zero-config, fine for local dev and small-scale usage
- Production: TBD — to be finalized in `decisions.md` closer to deployment (PostgreSQL is a likely candidate if concurrent usage grows, but not decided yet)

## Models

### PredictionRecord
Stores every prediction made through the public form, for later review of model accuracy.

| Field | Type | Notes |
|---|---|---|
| id | AutoField (PK) | |
| created_at | DateTimeField (auto_now_add) | When the prediction was made |
| predicted_price | DecimalField / FloatField | Point estimate |
| predicted_price_low | DecimalField / FloatField | Lower bound of interval |
| predicted_price_high | DecimalField / FloatField | Upper bound of interval |
| confidence_note | CharField / FloatField | How confidence is expressed (exact form TBD — could be a percentage, a qualitative label, or interval width) |
| model_version | CharField | Identifies which trained model artifact produced this prediction (e.g., filename or hash of `model_latest.pkl`) — important once retraining happens multiple times |
| **input fields (TBD)** | — | One field per well feature column defined in `ml/features.py`. Exact columns pending real dataset. Placeholder candidates: `depth`, `flow_rate`, `land_area`, `well_age`, `pump_type`, `area` |

### Design Notes
- Input feature fields on `PredictionRecord` **must mirror** the columns defined in `ml/features.py`, so a submitted prediction can always be traced back to exactly what the model saw
- `model_version` is included from day one, even though v1 only has one trained model, because retraining is a confirmed future requirement — this avoids a schema migration headache later
- No user/account foreign key — the app has no authentication, so predictions are anonymous by design

## Open Questions
- [ ] Final input feature columns (blocks finalizing this schema)
- [ ] Exact representation of "confidence" (percentage vs. qualitative vs. interval-only)
- [ ] Production database engine choice