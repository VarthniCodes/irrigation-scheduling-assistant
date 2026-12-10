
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

    if soil_moisture >= LOW_SOIL_MOISTURE:

        decision = "Irrigation Not Required"

        reason = (
            "Soil moisture is currently adequate "
            "according to our prototype threshold."
        )

    elif rainfall >= HIGH_RAINFALL:

        decision = "Postpone Irrigation"

        reason = (
            "Significant rainfall is expected. "
            "Recheck soil moisture before irrigating."
        )

    else:

        decision = "Irrigation Required"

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
        "expected_rainfall": rainfall
    }
