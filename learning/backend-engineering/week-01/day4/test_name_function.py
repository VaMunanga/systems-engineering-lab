import unittest
from name_function import get_formatted_name

class NamesTestCase(unittest.TestCase):
    #tests for name function.py
    def test_first_last_name(self):
        formatted_name = get_formatted_name("janis","oplin")
        self.assertEqual(formatted_name, "Janis Oplin")

    def first_last_middle_name(self):
        #Do names like Takudzwa Marshall Munanga work
        formatted_name = get_formatted_name("Takudzwa ","Munanga" ,"Marshall")
        self.assertEqual(formatted_name, "Takudzwa Marshall Munanga")
        

unittest.main()
