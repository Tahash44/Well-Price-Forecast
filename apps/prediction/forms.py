from django import forms

from ml.features import FEATURE_COLUMNS


class WellInputForm(forms.Form):
    """
    Public prediction form.

    Fields are built dynamically from ml/features.py so the form and the
    (future) training pipeline can never drift out of sync — see the
    "Feature Column Contract" in architecture.md.

    STATUS: PLACEHOLDER fields (Phase 1). No range/business-rule validation
    is applied yet — requirements.md explicitly marks acceptable ranges as
    TBD until the real dataset arrives. Only basic type validation is done.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for column in FEATURE_COLUMNS:
            if column["field_type"] == "float":
                field = forms.FloatField(
                    label=column["label"],
                    help_text=column["help_text"],
                    required=True,
                )
            else:
                field = forms.CharField(
                    label=column["label"],
                    help_text=column["help_text"],
                    max_length=100,
                    required=True,
                )
            self.fields[column["name"]] = field