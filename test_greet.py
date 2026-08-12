import unittest

from greet import greet


class GreetTests(unittest.TestCase):
    def test_greets_with_name(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_greets_without_name(self):
        self.assertEqual(greet(""), "Hello, there!")

    def test_greets_with_different_name(self):
        self.assertEqual(greet("Claude"), "Hello, Claude!")


if __name__ == "__main__":
    unittest.main()
