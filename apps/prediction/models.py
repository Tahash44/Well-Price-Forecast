from django.db import models


class PredictionRecord(models.Model):
    """
    Stores every prediction made through the public form (see database.md).

    STATUS: input feature fields below are PLACEHOLDERS mirroring
    ml/features.py (Phase 1). They must be updated together — see
    tests/test_models.py for a drift-guard test between the two.
    """

    created_at = models.DateTimeField(auto_now_add=True)

    # --- Input features (mirror ml/features.py — placeholder, see CONTEXT.md) ---
    depth = models.FloatField(
        help_text="عمق چاه — واحد اندازه‌گیری هنوز مشخص نشده (TBD)"
    )
    flow_rate = models.FloatField(
        help_text="دبی آب — واحد اندازه‌گیری هنوز مشخص نشده (TBD)"
    )
    land_area = models.FloatField(
        help_text="مساحت زمین — واحد اندازه‌گیری هنوز مشخص نشده (TBD)"
    )
    well_age = models.FloatField(help_text="سن چاه (سال)")
    pump_type = models.CharField(
        max_length=100,
        help_text="نوع پمپ — فیلد متنی آزاد، گزینه‌های ثابت هنوز تأیید نشده (TBD)",
    )
    area = models.CharField(
        max_length=100,
        help_text="منطقه — اهمیت این فیلد در مدل نهایی هنوز تأیید نشده (TBD)",
    )

    # --- Output ---
    predicted_price = models.FloatField(help_text="قیمت پیشنهادی (نقطه‌ای)")
    predicted_price_low = models.FloatField(help_text="کران پایین بازه")
    predicted_price_high = models.FloatField(help_text="کران بالای بازه")
    confidence_note = models.CharField(
        max_length=100,
        help_text=(
            "نمایش اطمینان — شکل نهایی هنوز در decisions.md قطعی نشده. "
            "فاز ۱: برچسب کیفی placeholder."
        ),
    )
    model_version = models.CharField(
        max_length=100,
        help_text="نسخه‌ی مدلی که این پیش‌بینی را تولید کرده (فاز ۱: مقدار فیک)",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Prediction #{self.pk} — {self.created_at:%Y-%m-%d %H:%M}"