
import unittest

# Unit tests for dialogue state and farmer message processing.
from chatbot import (
    DialogueManager,
    process_farmer_message,
    reset_conversation
)


class TestChatbot(unittest.TestCase):
    """Tests the conversational flow of the irrigation chatbot."""

    def setUp(self):
        self.dialogue = DialogueManager()

    # Test 1: Chatbot asks for missing information
    def test_initial_question(self):

        response = process_farmer_message(
            "I am growing rice",
            self.dialogue
        )

        self.assertEqual(
            response,
            "What is your current soil moisture percentage?"
        )

    # Test 2: Chatbot collects all four inputs
    def test_complete_conversation(self):

        process_farmer_message(
            "I am growing rice",
            self.dialogue
        )

        response = process_farmer_message(
            "25%",
            self.dialogue
        )

        self.assertIn("temperature", response.lower())

        response = process_farmer_message(
            "38°C",
            self.dialogue
        )

        self.assertIn("rainfall", response.lower())

        response = process_farmer_message(
            "10 mm",
            self.dialogue
        )

        self.assertIn(
            "Irrigation Required",
            response
        )

    # Test 3: Chatbot maintains conversation state
    def test_dialogue_state(self):

        process_farmer_message(
            "I am growing rice",
            self.dialogue
        )

        process_farmer_message(
            "25%",
            self.dialogue
        )

        self.assertEqual(
            self.dialogue.state["crop"],
            "Rice"
        )

        self.assertEqual(
            self.dialogue.state["soil_moisture"],
            25
        )

    # Test 4: Chatbot reset functionality
    def test_reset_conversation(self):

        self.dialogue.update_state({
            "crop": "Rice",
            "soil_moisture": 25,
            "temperature": 38,
            "rainfall": 10
        })

        response = reset_conversation(self.dialogue)

        self.assertEqual(
            self.dialogue.state,
            {}
        )

        self.assertIn(
            "New conversation started",
            response
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
