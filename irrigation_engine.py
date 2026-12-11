
# --------------------------------------------------
# IRRIGATION DECISION ENGINE
# --------------------------------------------------

def irrigation_decision(
    soil_moisture,
    crop,
    temperature,
    rainfall
):

    # Prototype thresholds (not universal crop guidelines)
    LOW_SOIL_MOISTURE = 30
    HIGH_RAINFALL = 40
    HIGH_TEMPERATURE = 35

    # Mock weather forecast based on sample inputs
    mock_weather_forecast = (
        f"Simulated forecast: Temperature {temperature}°C "
        f"and expected rainfall {rainfall} mm."
    )

    if soil_moisture >= LOW_SOIL_MOISTURE:

        decision = "Irrigation Not Required"
        suggested_time = "No irrigation needed"

        reason = (
            "Soil moisture is currently adequate "
            "according to our prototype threshold."
        )

    elif rainfall >= HIGH_RAINFALL:

        decision = "Postpone Irrigation"
        suggested_time = "Recheck soil moisture after rainfall"

        reason = (
            "Significant rainfall is expected. "
            "Recheck soil moisture before irrigating."
        )

    else:

        decision = "Irrigation Required"
        suggested_time = "5:00 AM – 7:00 AM"

        reason = (
            "Soil moisture is low and significant "
            "rainfall is not expected."
        )

        if temperature >= HIGH_TEMPERATURE:
            reason += (
                " High temperature may increase "
                "water demand."
            )

    return {
        "crop": crop,
        "decision": decision,
        "reason": reason,
        "soil_moisture": soil_moisture,
        "temperature": temperature,
        "expected_rainfall": rainfall,
        "mock_weather_forecast": mock_weather_forecast,
        "suggested_time": suggested_time
    }
