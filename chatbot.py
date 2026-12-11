
from gemini_handler import (
    gemini_extract_information,
    normalize_gemini_entities
)

from validation import validate_entities
from irrigation_engine import irrigation_decision

import re


# --------------------------------------------------
# DIALOGUE STATE MANAGEMENT
# --------------------------------------------------

class DialogueManager:

    def __init__(self):
        self.state = {}

    def update_state(self, entities):
        self.state.update(entities)

    def get_missing_information(self):

        required_fields = [
            "crop",
            "soil_moisture",
            "temperature",
            "rainfall"
        ]

        return [
            field
            for field in required_fields
            if field not in self.state
        ]

    def get_next_question(self):

        questions = {
            "crop": "Which crop are you growing?",
            "soil_moisture": (
                "What is your current soil moisture percentage?"
            ),
            "temperature": (
                "What is the current temperature in °C?"
            ),
            "rainfall": (
                "How much rainfall is expected in mm?"
            )
        }

        missing = self.get_missing_information()

        if missing:
            return questions[missing[0]]

        return "All required information is available."


# --------------------------------------------------
# PROCESS FARMER MESSAGE
# --------------------------------------------------

def process_farmer_message(message, dialogue):

    message = message.strip()

    if not message:
        return "Please enter a message."

    # Identify numeric inputs with optional units

    number_match = re.fullmatch(
        r"\s*(-?\d+(?:\.\d+)?)\s*(%|mm|°c|c)?\s*",
        message,
        re.IGNORECASE
    )

    if number_match:

        number = float(number_match.group(1))
        unit = (number_match.group(2) or "").lower()

        missing = dialogue.get_missing_information()

        if unit == "%":
            field = "soil_moisture"

        elif unit == "mm":
            field = "rainfall"

        elif unit in ["°c", "c"]:
            field = "temperature"

        elif missing:
            field = missing[0]

        else:
            field = None

        normalized_data = (
            {field: number}
            if field
            else {}
        )

    else:

        message_lower = message.lower()

        value_match = re.search(
            r"-?\d+(?:\.\d+)?",
            message
        )

        if value_match and any(
            word in message_lower
            for word in ["soil moisture", "moisture"]
        ):

            normalized_data = {
                "soil_moisture": float(value_match.group())
            }

        elif value_match and any(
            word in message_lower
            for word in ["temperature", "degree", "degrees"]
        ):

            normalized_data = {
                "temperature": float(value_match.group())
            }

        elif value_match and any(
            word in message_lower
            for word in ["rainfall", "rain"]
        ):

            normalized_data = {
                "rainfall": float(value_match.group())
            }

        else:

            extracted_data = gemini_extract_information(message)

            normalized_data = normalize_gemini_entities(
                extracted_data
            )

    # Validate extracted information

    is_valid, validation_message = validate_entities(
        normalized_data
    )

    if not is_valid:
        return validation_message

    # Update dialogue state

    dialogue.update_state(normalized_data)

    # Ask for missing information

    if dialogue.get_missing_information():
        return dialogue.get_next_question()

    # Generate irrigation decision

    result = irrigation_decision(
        crop=dialogue.state["crop"],
        soil_moisture=dialogue.state["soil_moisture"],
        temperature=dialogue.state["temperature"],
        rainfall=dialogue.state["rainfall"]
    )


    return (
        f"Irrigation Assessment Complete!\n\n"
        f"Crop: {result['crop']}\n"
        f"Soil Moisture: {result['soil_moisture']}%\n"
        f"Temperature: {result['temperature']}°C\n"
        f"Expected Rainfall: {result['expected_rainfall']} mm\n\n"
        f"Mock Weather Forecast: {result['mock_weather_forecast']}\n\n"
        f"Decision: {result['decision']}\n"
        f"Suggested Irrigation Time: {result['suggested_time']}\n"
        f"Reason: {result['reason']}"
    )




# --------------------------------------------------
# RESET CONVERSATION
# --------------------------------------------------

def reset_conversation(dialogue):

    dialogue.state.clear()

    return (
        "New conversation started! "
        "How can I help you with irrigation?"
    )
