# Current Context

We are building version 0.1 of the Agricultural Well Price Predictor.

## Current Focus
Phase 1 is complete (static form skeleton with fake results, end-to-end clickable). Next up is Phase 2, which is blocked on the real dataset.

## Do Not Work On
- Authentication (explicitly out of scope)
- Payment/transactions (out of scope)
- Real ML training or inference (blocked — no dataset yet)
- Production deployment/hosting decisions (deferred to end of project)

## Known Blockers
- Real well dataset (CSV/Excel) not yet available — this blocks: final feature columns, `database.md` finalization, `ml/train.py`, and all of Phase 2 onward
- Production database and hosting choice deferred intentionally

## Last Issue
None — Phase 1 completed cleanly. `WellInputForm`, `PredictionRecord`, `PredictionService`, admin registration, and templates are all in place and tested (9/9 tests pass, `manage.py check` clean, manual smoke test of `/` and `/admin/` returns expected status codes).

## Reminder for the Agent
Do not invent well-feature columns or dataset assumptions. If asked to build anything that depends on the real dataset (forms, model schema, training code), use clearly marked placeholder fields and flag the assumption instead of guessing silently.