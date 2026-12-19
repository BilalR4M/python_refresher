import unittest

from city_function import city_country

class CitiesTestCase(unittest.TestCase):
    """Tests for 'city_functions.py'"""

    def test_city_country(self):
        """Test if values santiago and chilie works"""
        self.assertEqual(city_country('santiago','chile'),"Santiago, Chile")

    def test_city_country_population(self):
        """Test if values santiago, chilie and 67 works"""
        self.assertEqual(city_country('santiago', 'chile', 67), "Santiago, Chile, 67")

if __name__ == '__main__':
    unittest.main()