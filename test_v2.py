import random
import tempfile
import unittest
from pathlib import Path
from game import Race, winner
from scoreboard import Scoreboard

class RaceTests(unittest.TestCase):
    def test_race_finishes(self):
        race = Race(random.Random(42))
        for _ in range(550):
            if race.step():
                break
        self.assertIsNotNone(race.champion)
        ticks = race.ticks
        race.step()
        self.assertEqual(ticks, race.ticks)

    def test_winner(self):
        self.assertIsNone(winner([3, 2]))
        self.assertEqual(winner([250, 252]), 1)

    def test_persistence(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "scores.json"
            scores = Scoreboard(path)
            scores.record("red", "red")
            scores.record("red", "cyan")
            restored = Scoreboard(path)
            self.assertEqual((restored.correct, restored.rounds), (1, 2))
