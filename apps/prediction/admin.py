from django.contrib import admin

from .models import PredictionRecord


@admin.register(PredictionRecord)
class PredictionRecordAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "predicted_price",
        "predicted_price_low",
        "predicted_price_high",
        "confidence_note",
        "model_version",
    )
    list_filter = ("model_version",)
    ordering = ("-created_at",)