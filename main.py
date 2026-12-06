"""Desktop turtle racing game."""
from config import COLORS, WIDTH, HEIGHT, BACKGROUND
from game import Race, advance, winner
from scoreboard import Scoreboard
from track import Track

def main():
    import turtle
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.bgcolor(BACKGROUND)
    screen.title("Turtle Race 2.0")
    scores = Scoreboard()

    def start():
        guess = screen.textinput("Choose your racer", ", ".join(COLORS))
        if guess is None:
            screen.bye()
            return
        guess = guess.strip().lower()
        if guess not in COLORS:
            screen.ontimer(start, 20)
            return
        race = Race()
        track = Track(screen)

        def tick():
            champion = race.step()
            track.render(race)
            screen.update()
            if champion is None:
                screen.ontimer(tick, 30)
                return
            scores.record(guess, champion)
            response = screen.textinput(f"{champion} wins!", scores.summary + ". Type yes to replay.")
            if response and response.strip().lower() == "yes":
                screen.ontimer(start, 20)
            else:
                screen.bye()

        screen.ontimer(tick, 30)

    screen.ontimer(start, 20)
    screen.mainloop()

if __name__ == "__main__":
    main()
