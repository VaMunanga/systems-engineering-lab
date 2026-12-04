import unittest
from city_functions import city_country_formatting

class CityCountryTest(unittest.TestCase):
    def test_city_country(self):
        #testing a country like santiago and chile with population 1000000
        formatted_location = city_country_formatting('santiago','chile',1000000)
        self.assertEqual(formatted_location,'Santiago, Chile -Population 1000000')

unittest.main()


