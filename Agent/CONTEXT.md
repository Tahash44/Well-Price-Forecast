# Current Context

We are building version 0.1 of the Agricultural Well Price Predictor.

## Current Focus
Phase 1: Static form skeleton (no real ML model yet — using fake/hardcoded results to validate the end-to-end flow). Phase 0 (project setup) is complete.

## Do Not Work On
- Authentication (explicitly out of scope)
- Payment/transactions (out of scope)
- Real ML training or inference (blocked — no dataset yet)
- Production deployment/hosting decisions (deferred to end of project)

## Known Blockers
- Real well dataset (CSV/Excel) not yet available — this blocks: final feature columns, `database.md` finalization, `ml/train.py`, and all of Phase 2 onward
- Production database and hosting choice deferred intentionally

## Last Issue
None — Phase 0 setup completed cleanly (Django project + `prediction` app scaffolded, RTL base template in place, `manage.py check` and `migrate` both pass).

## Reminder for the Agent
Do not invent well-feature columns or dataset assumptions. If asked to build anything that depends on the real dataset (forms, model schema, training code), use clearly marked placeholder fields and flag the assumption instead of guessing silently.
