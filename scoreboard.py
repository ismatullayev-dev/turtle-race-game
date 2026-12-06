import json
from pathlib import Path

class Scoreboard:
    def __init__(self, path="scores.json"):
        self.path = Path(path)
        try:
            data = json.loads(self.path.read_text())
            self.rounds = max(0, int(data["rounds"]))
            self.correct = min(self.rounds, max(0, int(data["correct"])))
        except (OSError, ValueError, TypeError, KeyError):
            self.rounds = self.correct = 0

    def record(self, prediction, winner):
        self.rounds += 1
        self.correct += int(prediction == winner)
        try:
            self.path.write_text(json.dumps({"rounds": self.rounds, "correct": self.correct}))
        except OSError:
            pass

    @property
    def summary(self):
        return f"Correct predictions: {self.correct}/{self.rounds}"
