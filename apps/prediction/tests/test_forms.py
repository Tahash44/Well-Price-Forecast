from django.test import TestCase

from apps.prediction.forms import WellInputForm
from ml.features import FEATURE_COLUMN_NAMES

VALID_DATA = {
    "depth": 50,
    "flow_rate": 10,
    "land_area": 1000,
    "well_age": 5,
    "pump_type": "شناور",
    "area": "منطقه الف",
}


class WellInputFormTests(TestCase):
    def test_form_has_a_field_for_every_declared_feature_column(self):
        form = WellInputForm()
        self.assertEqual(set(form.fields.keys()), set(FEATURE_COLUMN_NAMES))

    def test_valid_data_passes(self):
        form = WellInputForm(data=VALID_DATA)
        self.assertTrue(form.is_valid(), form.errors)

    def test_missing_required_field_fails(self):
        data = VALID_DATA.copy()
        del data["area"]
        form = WellInputForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn("area", form.errors)

    def test_non_numeric_value_for_float_field_fails(self):
        data = VALID_DATA.copy()
        data["depth"] = "not-a-number"
        form = WellInputForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn("depth", form.errors)