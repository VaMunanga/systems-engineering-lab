import unittest
from name_function import get_formatted_name

class NamesTestCase(unittest.TestCase):
    #tests for name function.py
    def test_first_last_name(self):
        formatted_name = get_formatted_name("janis","oplin")
        self.assertEqual(formatted_name, "Janis Joplin")

unittest.main()
