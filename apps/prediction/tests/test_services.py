from django.test import TestCase

from apps.prediction.models import PredictionRecord
from apps.prediction.services import FAKE_MODEL_VERSION, PredictionService

VALID_CLEANED_DATA = {
    "depth": 50,
    "flow_rate": 10,
    "land_area": 1000,
    "well_age": 5,
    "pump_type": "شناور",
    "area": "منطقه الف",
}


class PredictionServiceTests(TestCase):
    def test_predict_and_save_creates_a_record(self):
        PredictionService.predict_and_save(VALID_CLEANED_DATA)
        self.assertEqual(PredictionRecord.objects.count(), 1)

    def test_saved_record_carries_the_input_features(self):
        record = PredictionService.predict_and_save(VALID_CLEANED_DATA)
        self.assertEqual(record.depth, 50)
        self.assertEqual(record.pump_type, "شناور")
        self.assertEqual(record.area, "منطقه الف")

    def test_saved_record_has_a_low_high_bracket_around_the_point_estimate(self):
        record = PredictionService.predict_and_save(VALID_CLEANED_DATA)
        self.assertLess(record.predicted_price_low, record.predicted_price)
        self.assertGreater(record.predicted_price_high, record.predicted_price)

    def test_saved_record_is_tagged_with_the_fake_model_version(self):
        record = PredictionService.predict_and_save(VALID_CLEANED_DATA)
        self.assertEqual(record.model_version, FAKE_MODEL_VERSION)