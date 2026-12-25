import unittest

from chatbot.conversation import get_response


class ConversationTests(unittest.TestCase):
    def test_greeting_gets_a_friendly_reply(self):
        self.assertIn("Hello!", get_response("Hi there!"))

    def test_topic_gets_a_related_question(self):
        self.assertIn("favourite meal", get_response("I like food"))

    def test_unknown_message_is_honest_and_encouraging(self):
        reply = get_response("I saw a purple dragon yesterday.")
        self.assertIn("simple rules", reply)
        self.assertIn("one more detail", reply)

    def test_empty_message_asks_for_a_sentence(self):
        self.assertIn("short English sentence", get_response("  "))


if __name__ == "__main__":
    unittest.main()
