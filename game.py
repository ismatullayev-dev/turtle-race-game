import random
from config import COLORS, FINISH
from racer import Racer

def advance(positions, rng):
    return [x + rng.randint(1, 12) for x in positions]

def winner(positions, finish=FINISH):
    if not positions or max(positions) < finish:
        return None
    return max(range(len(positions)), key=positions.__getitem__)

class Race:
    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        self.racers = [Racer(color) for color in COLORS]
        self.ticks = 0

    @property
    def champion(self):
        index = winner([r.position for r in self.racers])
        return None if index is None else self.racers[index].color

    def step(self):
        if self.champion is None:
            for racer in self.racers:
                racer.advance(self.rng)
            self.ticks += 1
        return self.champion
