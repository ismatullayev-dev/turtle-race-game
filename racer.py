from dataclasses import dataclass
from config import START

@dataclass
class Racer:
    color: str
    position: int = START

    def advance(self, rng):
        self.position += rng.randint(1, 12)
        return self.position
