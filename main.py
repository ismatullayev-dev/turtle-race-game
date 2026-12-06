"""Colorful turtle racing game. Run with Python 3 and Tkinter."""
import random

COLORS = ("red", "orange", "gold", "lime green", "cyan", "violet")

def advance(positions, rng):
    """Advance racers independently, choosing the furthest finisher."""
    return [x + rng.randint(1, 12) for x in positions]

def winner(positions, finish=250):
    return max(range(len(positions)), key=positions.__getitem__) if max(positions) >= finish else None

def main():
    import turtle
    screen = turtle.Screen()
    screen.setup(720, 480)
    screen.bgcolor("#14283d")
    screen.title("Turtle Race")
    while True:
        screen.clear()
        screen.bgcolor("#14283d")
        guess = screen.textinput("Choose your racer", ", ".join(COLORS))
        if guess is None:
            break
        if guess.lower().strip() not in COLORS:
            continue
        pen = turtle.Turtle(visible=False)
        pen.color("white")
        pen.penup()
        pen.goto(250, -160)
        pen.pendown()
        pen.goto(250, 160)
        racers = []
        for i, color in enumerate(COLORS):
            racer = turtle.Turtle("turtle")
            racer.color(color)
            racer.penup()
            racer.goto(-300, 125-i*50)
            racers.append(racer)
        positions = [-300]*len(racers)
        rng = random.Random()
        while winner(positions) is None:
            positions = advance(positions, rng)
            for racer, x in zip(racers, positions):
                racer.setx(x)
        color = COLORS[winner(positions)]
        result = "Great prediction!" if guess.lower().strip() == color else "Try again!"
        if screen.textinput(color + " wins!", result + " Type yes to replay.") != "yes":
            break
    screen.bye()

if __name__ == "__main__":
    main()
