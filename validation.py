
# --------------------------------------------------
# SOIL MOISTURE VALIDATION
# --------------------------------------------------

def validate_soil_moisture(value):

    if not isinstance(value, (int, float)):
        return False, "Soil moisture must be a numeric value."

    if value < 0 or value > 100:
        return (
            False,
            "Soil moisture must be between 0 and 100%."
        )

    return True, "Soil moisture value is valid."


# --------------------------------------------------
# TEMPERATURE VALIDATION
# --------------------------------------------------

def validate_temperature(value):

    if not isinstance(value, (int, float)):
        return False, "Temperature must be a numeric value."

    if value < -10 or value > 60:
        return (
            False,
            "Temperature must be between -10°C and 60°C."
        )

    return True, "Temperature value is valid."


# --------------------------------------------------
# RAINFALL VALIDATION
# --------------------------------------------------

def validate_rainfall(value):

    if not isinstance(value, (int, float)):
        return False, "Rainfall must be a numeric value."

    if value < 0:
        return (
            False,
            "Rainfall cannot be negative."
        )

    return True, "Rainfall value is valid."


# --------------------------------------------------
# ENTITY VALIDATION
# --------------------------------------------------

def validate_entities(entities):

    validators = {
        "soil_moisture": validate_soil_moisture,
        "temperature": validate_temperature,
        "rainfall": validate_rainfall
    }

    for field, validator in validators.items():

        if field in entities:

            is_valid, message = validator(
                entities[field]
            )

            if not is_valid:
                return False, message

    return True, "All provided information is valid."
