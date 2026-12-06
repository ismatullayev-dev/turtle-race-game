from config import COLORS, START, FINISH, BACKGROUND

class Track:
    def __init__(self, screen):
        import turtle
        screen.clear()
        screen.bgcolor(BACKGROUND)
        screen.tracer(0)
        self.pen = turtle.Turtle(visible=False)
        self.pen.color("white")
        self.pen.speed(0)
        for i in range(len(COLORS) + 1):
            y = 150 - i * 50
            self.line(START, y, FINISH, y)
        self.line(FINISH, -150, FINISH, 150)
        self.sprites = []
        for i, color in enumerate(COLORS):
            sprite = turtle.Turtle("turtle")
            sprite.color(color)
            sprite.penup()
            sprite.goto(START, 125 - i * 50)
            self.sprites.append(sprite)
        screen.update()

    def line(self, x1, y1, x2, y2):
        self.pen.penup()
        self.pen.goto(x1, y1)
        self.pen.pendown()
        self.pen.goto(x2, y2)

    def render(self, race):
        for sprite, racer in zip(self.sprites, race.racers):
            sprite.setx(racer.position)
