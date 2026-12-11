
import unittest

# Unit tests for irrigation decisions and entity validation.
from irrigation_engine import irrigation_decision
from validation import validate_entities


class TestIrrigationEngine(unittest.TestCase):
    """Tests threshold decisions, validation, forecasts, and scheduling."""

    # Test 1: Low soil moisture and low rainfall
    def test_irrigation_required(self):

        result = irrigation_decision(
            soil_moisture=25,
            crop="Rice",
            temperature=32,
            rainfall=10
        )

        self.assertEqual(
            result["decision"],
            "Irrigation Required"
        )

    # Test 2: Low soil moisture and high rainfall
    def test_postpone_irrigation(self):

        result = irrigation_decision(
            soil_moisture=25,
            crop="Rice",
            temperature=32,
            rainfall=50
        )

        self.assertEqual(
            result["decision"],
            "Postpone Irrigation"
        )

    # Test 3: Adequate soil moisture
    def test_irrigation_not_required(self):

        result = irrigation_decision(
            soil_moisture=65,
            crop="Rice",
            temperature=38,
            rainfall=5
        )

        self.assertEqual(
            result["decision"],
            "Irrigation Not Required"
        )

    # Test 4: High temperature explanation
    def test_high_temperature_reason(self):

        result = irrigation_decision(
            soil_moisture=25,
            crop="Rice",
            temperature=38,
            rainfall=10
        )

        self.assertIn(
            "High temperature",
            result["reason"]
        )

    # Test 5: Invalid soil moisture
    def test_invalid_soil_moisture(self):

        is_valid, message = validate_entities({
            "soil_moisture": 120
        })

        self.assertFalse(is_valid)

    # Test 6: Negative rainfall
    def test_negative_rainfall(self):

        is_valid, message = validate_entities({
            "rainfall": -5
        })

        self.assertFalse(is_valid)

    # Test 7: Invalid temperature
    def test_invalid_temperature(self):

        is_valid, message = validate_entities({
            "temperature": 70
        })

        self.assertFalse(is_valid)

    # Test 8: Valid input values
    def test_valid_inputs(self):

        is_valid, message = validate_entities({
            "soil_moisture": 25,
            "temperature": 32,
            "rainfall": 10
        })

        self.assertTrue(is_valid)
        
    # Test 9: Mock weather forecast is generated
    def test_mock_weather_forecast(self):

        result = irrigation_decision(
            soil_moisture=25,
            crop="Rice",
            temperature=32,
            rainfall=10
        )

        self.assertIn(
            "Simulated forecast",
            result["mock_weather_forecast"]
        )

    # Test 10: Suggested irrigation time is generated
    def test_suggested_irrigation_time(self):

        result = irrigation_decision(
            soil_moisture=25,
            crop="Rice",
            temperature=32,
            rainfall=10
        )

        self.assertEqual(
            result["suggested_time"],
            "5:00 AM – 7:00 AM"
        )



if __name__ == "__main__":
    unittest.main(verbosity=2)
