# Architecture Decisions

## Decision: Django as backend + integrated frontend (no separate SPA)
Date: 2026-07-18

Reason:
The app is small (essentially one form + one result page). A separate frontend framework would add complexity with no real benefit.

Decision:
Use Django templates for the UI. No React/Vue/etc.

---

## Decision: No authentication / no user accounts
Date: 2026-07-18

Reason:
This is a small personal/shared tool, not a multi-tenant product. Adding auth would add complexity without solving a real problem for this use case.

Decision:
Public form, no login. If access control is ever needed later, revisit this decision — do not add auth speculatively.

---

## Decision: ML training happens offline, not inside the web request cycle
Date: 2026-07-18

Reason:
Training is expensive and infrequent; inference is cheap and frequent. Mixing them would slow down the web app and complicate the codebase.

Decision:
`ml/train.py` is a standalone script run manually from the CLI. The Django app only loads a pre-trained model artifact for inference.

---

## Decision: Model algorithm choice deferred until real data is available
Date: 2026-07-18

Reason:
We don't yet know dataset size or feature distributions. Picking an algorithm now would be a guess.

Decision:
`ml/train.py` will train multiple candidate models (e.g., Linear Regression, Random Forest, XGBoost) and select the best by evaluation metric once real data arrives. Final choice must be logged here in a follow-up entry.

---

## Decision: Every prediction is stored in the database
Date: 2026-07-18

Reason:
Owner wants to be able to review later where the model over/under-predicts, and track prediction history over time.

Decision:
`PredictionRecord` model saves every submitted prediction (inputs + outputs + model_version), even though there's no user account tied to it.

---

## Decision: SQLite for development; production DB TBD
Date: 2026-07-18

Reason:
No production environment exists yet. SQLite requires zero setup and is enough for local development and small-scale early usage.

Decision:
Use SQLite until deployment planning happens near the end of the project. Revisit in a new entry once the production database is chosen.

---

## Decision: UI language is Persian (RTL); code and docs are English
Date: 2026-07-18

Reason:
End users are Persian-speaking; the project owner and any collaborating developers work in English for code/documentation to keep things maintainable and consistent with common tooling conventions.

Decision:
All templates, form labels, and user-facing text: Persian, RTL layout. All code identifiers, comments, and `.md` files: English.

---

## Decision: "Area/location" (منطقه) included as a placeholder form field in Phase 1
Date: 2026-07-18

Reason:
requirements.md lists this field as a placeholder candidate but notes its
importance to the model is unconfirmed. The owner explicitly asked to
include it in the Phase 1 static form skeleton rather than deferring it.

Decision:
`area` is included as a free-text field on `WellInputForm` and
`PredictionRecord` starting in Phase 1. Whether it is actually used as a
model feature is still a separate, open question (see Pending Decisions
below) — its presence on the form does not imply it survives into the
trained model.

---

## Decision: "Pump type" (نوع پمپ) is free text in Phase 1, no enumerated choices
Date: 2026-07-18

Reason:
No list of valid pump types exists in any project document, and inventing
one would risk mismatching the real dataset once it arrives.

Decision:
`pump_type` is a plain text `CharField`/`CharField` (form/model) with no
fixed choices for now. Must be revisited in Phase 2 once the real dataset
defines the actual category values — likely converted to a `choices=`
enumeration at that point.

---

## Decision: Phase 1 fake result shows confidence as a placeholder qualitative label
Date: 2026-07-18

Reason:
The real confidence-interval method (and its display format — percentage,
qualitative label, or interval-only) is still an open question blocked on
real data (see "Pending Decisions" below). Phase 1 only needs to validate
the form → service → DB → result flow with fake data, so no real
statistical meaning should be implied.

Decision:
For Phase 1's hardcoded/fake prediction, `confidence_note` is set to a
fixed placeholder qualitative label ("متوسط"). A percentage was
deliberately avoided so the fake result doesn't look like a real
statistical output. This is a Phase 1 implementation detail only — it does
NOT decide the real confidence-interval method or its final display
format, which remains open and must be revisited once real data arrives.

---

## Pending Decisions (not yet made — do not assume answers)
- [ ] Final ML algorithm (blocked on real data)
- [ ] Confidence interval calculation method (blocked on real data)
- [ ] Whether well location/area is used as a model *feature* (form field exists as of Phase 1, but its use in training is a separate question — blocked on data review)
- [ ] Enumerated list of valid `pump_type` values (blocked on real data)
- [ ] Final display format of confidence for the *real* model (percentage vs. qualitative vs. interval-only)
- [ ] Production database engine
- [ ] Production hosting/deployment target