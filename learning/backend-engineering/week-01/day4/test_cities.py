import unittest
from city_functions import city_country_formatting

class CityCountryTest(unittest.TestCase):
    def test_city_country(self):
        #testing a country like santiago and chile
        formatted_location = city_country_formatting('santiago','chile')
        self.assertEqual(formatted_location,'Santiago, Chile')

unittest.main()


