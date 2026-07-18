from django.test import TestCase

from apps.prediction.models import PredictionRecord
from ml.features import FEATURE_COLUMN_NAMES


class PredictionRecordFeatureContractTests(TestCase):
    """
    Guards against PredictionRecord drifting out of sync with
    ml/features.py — see architecture.md "Feature Column Contract" and the
    Design Notes in database.md.
    """

    def test_model_has_a_field_for_every_declared_feature_column(self):
        model_field_names = {f.name for f in PredictionRecord._meta.get_fields()}
        for column_name in FEATURE_COLUMN_NAMES:
            self.assertIn(column_name, model_field_names)