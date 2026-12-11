# Irrigation Scheduling Assistant

## 1. Project Overview

The Irrigation Scheduling Assistant is a conversational AI prototype designed to help farmers assess whether irrigation is required based on crop information, soil moisture, temperature, and expected rainfall.

The assistant collects information through a multi-turn conversation, evaluates the provided inputs, and generates an irrigation recommendation with an explanation and suggested irrigation time.

## 2. Features

- Conversational interaction with farmers.
- Collects crop, soil moisture, temperature, and expected rainfall information.
- Maintains information across multiple conversation turns.
- Validates user-provided inputs.
- Generates irrigation recommendations based on predefined decision rules.
- Provides explanations for irrigation recommendations.
- Includes a simulated weather forecast.
- Suggests an appropriate irrigation time based on the assessment.
- Supports starting a new conversation.
- Includes automated tests for the chatbot and irrigation engine.

## 3. Technologies Used

- **Programming Language:** Python
- **User Interface:** Streamlit
- **Conversational AI:** Google Gemini API
- **Testing:** Python unittest framework

## 4. Project Structure

```text
Irrigation-Scheduling-Assistant/
│
├── app.py
├── chatbot.py
├── gemini_handler.py
├── irrigation_engine.py
├── validation.py
├── test_chatbot.py
├── test_irrigation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### File Description

| File | Description |
|---|---|
| `app.py` | Streamlit application and user interface |
| `chatbot.py` | Handles conversation flow and dialogue state |
| `gemini_handler.py` | Handles Gemini API integration |
| `irrigation_engine.py` | Implements irrigation decision logic |
| `validation.py` | Validates user inputs |
| `test_chatbot.py` | Tests chatbot functionality |
| `test_irrigation.py` | Tests irrigation decision logic |
| `requirements.txt` | Lists project dependencies |
| `.env.example` | Provides an example API key configuration |

## 5. Project Setup and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/VarthniCodes/Irrigation-Scheduling-Assistant.git
cd Irrigation-Scheduling-Assistant
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure the Gemini API Key

The application requires a Gemini API key for conversational AI functionality.

Set the API key as an environment variable.

**Linux / macOS:**

```bash
export GEMINI_API_KEY="your_gemini_api_key"
```

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="your_gemini_api_key"
```

Do not upload your actual API key to GitHub.

### Step 4: Run the Application

```bash
python -m streamlit run app.py
```

Once the application starts, open the local URL displayed in the terminal to access the Irrigation Scheduling Assistant.

## 6. Automated Testing

The project uses Python's built-in `unittest` framework.

To execute all automated tests, run:

```bash
python -m unittest discover -v
```

The automated tests cover:

- Irrigation decision scenarios.
- Soil moisture and rainfall conditions.
- Mock weather forecast generation.
- Suggested irrigation time.
- Chatbot conversation flow.
- Multi-turn conversation state.
- Conversation reset functionality.

## 7. Irrigation Decision Logic

The prototype uses illustrative threshold-based rules to generate irrigation recommendations.

| Condition | Recommendation |
|---|---|
| Soil moisture is 30% or higher | Irrigation Not Required |
| Soil moisture is below 30% and expected rainfall is 40 mm or higher | Postpone Irrigation |
| Soil moisture is below 30% and expected rainfall is below 40 mm | Irrigation Required |

The assistant also generates a simulated weather forecast and suggests an irrigation time based on the assessment.

## 8. Limitations

- Weather information is simulated and is not retrieved from a live weather service.
- Irrigation recommendations are based on illustrative thresholds.
- The prototype is developed for academic demonstration.
- Recommendations should not be treated as professional agricultural advice.
- The accuracy of recommendations depends on the information provided by the user.

## 9. Project Repository

**GitHub Repository:**  
https://github.com/VarthniCodes/Irrigation-Scheduling-Assistant

