from .models import PredictionRecord

# STATUS: Phase 1 — no trained model exists yet (blocked on real dataset,
# see CONTEXT.md / phase.md Phase 3). This is a fixed fake value so the
# "model_version" field is populated and easy to spot/filter in the admin
# once real inference (Phase 4) replaces it.
FAKE_MODEL_VERSION = "fake-phase1-v0"

# Decision (2026-07-18, decisions.md): fake price and confidence label are
# hardcoded placeholders purely to validate the form -> DB -> result flow.
# They carry no statistical meaning and must be removed in Phase 4.
_FAKE_PREDICTED_PRICE = 500_000_000  # toman, placeholder
_FAKE_CONFIDENCE_NOTE = "متوسط"  # placeholder qualitative label


class PredictionService:
    """
    Orchestrates turning validated form input into a saved PredictionRecord.

    STATUS: Phase 1 — returns a hardcoded/fake prediction. Phase 4 will
    replace the body of `predict_and_save` with real model inference via
    ml/model_utils.py, without changing this method's signature.
    """

    @staticmethod
    def predict_and_save(cleaned_data: dict) -> PredictionRecord:
        predicted_price = _FAKE_PREDICTED_PRICE
        predicted_price_low = predicted_price * 0.8
        predicted_price_high = predicted_price * 1.2

        return PredictionRecord.objects.create(
            depth=cleaned_data["depth"],
            flow_rate=cleaned_data["flow_rate"],
            land_area=cleaned_data["land_area"],
            well_age=cleaned_data["well_age"],
            pump_type=cleaned_data["pump_type"],
            area=cleaned_data["area"],
            predicted_price=predicted_price,
            predicted_price_low=predicted_price_low,
            predicted_price_high=predicted_price_high,
            confidence_note=_FAKE_CONFIDENCE_NOTE,
            model_version=FAKE_MODEL_VERSION,
        )