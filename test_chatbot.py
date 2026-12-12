import unittest
from intents_data import INTENTS
from chatbot import UniversityChatbot, evaluate_accuracy


class TestChatbot(unittest.TestCase):
    """Unit test suite for UniversityChatbot."""

    def setUp(self):
        self.bot = UniversityChatbot()

    def test_01_intent_count(self):
        self.assertGreaterEqual(len(INTENTS), 30)

    def test_02_new_student_intent(self):
        self.bot.set_role("new")
        self.assertIn("high school", self.bot.get_response("admission requirements"))

    def test_03_current_student_intent(self):
        self.bot.set_role("current")
        self.assertIn("Student Portal", self.bot.get_response("course registration"))

    def test_04_graduate_intent(self):
        self.bot.set_role("graduate")
        self.assertIn("Temporary certificates", self.bot.get_response("graduation certificate"))

    def test_05_cross_role_warning(self):
        self.bot.set_role("new")
        self.assertIn("[For graduate students]", self.bot.get_response("official transcript"))

    def test_06_fallback(self):
        self.assertIn("Sorry, I didn't understand", self.bot.get_response("order pepperoni pizza"))

    def test_07_spelling_tolerance(self):
        self.assertIn("Student Portal", self.bot.get_response("course regstration"))

    def test_08_empty_input(self):
        self.assertIn("valid question", self.bot.get_response("   "))

    def test_09_memory_limit(self):
        bot = UniversityChatbot(memory_limit=2)
        for q in ["hi", "gpa", "bye"]:
            bot.get_response(q)
        self.assertEqual(len(bot.memory), 2)

    def test_10_invalid_role_and_accuracy(self):
        with self.assertRaises(ValueError):
            self.bot.set_role("admin")
        self.assertGreaterEqual(evaluate_accuracy(self.bot), 80.0)


if __name__ == "__main__":
    unittest.main()
