"""Extract and normalize irrigation-related information using Gemini.

Identifies farmer intent and explicitly stated crop, soil moisture,
temperature, and rainfall details. Requires the GEMINI_API_KEY
environment variable to be set before the module is imported.
"""

import os
import json
import re

from google import genai


# --------------------------------------------------
# GEMINI API CONFIGURATION
# --------------------------------------------------

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is not configured."
    )

client = genai.Client(api_key=api_key)


# --------------------------------------------------
# INFORMATION EXTRACTION
# --------------------------------------------------

def gemini_extract_information(message):

    prompt = f"""
    You are an information extraction assistant for an
    Irrigation Scheduling Assistant.

    Analyse the farmer's message.

    Identify:
    - intent
    - crop
    - soil_moisture
    - temperature
    - rainfall

    Allowed intents:
    greeting, check_irrigation, provide_crop_info,
    provide_soil_info, provide_rainfall_info,
    weather_query, price_query, unknown

    Rules:
    - Extract only information explicitly provided.
    - Do not invent missing values.
    - Use null for missing values.
    - Soil moisture must be a percentage.
    - Return only valid JSON.

    Farmer message: {message}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)


# --------------------------------------------------
# NORMALIZE EXTRACTED INFORMATION
# --------------------------------------------------

def normalize_gemini_entities(data):

    normalized = {}

    if data.get("crop") is not None:
        normalized["crop"] = str(data["crop"]).title()

    for field in [
        "soil_moisture",
        "temperature",
        "rainfall"
    ]:

        value = data.get(field)

        if value is not None:

            match = re.search(
                r"\d+(?:\.\d+)?",
                str(value)
            )

            if match:
                normalized[field] = float(match.group())

    return normalized
