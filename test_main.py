import random
import unittest
from main import advance, winner

class RaceTests(unittest.TestCase):
    def test_movement(self):
        result = advance([0]*6, random.Random(7))
        self.assertTrue(all(1 <= x <= 12 for x in result))
    def test_winner(self):
        self.assertIsNone(winner([1, 249]))
        self.assertEqual(winner([250, 255]), 1)

if __name__ == "__main__":
    unittest.main()
